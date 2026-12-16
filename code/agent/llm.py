"""Minimal provider-agnostic LLM client (standard library only), with caching and usage accounting."""
import base64
import hashlib
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request

from . import config


class LLMError(RuntimeError):
    pass


def extract_json(text):
    """Return the first complete JSON object in a model reply."""
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M)
    start = text.find("{")
    if start < 0:
        raise ValueError("no JSON object in reply")
    return json.JSONDecoder().raw_decode(text[start:])[0]


class LLM:
    def __init__(self):
        config.load_env()
        self.provider = os.environ.get("LLM_PROVIDER", "").lower()
        if not self.provider:
            self.provider = "anthropic" if os.environ.get("ANTHROPIC_API_KEY") else (
                "openai" if os.environ.get("OPENAI_API_KEY") else "none")
        self.key = os.environ.get("ANTHROPIC_API_KEY" if self.provider == "anthropic" else "OPENAI_API_KEY", "")
        if self.provider == "anthropic":
            self.base = os.environ.get("LLM_BASE_URL", "https://api.anthropic.com")
            main = small = "claude-haiku-5-5"
        else:  # OpenAI or any OpenAI-compatible endpoint (Gemini, OpenRouter, local)
            self.base = os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1")
            main = small = os.environ.get("LLM_MODEL", "")
        self.models = {"main": os.environ.get("LLM_MODEL", main), "small": os.environ.get("LLM_SMALL_MODEL", small)}
        self.lock = threading.Lock()
        self.local = threading.local()
        self.calls = []
        if self.available and not self.models["main"]:
            raise LLMError("Set LLM_MODEL (and optionally LLM_SMALL_MODEL) for this provider.")

    @property
    def available(self):
        return self.provider != "none" and bool(self.key)

    def complete(self, system, user, images=(), tier="main", tag="", max_tokens=16000):
        """images: list of (label, jpeg_bytes). Returns reply text. Identical requests are cached."""
        model = self.models[tier] or self.models["main"]
        digest = hashlib.sha256(json.dumps([self.provider, model, system, user, max_tokens,
                                            [(l, hashlib.sha256(b).hexdigest()) for l, b in images]]).encode()).hexdigest()
        path = config.CACHE / "llm" / f"{digest}.json"
        self.local.path = path
        if path.is_file():
            hit = json.loads(path.read_text(encoding="utf-8"))
            self._record(tag, model, hit["in"], hit["out"], cached=True)
            return hit["text"]
        text, tin, tout = self._request(model, system, user, images, max_tokens)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(f".{threading.get_ident()}.tmp")
        tmp.write_text(json.dumps({"text": text, "in": tin, "out": tout}), encoding="utf-8")
        tmp.replace(path)
        self._record(tag, model, tin, tout, cached=False)
        return text

    def json(self, system, user, **kw):
        reply = self.complete(system, user, **kw)
        try:
            return extract_json(reply)
        except ValueError:
            self._forget()  # never keep an unusable reply, or every rerun would fail the same way
        reply = self.complete(system, user + "\n\nReturn ONLY one valid JSON object.", **kw)
        try:
            return extract_json(reply)
        except ValueError:
            self._forget()
            raise

    def _forget(self):
        self.local.path.unlink(missing_ok=True)

    def _record(self, tag, model, tin, tout, cached):
        with self.lock:
            self.calls.append({"tag": tag, "model": model, "provider": self.provider,
                               "input_tokens": tin, "output_tokens": tout, "cached": cached})

    def _request(self, model, system, user, images, max_tokens):
        if self.provider == "anthropic":
            content = []
            for label, blob in images:
                content.append({"type": "text", "text": label})
                content.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                                            "data": base64.b64encode(blob).decode()}})
            content.append({"type": "text", "text": user})
            url = f"{self.base}/v1/messages"
            headers = {"x-api-key": self.key, "anthropic-version": "2023-06-01"}
            body = {"model": model, "max_tokens": max_tokens, "system": system,
                    "messages": [{"role": "user", "content": content}]}
            if "sonnet" in model or "opus" in model:  # thinking is on by default and billed as output
                body["output_config"] = {"effort": os.environ.get("LLM_EFFORT", "medium")}
        else:
            content = []
            for label, blob in images:
                content.append({"type": "text", "text": label})
                content.append({"type": "image_url", "image_url": {
                    "url": "data:image/jpeg;base64," + base64.b64encode(blob).decode()}})
            content.append({"type": "text", "text": user})
            url = f"{self.base}/chat/completions"
            headers = {"Authorization": f"Bearer {self.key}"}
            body = {"model": model, "max_completion_tokens": max_tokens,
                    "messages": [{"role": "system", "content": system}, {"role": "user", "content": content}]}
        headers["content-type"] = "application/json"
        last = None
        for attempt in range(6):
            try:
                req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
                with urllib.request.urlopen(req, timeout=180) as resp:
                    out = json.load(resp)
                if self.provider == "anthropic":
                    if out.get("stop_reason") in ("max_tokens", "refusal"):
                        raise LLMError(f"model stopped early: {out['stop_reason']}")
                    text = "".join(b.get("text", "") for b in out["content"] if b.get("type") == "text")
                    return text, out["usage"]["input_tokens"], out["usage"]["output_tokens"]
                usage = out.get("usage", {})
                return (out["choices"][0]["message"]["content"] or "",
                        usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0))
            except urllib.error.HTTPError as e:
                last = f"HTTP {e.code}: {e.read().decode(errors='replace')[:300]}"
                if e.code not in (408, 409, 429) and e.code < 500:
                    break
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                last = str(e)
            time.sleep(min(60, 2 ** attempt * 2))
        raise LLMError(last)
