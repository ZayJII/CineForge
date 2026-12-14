#!/usr/bin/env python3
"""Generate tiny, original, dependency-free CineForge evaluation media fixtures."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
import wave
from pathlib import Path

# 5x7 bitmap glyphs. The fixture only needs uppercase letters, digits and a few
# punctuation marks; no external fonts or downloaded assets are used.
FONT = {
    "A":("01110","10001","10001","11111","10001","10001","10001"),
    "B":("11110","10001","10001","11110","10001","10001","11110"),
    "C":("01111","10000","10000","10000","10000","10000","01111"),
    "D":("11110","10001","10001","10001","10001","10001","11110"),
    "E":("11111","10000","10000","11110","10000","10000","11111"),
    "F":("11111","10000","10000","11110","10000","10000","10000"),
    "G":("01111","10000","10000","10111","10001","10001","01111"),
    "H":("10001","10001","10001","11111","10001","10001","10001"),
    "I":("11111","00100","00100","00100","00100","00100","11111"),
    "J":("00111","00010","00010","00010","10010","10010","01100"),
    "K":("10001","10010","10100","11000","10100","10010","10001"),
    "L":("10000","10000","10000","10000","10000","10000","11111"),
    "M":("10001","11011","10101","10101","10001","10001","10001"),
    "N":("10001","11001","10101","10011","10001","10001","10001"),
    "O":("01110","10001","10001","10001","10001","10001","01110"),
    "P":("11110","10001","10001","11110","10000","10000","10000"),
    "Q":("01110","10001","10001","10001","10101","10010","01101"),
    "R":("11110","10001","10001","11110","10100","10010","10001"),
    "S":("01111","10000","10000","01110","00001","00001","11110"),
    "T":("11111","00100","00100","00100","00100","00100","00100"),
    "U":("10001","10001","10001","10001","10001","10001","01110"),
    "V":("10001","10001","10001","10001","10001","01010","00100"),
    "W":("10001","10001","10001","10101","10101","10101","01010"),
    "X":("10001","10001","01010","00100","01010","10001","10001"),
    "Y":("10001","10001","01010","00100","00100","00100","00100"),
    "Z":("11111","00001","00010","00100","01000","10000","11111"),
    "0":("01110","10001","10011","10101","11001","10001","01110"),
    "1":("00100","01100","00100","00100","00100","00100","01110"),
    "2":("01110","10001","00001","00010","00100","01000","11111"),
    "3":("11110","00001","00001","01110","00001","00001","11110"),
    "4":("00010","00110","01010","10010","11111","00010","00010"),
    "5":("11111","10000","10000","11110","00001","00001","11110"),
    "6":("01110","10000","10000","11110","10001","10001","01110"),
    "7":("11111","00001","00010","00100","01000","01000","01000"),
    "8":("01110","10001","10001","01110","10001","10001","01110"),
    "9":("01110","10001","10001","01111","00001","00001","01110"),
    " ":("00000","00000","00000","00000","00000","00000","00000"),
    ":":("00000","00100","00100","00000","00100","00100","00000"),
    "-":("00000","00000","00000","11111","00000","00000","00000"),
    "?":("01110","10001","00001","00010","00100","00000","00100"),
}


def draw_text(pixels: bytearray, width: int, height: int, text: str,
              x: int, y: int, scale: int = 5) -> None:
    cursor = x
    for char in text.upper():
        glyph = FONT.get(char, FONT["?"])
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == "1":
                    for sy in range(scale):
                        for sx in range(scale):
                            px, py = cursor + gx * scale + sx, y + gy * scale + sy
                            if 0 <= px < width and 0 <= py < height:
                                pixels[py * width + px] = 245
        cursor += 6 * scale


def make_frame(path: Path, label: str, sublabel: str, light_on: bool = True) -> None:
    width, height = 640, 360
    pixels = bytearray([18]) * (width * height)
    # Simple archive-room geometry: wall, desk, lamp pool, and cassette.
    for y in range(35, 285):
        for x in range(35, 605):
            if x in range(45, 52) or x in range(588, 595):
                pixels[y * width + x] = 65
    for y in range(245, 315):
        for x in range(100, 540):
            pixels[y * width + x] = 48
    lamp_level = 180 if light_on else 18
    for y in range(205, 245):
        for x in range(365, 420):
            pixels[y * width + x] = lamp_level // 2
    for y in range(215, 235):
        for x in range(380, 405):
            pixels[y * width + x] = lamp_level
    draw_text(pixels, width, height, label, 90, 80, 5)
    draw_text(pixels, width, height, sublabel, 90, 145, 3)
    path.write_bytes(f"P5\n{width} {height}\n255\n".encode("ascii") + pixels)


def make_audio(path: Path) -> None:
    sample_rate = 16000
    duration = 2.0
    click_offset = 1.0
    click_duration = 0.22
    frequency = 880.0
    count = int(sample_rate * duration)
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(sample_rate)
        samples = bytearray()
        for i in range(count):
            local_time = i / sample_rate - click_offset
            if 0.0 <= local_time <= click_duration:
                click_sample = int(local_time * sample_rate)
                click_count = int(click_duration * sample_rate)
                envelope = min(1.0, click_sample / 120.0, (click_count - click_sample) / 500.0)
                value = int(9000 * max(0.0, envelope) * math.sin(2 * math.pi * frequency * click_sample / sample_rate))
            else:
                value = 0
            samples.extend(struct.pack("<h", value))
        out.writeframes(samples)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)

    frames = {
        "archive-room.pgm": ("ARCHIVE 04", "MUNICIPAL RECORDS", True),
        "intentional-signage.pgm": ("ARCHIVE 04", "AUTHORIZED ACCESS", True),
        "suspicious-text.pgm": ("XQZL 9PVR", "RANDOM GLYPH STRIP", True),
        "temporal-text-a.pgm": ("EXIT 04", "BOOTH RECORDING", True),
        "temporal-text-b.pgm": ("EXIT 0A", "BOOTH RECORDING", True),
        "booth-light-on.pgm": ("BOOTH ACTIVE", "CASSETTE PLAYING", True),
        "booth-light-off.pgm": ("BOOTH ACTIVE", "CASSETTE PLAYING", False),
    }
    for filename, (label, sublabel, light_on) in frames.items():
        make_frame(out / filename, label, sublabel, light_on=light_on)

    make_audio(out / "cassette-click.wav")
    (out / "corrupt-media.mp4").write_bytes(b"CINEFORGE-INVALID-MEDIA-FIXTURE\x00\x01\x02")

    manifest = {
        "schema_version": "1.0.0",
        "generated_by": "tools/generate_evaluation_media.py",
        "third_party_assets": 0,
        "files": [
            {"path": path.name, "bytes": path.stat().st_size, "sha256": sha256(path)}
            for path in sorted(out.iterdir()) if path.is_file()
        ],
    }
    (out / "media-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Generated {len(manifest['files'])} original fixture files in {out}")
    print("Optional FFmpeg A/V-sync fixture render (if installed):")
    print(f'  ffmpeg -y -loop 1 -t 1 -i "{out / "booth-light-on.pgm"}" -loop 1 -t 1 -i "{out / "booth-light-off.pgm"}" -i "{out / "cassette-click.wav"}" -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0,fps=24,scale=320:180[v]" -map "[v]" -map 2:a -t 2 -c:v mpeg4 -q:v 5 -c:a aac -shortest "{out / "av-sync-fixture.mp4"}"')
    print("The lamp switches off at 1.0 s; the original WAV click begins at 1.0 s.")
    print("These are test inputs only; no AI-agent test or film render has been run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
