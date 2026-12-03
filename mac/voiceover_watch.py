#!/usr/bin/env python3
"""Turn voiceover scripts in Dropbox into voice files with VoiceStudio, on Josh's Mac.

The Sunday and Wednesday runs write one script per video to
    Dropbox/Iron Gang Content Engine/6 Voiceover Scripts/<Clip ID>.txt
This script sends each new or edited one to the VoiceStudio app running on this Mac and saves
    Dropbox/Iron Gang Content Engine/7 Voiceovers/<Clip ID>.vo.mp3   (the narration)
    Dropbox/Iron Gang Content Engine/7 Voiceovers/<Clip ID>.vo.json  (word timings for captions)
Dropbox syncs them back, and the next run mixes them into the video.

Python 3 standard library only. Settings come from ~/.irongang-voiceover.json (see mac/README.md).
Run once:            python3 voiceover_watch.py
Check, change nothing: python3 voiceover_watch.py --dry-run
"""
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

CONFIG = Path.home() / ".irongang-voiceover.json"
DEFAULTS = {
    "dropbox": str(Path.home() / "Dropbox" / "Iron Gang Content Engine"),
    "voicestudio_url": "http://127.0.0.1:3900",
    "voice_id": "",                       # from: curl -s http://127.0.0.1:3900/v1/audio/voices
    "output_format": "mp3_44100_128",
    "max_words": 120,                     # refuse scripts longer than this (about 50 s of speech)
}


def log(msg):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), msg, flush=True)


def load_config():
    cfg = dict(DEFAULTS)
    if CONFIG.exists():
        cfg.update(json.loads(CONFIG.read_text()))
    if not cfg["voice_id"]:
        sys.exit(f"Set voice_id in {CONFIG} (list voices: curl -s {cfg['voicestudio_url']}/v1/audio/voices)")
    return cfg


def read_script(path):
    """Script text without comment lines (lines starting with #)."""
    lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines()]
    return " ".join(l for l in lines if l and not l.startswith("#")).strip()


def _post(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json"})
    key = os.environ.get("OMNIVOICE_API_KEY")
    if key:
        req.add_header("Authorization", f"Bearer {key}")
    with urllib.request.urlopen(req, timeout=600) as r:
        return r.read()


def synthesize(cfg, text):
    """Text to speech with VoiceStudio. -> (audio bytes, alignment dict or None).

    Tries the ElevenLabs-style route first (VoiceStudio 0.5.9 and newer: audio plus word timings).
    Older versions answer it with 404 Not Found or 405 Method Not Allowed; then it uses the OpenAI-style /v1/audio/speech route,
    which returns audio only (the engine transcribes the narration for captions instead).
    """
    base = cfg["voicestudio_url"].rstrip("/")
    try:
        raw = _post(f"{base}/elevenlabs/v1/text-to-speech/{cfg['voice_id']}/with-timestamps"
                    f"?output_format={cfg['output_format']}", {"text": text})
        data = json.loads(raw)
        if not data.get("audio_base64"):
            raise ValueError(f"no audio in VoiceStudio's answer (keys: {sorted(data)})")
        return base64.b64decode(data["audio_base64"]), data.get("alignment") or data.get("normalized_alignment")
    except urllib.error.HTTPError as e:
        if e.code not in (404, 405) or b"voice_not_found" in (e.read() or b""):
            raise
    audio = _post(f"{base}/v1/audio/speech",
                  {"model": "tts-1", "input": text, "voice": cfg["voice_id"], "response_format": "mp3"})
    if len(audio) < 1000:
        raise ValueError(f"VoiceStudio sent back {len(audio)} bytes, not audio: {audio[:200]!r}")
    return audio, None


def run(cfg, dry_run=False):
    root = Path(cfg["dropbox"]).expanduser()
    scripts, out = root / "6 Voiceover Scripts", root / "7 Voiceovers"
    if not scripts.is_dir():
        log(f"no scripts folder yet: {scripts}")
        return 0
    out.mkdir(exist_ok=True)
    made = 0
    for s in sorted(scripts.glob("*.txt")):
        clip = s.stem
        audio, timing = out / f"{clip}.vo.mp3", out / f"{clip}.vo.json"
        if audio.exists() and audio.stat().st_mtime >= s.stat().st_mtime:
            continue                                   # done, and the script hasn't changed since
        text = read_script(s)
        words = len(text.split())
        if not text:
            log(f"{clip}: empty script, skipped")
            continue
        if words > cfg["max_words"]:
            log(f"{clip}: {words} words is over the {cfg['max_words']} word limit, skipped")
            continue
        if dry_run:
            log(f"{clip}: would voice {words} words")
            continue
        try:
            data, alignment = synthesize(cfg, text)
        except urllib.error.HTTPError as e:
            log(f"{clip}: VoiceStudio said {e.code}: {e.read()[:300]!r}")
            continue
        except urllib.error.URLError as e:
            log(f"VoiceStudio isn't answering at {cfg['voicestudio_url']} ({e.reason}). Is the app open?")
            return 1
        except Exception as e:                        # one bad script shouldn't stop the rest
            log(f"{clip}: failed: {e}")
            continue
        tmp = audio.with_suffix(".part")
        tmp.write_bytes(data)
        if alignment:
            timing.write_text(json.dumps({"alignment": alignment}))
        tmp.replace(audio)                             # audio last, so a run never sees half a file
        made += 1
        log(f"{clip}: {words} words -> {audio.name}" + ("" if alignment else " (no word timings)"))
    if made:
        log(f"done: {made} voiceover(s)")
    return 0


if __name__ == "__main__":
    sys.exit(run(load_config(), dry_run="--dry-run" in sys.argv))
