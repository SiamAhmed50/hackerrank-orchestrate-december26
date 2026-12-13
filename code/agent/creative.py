"""Look at every image and video once, then reuse the observations.

The model only describes what is visible. Which part of a video was served comes from
video_segment_metrics, so the playback window is applied here in code.
"""
from .data import DATASET

INSPECT_SCHEMA = {"type": "OBJECT", "required": ["summary", "shots", "visual_cues"], "properties": {
    "summary": {"type": "STRING"},
    "shots": {"type": "ARRAY", "items": {"type": "OBJECT", "required": ["start_s", "end_s", "visible", "on_screen_text"], "properties": {
        "start_s": {"type": "NUMBER"}, "end_s": {"type": "NUMBER"},
        "visible": {"type": "STRING"}, "on_screen_text": {"type": "STRING"}}}},
    "visual_cues": {"type": "ARRAY", "items": {"type": "STRING"}}}}

PROMPT = """You are cataloguing an ad creative for a media team. Describe only what is visible. Do not guess.
{kind}
Return:
- summary: one sentence.
- shots: {shots}
  For each: what is visible (people, hands, products with colours and finish, screens, objects, setting, camera angle),
  and on_screen_text copied exactly as written (use "" when none). Include addresses, prices, product names, flavour labels and document titles.
- visual_cues: 3 to 6 short, specific visual details someone would need to keep in a refresh.
"""


def media_files(ad):
    raw = ad["media_path"] or ""
    return [DATASET / p for p in raw.split("\n") if p]


def inspect(llm, ad, window=None):
    """Describe the asset. With a window (ms), describe only that clip, so short details are not lost in a long video."""
    files = media_files(ad)
    if not files:
        return {"summary": "Text-only ad with no image or video attached.", "shots": [], "visual_cues": [], "video": False}
    video = files[0].suffix == ".mp4"
    if video:
        kind = "This is a video. Times are seconds from the start of the file."
        if window:
            kind = "This is a short clip. Times are seconds from the start of the clip. Say how each person is framed (facing or talking to the camera, three-quarter, full side profile, from behind), how they move, and what they wear, including anything on the ears."
        shots = "every distinct shot or on-screen text change in order, covering the whole video, with start_s and end_s to one decimal."
    else:
        kind = f"This ad has {len(files)} image card(s), in order." if len(files) > 1 else "This is a single still image."
        shots = "one entry per image card, in order, with start_s and end_s both set to the card number."
    data = llm.json("inspect", PROMPT.format(kind=kind, shots=shots), INSPECT_SCHEMA, [(f, *(window or (0, None))) for f in files])
    if video and window and data["shots"]:
        start, length = window[0] / 1000, (window[1] - window[0]) / 1000
        if max(s["end_s"] for s in data["shots"]) <= length + 0.3:  # clip-relative times: shift them to file times
            data = {**data, "shots": [{**s, "start_s": s["start_s"] + start, "end_s": s["end_s"] + start} for s in data["shots"]]}
    return {**data, "video": video, "cards": len(files)}


def clock(seconds):
    s = round(seconds, 1)
    body = f"{int(s // 60):02d}:{s % 60:04.1f}"
    return body[:-2] if body.endswith(".0") else body


def observed(obs, window=None):
    """Plain-text observations, limited to the shots that overlap the served window (ms)."""
    if not obs["shots"]:
        return obs["summary"]
    out = []
    for i, s in enumerate(obs["shots"]):
        if obs["video"]:
            a, b = s["start_s"], s["end_s"]
            if window:
                a, b = max(a, window[0] / 1000), min(b, window[1] / 1000)
                if b - a < 0.15:
                    continue
            where = f"{clock(a)}–{clock(b)}"
        else:
            where = f"image card {i + 1}" if obs["cards"] > 1 else "image"
        text = f' On-screen text: "{s["on_screen_text"]}".' if s["on_screen_text"] else ""
        out.append(f"[{where}] {s['visible']}{text}")
    return "\n".join(out)
