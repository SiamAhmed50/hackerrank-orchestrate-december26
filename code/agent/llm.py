"""Small Gemini REST client: JSON output, on-disk cache, retry, and real token accounting."""
import base64
import hashlib
import json
import mimetypes
import os
import re
import threading
import time
import urllib.error
import urllib.request

from .data import CODE

CACHE = CODE / "cache"
URL = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"


class LLMError(RuntimeError):
    pass


class LLM:
    def __init__(self, model, offline=False, min_gap=0.0):
        self.model, self.offline, self.min_gap = model, offline, min_gap
        self.calls, self._last, self._lock = [], 0.0, threading.Lock()

    def json(self, purpose, prompt, schema, media=(), cases=(), offline=False):
        """`media` items: (path, start_ms, end_ms) ; window is only used for video."""
        parts, sig = [], []
        for path, start, end in media:
            raw = path.read_bytes()
            mime = mimetypes.guess_type(path.name)[0]
            part = {"inlineData": {"mimeType": mime, "data": base64.b64encode(raw).decode()}}
            if mime.startswith("video"):
                part["videoMetadata"] = {"fps": 4}
                if end is not None:
                    part["videoMetadata"] |= {"startOffset": f"{start / 1000:.1f}s", "endOffset": f"{end / 1000:.1f}s"}
            parts.append(part)
            sig.append([path.name, hashlib.sha256(raw).hexdigest(), part.get("videoMetadata")])
        parts.append({"text": prompt})
        key = hashlib.sha256(json.dumps([self.model, sig, prompt, schema], sort_keys=True).encode()).hexdigest()[:24]
        file = CACHE / f"{purpose}_{key}.json"
        if file.exists():
            hit = json.loads(file.read_text(encoding="utf-8"))
            self._log(purpose, hit["usage"], cases, True, key)
            return hit["data"]
        if self.offline or offline:
            raise LLMError(f"no cached answer for {purpose} and offline mode is on")
        body = {"contents": [{"role": "user", "parts": parts}],
                "generationConfig": {"temperature": 0, "responseMimeType": "application/json", "responseSchema": schema}}
        data, usage = self._post(body)
        CACHE.mkdir(exist_ok=True)
        file.write_text(json.dumps({"model": self.model, "purpose": purpose, "usage": usage, "data": data},
                                   ensure_ascii=False, indent=1), encoding="utf-8")
        self._log(purpose, usage, cases, False, key)
        return data

    def _log(self, purpose, usage, cases, cached, key):
        with self._lock:
            self.calls.append({"purpose": purpose, "model": self.model, "from_cache": cached, "key": key,
                               "cases": list(cases), **usage})

    def _post(self, body):
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            raise LLMError("GEMINI_API_KEY is not set")
        raw, err = json.dumps(body).encode(), None
        for attempt in range(6):
            with self._lock:
                wait = self._last + self.min_gap - time.time()
                self._last = max(time.time(), self._last + self.min_gap)
            if wait > 0:
                time.sleep(wait)
            req = urllib.request.Request(URL.format(self.model), data=raw,
                                         headers={"Content-Type": "application/json", "x-goog-api-key": key})
            try:
                with urllib.request.urlopen(req, timeout=300) as resp:
                    out = json.load(resp)
                text = "".join(p.get("text", "") for p in out["candidates"][0]["content"]["parts"] if not p.get("thought"))
                u = out.get("usageMetadata", {})
                return json.loads(text), {"input_tokens": u.get("promptTokenCount", 0),
                                          "output_tokens": u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0)}
            except urllib.error.HTTPError as e:
                err = f"HTTP {e.code}: {e.read().decode(errors='replace')[:1500]}"
                print(f"  retry {attempt + 1}: HTTP {e.code}", (re.search(r'"quotaId": "(\w[\w-]*)"', err) or [0, ""])[1], flush=True)
                if e.code not in (429, 500, 502, 503, 504):
                    break
                if "PerDay" in err:
                    break
                time.sleep(min(60, 5 * 2 ** attempt))
            except (KeyError, IndexError, json.JSONDecodeError, TimeoutError, OSError) as e:
                err = f"{type(e).__name__}: {e}"
                print(f"  retry {attempt + 1}: {err[:120]}", flush=True)
                time.sleep(2 * (attempt + 1))
        raise LLMError(err)


class Chain:
    """Try models in order. A saved answer from any of them is reused before a new call is made.
    When a model has used its daily quota it is skipped for the rest of the run."""

    def __init__(self, models, **kw):
        self.llms, self.spent = [LLM(m, **kw) for m in models], set()

    @property
    def calls(self):
        return [c for llm in self.llms for c in llm.calls]

    def json(self, *args, **kw):
        for llm in self.llms:
            try:
                return llm.json(*args, **kw, offline=True)
            except LLMError:
                pass
        err = LLMError("no model available")
        for llm in self.llms:
            if llm.model in self.spent:
                continue
            try:
                return llm.json(*args, **kw)
            except LLMError as e:
                err = e
                if "PerDay" in str(e):
                    self.spent.add(llm.model)
                print(f"  {llm.model}: {'daily quota used' if 'PerDay' in str(e) else str(e)[:100]}, trying the next model", flush=True)
        raise err
