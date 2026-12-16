"""Creative inspection: a vision model looks at the actual image or video frames that were served."""
import json

from . import config, data

SYSTEM = (config.PROMPTS / "creative.md")


def _jpeg(frame, side=768):
    import cv2
    h, w = frame.shape[:2]
    scale = min(1.0, side / max(h, w))
    if scale < 1:
        frame = cv2.resize(frame, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)
    return cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 80])[1].tobytes()


def frames(media_path, windows, max_frames=16):
    """Return [(label, jpeg)] for an image, or frames from every measured segment of a video.

    Each frame is labelled with its segment so engagement figures cannot be attached to the wrong shot.
    """
    import cv2
    import numpy as np
    path = config.DATASET / media_path
    if not path.is_file():
        return []
    if path.suffix.lower() != ".mp4":
        img = cv2.imdecode(np.fromfile(str(path), dtype=np.uint8), cv2.IMREAD_COLOR)
        return [("still image", _jpeg(img, 1024))] if img is not None else []
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    duration = (cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0) / fps
    spans = windows or [(0, int(duration * 1000))]
    per_span = max(2, max_frames // len(spans)) if windows else max_frames
    out = []
    for start, end in spans:
        a, b = start / 1000, min(end / 1000, duration)
        for i in range(per_span):
            t = a + (i + 0.5) * (b - a) / per_span
            cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
            ok, frame = cap.read()
            if ok:
                out.append((f"segment {a:g}-{end / 1000:g}s, frame at {t:.2f}s", _jpeg(frame)))
    cap.release()
    return out


def served_windows(ad_id, delivery_ids, as_of):
    """Measured segments (not merged) of the linked original video for these deliveries."""
    return sorted({(s["segment_start_ms"], s["segment_end_ms"])
                   for d in delivery_ids for s in data.get_segments(d, as_of)})


def segment_engagement(delivery_ids, as_of):
    """Engagement per segment, so each figure sits next to the segment it belongs to."""
    rows = []
    for d in delivery_ids:
        for s in data.get_segments(d, as_of):
            starts = s["playbacks_at_start"]
            rows.append({"segment": f"{s['segment_start_ms'] / 1000:g}-{s['segment_end_ms'] / 1000:g}s",
                         "segment_report_id": s["segment_report_id"], "delivery_id": d,
                         "playbacks_at_start": starts, "playbacks_at_end": s["playbacks_at_end"],
                         "cta_clicks": s["cta_clicks"],
                         "cta_clicks_per_100_starts": round(100 * s["cta_clicks"] / starts, 2)
                         if starts and s["cta_clicks"] is not None else None})
    return rows


def inspect_creative(llm, ad_id, delivery_ids, as_of):
    meta = data.ad(ad_id)
    if not meta:
        return {"ad_id": ad_id, "error": "unknown ad"}
    windows = served_windows(ad_id, delivery_ids, as_of)
    result = {"ad_id": ad_id, "brand": meta["brand"], "source": meta["ad_source"], "copy": meta["ad_copy"],
              "cta": meta["cta"], "media_path": meta["media_path"],
              "served_windows_s": [[a / 1000, b / 1000] for a, b in windows]}
    if not meta["media_path"]:
        result["visual"] = "text-only ad"
        return result
    if not llm.available:
        result["visual"] = "not inspected (no vision model configured)"
        return result
    try:
        images = frames(meta["media_path"], windows)
    except ImportError:
        result["visual"] = "not inspected (install opencv-python-headless)"
        return result
    if not images:
        result["visual"] = "media file could not be read"
        return result
    # The prompt depends only on the media and window, so one description is reused across cases.
    result["visual"] = llm.json(SYSTEM.read_text(encoding="utf-8"),
                                json.dumps({"media_type": "video" if meta["media_path"].endswith(".mp4") else "image"}),
                                images=images, tier="main", tag="creative", max_tokens=16000)
    result["segment_engagement"] = segment_engagement(delivery_ids, as_of)
    return result
