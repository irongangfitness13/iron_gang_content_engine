#!/usr/bin/env python3
"""Download Artlist voiceovers into Dropbox, on Josh's Mac (since 12/13/2026).

Why: the scheduled content runs make the voiceovers with Artlist, but their cloud machine can't
reach Artlist's file server to download the mp3. This Mac can.

The Wednesday run writes one link file per video:
    Dropbox/Iron Gang Content Engine/7 Voiceovers/<Clip ID>.vo.url   (one line: the mp3 link)
This script downloads each link that has no audio yet, or a newer link than its audio, to
    Dropbox/Iron Gang Content Engine/7 Voiceovers/<Clip ID>.vo.mp3
Dropbox syncs it, and the Sunday run mixes it into the video.

Python 3 standard library only. Optional settings: ~/.irongang-vo-fetch.json with
{"dropbox": "/path/to/Dropbox/Iron Gang Content Engine"} if Dropbox isn't at ~/Dropbox.
Run once:               python3 vo_fetch.py
Check, change nothing:  python3 vo_fetch.py --dry-run
"""
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

CONFIG = Path.home() / ".irongang-vo-fetch.json"
ALLOWED_HOSTS = ("cms-toolkit-artifacts.artlist.io", "mcp.artlist.io")
MIN_BYTES = 8_000          # anything smaller is an error page, not speech
MAX_BYTES = 20_000_000


def log(msg):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), msg, flush=True)


def folder():
    base = Path.home() / "Dropbox" / "Iron Gang Content Engine"
    cloud = Path.home() / "Library" / "CloudStorage" / "Dropbox" / "Iron Gang Content Engine"
    if not base.is_dir() and cloud.is_dir():
        base = cloud
    if CONFIG.exists():
        base = Path(json.loads(CONFIG.read_text()).get("dropbox", base))
    return base / "7 Voiceovers"


def read_link(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    return ""


def looks_like_mp3(data):
    return data[:3] == b"ID3" or (len(data) > 1 and data[0] == 0xFF and (data[1] & 0xE0) == 0xE0)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "vo-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read(MAX_BYTES + 1)


def run(dry):
    vo = folder()
    if not vo.is_dir():
        log(f"STOP: folder not found: {vo} (is Dropbox syncing? set the path in {CONFIG})")
        return 1
    # List the folder ourselves: Path.glob hides a macOS privacy block and returns nothing,
    # which made a blocked run look like "nothing to do" (found 12/13/2026).
    try:
        names = os.listdir(vo)
    except OSError as e:
        log(f"STOP: can't read {vo}: {type(e).__name__}: {e}. macOS is blocking python3 from the "
            "Dropbox folder; see 'If the log says can't read' in the README")
        return 1
    links = sorted(vo / n for n in names if n.endswith(".vo.url") and not n.startswith("."))
    log(f"CHECK {vo}: {len(links)} link file(s)")
    problems = 0
    for link_file in links:
        clip = link_file.name[: -len(".vo.url")]
        mp3 = vo / f"{clip}.vo.mp3"
        try:
            if mp3.exists() and mp3.stat().st_mtime >= link_file.stat().st_mtime:
                continue
            url = read_link(link_file)
        except OSError as e:
            # Dropbox on macOS keeps new files online-only; a background job can't make Dropbox
            # download them and gets "Resource deadlock avoided" (found 12/16/2026). Skip this one
            # and keep going instead of crashing the whole run.
            log(f"WAIT {clip}: can't open the link file yet ({type(e).__name__}: {e}). Make the "
                "'7 Voiceovers' folder available offline in Dropbox; see the README")
            problems += 1
            continue
        host = urllib.request.urlparse(url).hostname if url.startswith("https://") else None
        if host not in ALLOWED_HOSTS:
            log(f"SKIP {clip}: link is not an https Artlist link")
            problems += 1
            continue
        if dry:
            log(f"WOULD DOWNLOAD {clip}")
            continue
        try:
            data = fetch(url)
        except Exception as e:  # network or HTTP error; try again next time
            log(f"FAIL {clip}: {type(e).__name__}: {e}")
            problems += 1
            continue
        if not (MIN_BYTES <= len(data) <= MAX_BYTES) or not looks_like_mp3(data):
            log(f"FAIL {clip}: not an mp3 ({len(data)} bytes); the link may have expired")
            problems += 1
            continue
        tmp = vo / f".{clip}.vo.mp3.part"
        tmp.write_bytes(data)
        os.replace(tmp, mp3)
        log(f"OK {clip}: {len(data) // 1024} KB")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(run("--dry-run" in sys.argv[1:]))
