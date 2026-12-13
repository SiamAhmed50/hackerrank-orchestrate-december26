"""Build the three upload files from the current checkout. Run from the repository root:

    python make_submission.py

Writes code.zip and chat_transcript.zip beside output.csv. It never changes output.csv.
Run it again after the last coding session is closed, so the trace of that session is complete.
"""
import pathlib
import re
import shutil
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
SESSIONS = pathlib.Path.home() / ".claude" / "projects" / "C--orchestrate-december26"
SKIP_DIRS = {"cache", "__pycache__"}
SECRET = re.compile(r"AIza[0-9A-Za-z_\-]{30,}|\bsk-[A-Za-z0-9_\-]{20,}|ghp_[A-Za-z0-9]{30,}")
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
KEEP_EMAILS = {"noreply@anthropic.com"}


def code_zip():
    out, names = ROOT / "code.zip", []
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted((ROOT / "code").rglob("*")):
            if f.is_file() and not SKIP_DIRS & set(f.relative_to(ROOT / "code").parts) and f.suffix != ".pyc":
                assert not SECRET.search(f.read_text(encoding="utf-8", errors="replace")), f"possible key in {f}"
                z.write(f, f.relative_to(ROOT / "code").as_posix())
                names.append(f.relative_to(ROOT / "code").as_posix())
    return out, names


def clean(text):
    """Redact keys and e-mail addresses in the staged copy of a trace."""
    text, keys = SECRET.subn("[REDACTED KEY]", text)
    found = [0]

    def mail(m):
        if m[0] in KEEP_EMAILS:
            return m[0]
        found[0] += 1
        return "[REDACTED EMAIL]"

    return EMAIL.sub(mail, text), keys, found[0]


def transcript_zip():
    stage = ROOT / "agent-trace"
    shutil.rmtree(stage, ignore_errors=True)
    dest, keys, mails, files = stage / "claude-code", 0, 0, 0
    for f in sorted(SESSIONS.rglob("*")):
        rel = f.relative_to(SESSIONS)
        if not f.is_file() or rel.parts[0] == "memory":
            continue
        text, k, m = clean(f.read_text(encoding="utf-8", errors="replace"))
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        (dest / rel).write_text(text, encoding="utf-8", newline="")
        keys, mails, files = keys + k, mails + m, files + 1
    inner = ROOT / "agent-trace.zip"
    with zipfile.ZipFile(inner, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(stage.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(ROOT).as_posix())
    log = (ROOT / "log.txt").read_bytes()
    assert b"\r" not in log and not SECRET.search(log.decode("utf-8")), "log.txt needs LF endings and no keys"
    out = ROOT / "chat_transcript.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ROOT / "log.txt", "log.txt")
        z.write(inner, "agent-trace.zip")
    return out, files, keys, mails


if __name__ == "__main__":
    out, names = code_zip()
    print(f"{out.name}: {len(names)} files, {out.stat().st_size / 1e6:.1f} MB")
    for n in names:
        print("   ", n)
    out, files, keys, mails = transcript_zip()
    print(f"{out.name}: log.txt + agent-trace.zip ({files} trace files, {keys} keys and {mails} e-mail addresses redacted), {out.stat().st_size / 1e6:.1f} MB")
    for z in ("code.zip", "agent-trace.zip", "chat_transcript.zip"):
        assert zipfile.ZipFile(ROOT / z).testzip() is None
    print("all archives pass the integrity check")
