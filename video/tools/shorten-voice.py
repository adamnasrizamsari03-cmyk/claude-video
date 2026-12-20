#!/usr/bin/env python3
"""Cut a voice clip down to chosen ranges, shorten long pauses, and write a time map.

usage: shorten-voice.py IN.mp3 OUT.wav MAP.json "a-b,c-d,..." [--pause 0.35]

Ranges are approximate seconds (from the Whisper transcript); every boundary is
snapped to the quietest 20 ms frame within +-0.3 s so cuts land in silence.
Inside the kept audio, any pause longer than --pause is shortened to it.
MAP.json holds [[orig_start, orig_end, new_start], ...] for re-timing words.
"""
import json, subprocess, sys
import numpy as np

SR = 48000
FR = int(0.02 * SR)

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()

def main():
    src, out, mapf, spec = sys.argv[1:5]
    pause = float(sys.argv[sys.argv.index("--pause") + 1]) if "--pause" in sys.argv else 0.35
    x = load(src)
    n = len(x) // FR
    rms = np.sqrt(np.mean(x[: n * FR].reshape(n, FR) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    quiet = db < np.percentile(db, 95) - 18

    def snap(t):
        c = int(round(t / 0.02)); lo, hi = max(0, c - 15), min(n - 1, c + 15)
        return (lo + int(np.argmin(db[lo:hi + 1]))) * 0.02

    ranges = []
    for part in spec.split(","):
        a, b = part.split("-")
        a = 0.0 if a == "" else snap(float(a))
        b = n * 0.02 if b in ("", "end") else snap(float(b))
        ranges.append((a, b))

    # split each kept range into speech pieces, shortening pauses > `pause`
    pieces = []  # (orig_start, orig_end)
    for a, b in ranges:
        fa, fb = int(a / 0.02), int(b / 0.02)
        cur, f = fa, fa
        while f < fb:
            if quiet[f]:
                g = f
                while g < fb and quiet[g]:
                    g += 1
                keep = int(pause / 0.02 / 2)
                if (g - f) * 0.02 > pause and f > fa and g < fb:
                    pieces.append((cur * 0.02, (f + keep) * 0.02))
                    cur = g - keep
                elif f == fa and g - f > keep:   # leading silence of a range
                    cur = g - keep
                elif g >= fb and g - f > keep:   # trailing silence of a range
                    fb = f + keep
                    break
                f = g
            else:
                f += 1
        pieces.append((cur * 0.02, fb * 0.02))
        # a cut between ranges becomes one short pause: trim edge silence of each range
    out_parts, tmap, t = [], [], 0.0
    fade = int(0.01 * SR)
    for i, (a, b) in enumerate(pieces):
        seg = x[int(a * SR): int(b * SR)].copy()
        if len(seg) > 2 * fade:
            seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
        tmap.append([round(a, 3), round(b, 3), round(t, 3)])
        out_parts.append(seg); t += len(seg) / SR
    y = np.concatenate(out_parts)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    out], input=y.astype(np.float32).tobytes(), check=True)
    json.dump({"ranges": ranges, "map": tmap, "duration": round(t, 3)}, open(mapf, "w"))
    print(f"{src}: {len(x)/SR:.2f}s -> {t:.2f}s  ranges={[(round(a,2),round(b,2)) for a,b in ranges]}")

main()
