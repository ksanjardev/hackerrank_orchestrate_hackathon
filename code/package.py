"""Build code.zip at the repository root:  python code/package.py"""
import zipfile
from pathlib import Path

CODE = Path(__file__).resolve().parent
SKIP_DIRS = {".cache", "__pycache__", ".venv", "venv", ".idea", "node_modules"}
target = CODE.parent / "code.zip"
with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(CODE.rglob("*")):
        rel = p.relative_to(CODE)
        if p.is_file() and not SKIP_DIRS & set(rel.parts) and p.name != ".env" and p.suffix != ".zip":
            z.write(p, rel.as_posix())
    names = z.namelist()
print(f"{target} ({len(names)} files)")
for needed in ("main.py", "README.md", "evaluation/evaluation.md", "evaluation/usage_report.md"):
    print(("ok      " if needed in names else "MISSING ") + needed)
print(f"{sum(n.startswith('traces/') for n in names)} case traces")

ROOT = CODE.parent
traces, log = ROOT / "agent-trace", ROOT / "log.txt"
if log.is_file() and any(p.is_file() for p in traces.rglob("*")):
    with zipfile.ZipFile(ROOT / "agent-trace.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(traces.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(ROOT / "chat_transcript.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(log, "log.txt")
        z.write(ROOT / "agent-trace.zip", "agent-trace.zip")
    print("ok      chat_transcript.zip (log.txt + agent-trace.zip). Check the traces for secrets before upload.")
else:
    print("SKIPPED chat_transcript.zip: put your exported sessions in agent-trace/<tool>/ and rerun.")
