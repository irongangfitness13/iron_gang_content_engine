#!/usr/bin/env python3
"""Add full screen outro cards to the end of a finished video (rules/guides_and_ctas.md, END CARD).

The engine's own end card asset reads APPLY FOR COACHING, which only offer posts may use. Every other
feed video and demo renders with "endcard": false and gets its card here.

Usage:
  python3 scripts/outro_card.py IN.mp4 OUT.mp4 --font Inter-Black.ttf [--logo banner.png]
      [--guide "FREE LOW BACK GUIDE / COMMENT BACK FOR THE GUIDE"] [--seconds 2.5]

--guide adds the column X outro card before the standard card. Needs ffmpeg, ffprobe and Pillow.
Size and frame rate follow the input video. The cards are silent.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

STANDARD = "TRAIN WITH IRON GANG / irongangfit.com"


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", path],
                         check=True, capture_output=True, text=True).stdout
    streams = json.loads(out)["streams"]
    v = next(s for s in streams if s["codec_type"] == "video")
    w, h = int(v["width"]), int(v["height"])
    rot = next((int(d["rotation"]) for d in v.get("side_data_list", []) if "rotation" in d), 0)
    if abs(rot) % 180 == 90:
        w, h = h, w
    return w, h, v["r_frame_rate"], any(s["codec_type"] == "audio" for s in streams)


def card(text, w, h, font_path, logo, dest):
    img = Image.new("RGB", (w, h), (12, 12, 12))
    draw = ImageDraw.Draw(img)
    lines = [l.strip() for l in text.split(" / ") if l.strip()]
    blocks = []
    for i, line in enumerate(lines):
        size = int(min(w, h) * (0.10 if i == 0 else 0.058))
        while True:
            font = ImageFont.truetype(font_path, size)
            rows, row = [], ""
            for word in line.split():
                trial = (row + " " + word).strip()
                if row and draw.textlength(trial, font=font) > w * 0.84:
                    rows.append(row)
                    row = word
                else:
                    row = trial
            rows.append(row)
            if all(draw.textlength(r, font=font) <= w * 0.84 for r in rows) or size < 12:
                break
            size -= 2
        blocks.append((rows, font, size, (255, 255, 255) if i == 0 else (226, 52, 52)))
    total = sum(int(s * 1.2) * len(r) + int(s * 0.5) for r, f, s, c in blocks)
    y = (h - total) // 2
    if logo:
        mark = Image.open(logo).convert("RGBA")
        lw = int(min(w, h) * 0.4)
        mark = mark.resize((lw, int(mark.height * lw / mark.width)))
        img.paste(mark, ((w - lw) // 2, max(int(h * 0.06), y - mark.height - int(h * 0.04))), mark)
    for rows, font, size, color in blocks:
        for r in rows:
            draw.text((w / 2, y), r, font=font, fill=color, anchor="ma")
            y += int(size * 1.2)
        y += int(size * 0.5)
    img.save(dest)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--font", required=True)
    ap.add_argument("--logo")
    ap.add_argument("--guide")
    ap.add_argument("--seconds", type=float, default=2.5)
    a = ap.parse_args()
    if os.path.abspath(a.src) == os.path.abspath(a.out):
        sys.exit("OUT must be a different file from IN")
    w, h, fps, has_audio = probe(a.src)
    texts = ([a.guide] if a.guide else []) + [STANDARD]
    with tempfile.TemporaryDirectory() as tmp:
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", a.src]
        for i, t in enumerate(texts):
            png = os.path.join(tmp, f"card{i}.png")
            card(t, w, h, a.font, a.logo, png)
            cmd += ["-loop", "1", "-framerate", fps, "-t", str(a.seconds), "-i", png]
        n = len(texts)
        graph, pads = [], ""
        cmd += ["-f", "lavfi", "-t", str(a.seconds), "-i", "anullsrc=r=48000:cl=stereo"]
        src_audio = "[0:a:0]" if has_audio else None
        for i in range(n + 1):
            graph.append(f"[{i}:v:0]scale={w}:{h},setsar=1,fps={fps},format=yuv420p[v{i}]")
        if src_audio:
            graph.append(f"{src_audio}aresample=48000,aformat=channel_layouts=stereo[a0]")
            graph.append(f"[{n + 1}:a]asplit={n}" + "".join(f"[a{i}]" for i in range(1, n + 1)))
            pads = "".join(f"[v{i}][a{i}]" for i in range(n + 1))
            graph.append(f"{pads}concat=n={n + 1}:v=1:a=1[v][a]")
        else:
            graph.append("".join(f"[v{i}]" for i in range(n + 1)) + f"concat=n={n + 1}:v=1:a=0[v]")
        cmd += ["-filter_complex", ";".join(graph), "-map", "[v]"]
        if src_audio:
            cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
        cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-movflags", "+faststart", a.out]
        subprocess.run(cmd, check=True)
    print(f"{a.out}: added {' then '.join(texts)}")


if __name__ == "__main__":
    main()
