#!/usr/bin/env bash
# Slides + voice WAVs -> narrated MP4 (H.264 + AAC, 1920x1080) and an SRT, one scene per still.
# Usage: assemble.sh <narration.json> <png-dir> <wav-dir> <out-base>
#   writes <out-base>.mp4 and <out-base>.srt
# Each scene lasts its WAV length + 0.4 s of silence. Plain cuts, no crossfade.
set -euo pipefail
narr=${1:?narration.json}; pngs=${2:?png dir}; wavs=${3:?wav dir}; out=${4:?out base path}
work=$(mktemp -d "${TMPDIR:-/tmp}/explainer-assemble.XXXXXX")
trap 'rm -rf "$work"' EXIT
ids=$(python3 -c 'import json,sys;print(" ".join(s["id"] for s in json.load(open(sys.argv[1]))["scenes"]))' "$narr")
: > "$work/list.txt"
for id in $ids; do
  wav="$wavs/$id.wav"; png="$pngs/$id.png"
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$wav")
  len=$(python3 -c 'import sys;print(f"{float(sys.argv[1])+0.4:.3f}")' "$dur")
  ffmpeg -v error -y -loop 1 -framerate 30 -i "$png" -i "$wav" \
    -filter_complex "[1:a]apad[a]" -map 0:v -map "[a]" -t "$len" \
    -c:v libx264 -preset medium -crf 18 -tune stillimage -pix_fmt yuv420p -r 30 \
    -c:a aac -b:a 192k -ar 44100 -ac 2 "$work/$id.mp4"
  echo "file '$work/$id.mp4'" >> "$work/list.txt"
  echo "scene $id: audio ${dur}s, clip ${len}s"
done
ffmpeg -v error -y -f concat -safe 0 -i "$work/list.txt" -c copy "$out.mp4"
python3 - "$narr" "$wavs" "$out.srt" <<'PY'
import json, subprocess, sys
narr, wavs, srt = sys.argv[1:4]
def ts(t):
    h, rem = divmod(int(t * 1000), 3600000); m, rem = divmod(rem, 60000); s, ms = divmod(rem, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"
lines, t, n = [], 0.0, 0
for sc in json.load(open(narr))["scenes"]:
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{wavs}/{sc['id']}.wav"], capture_output=True, text=True, check=True).stdout)
    # split the scene's text into sentences, time each by its share of the words
    parts = [p.strip() for p in sc["text"].replace("? ", "?|").replace(". ", ".|").replace("! ", "!|").split("|") if p.strip()]
    total = sum(len(p.split()) for p in parts) or 1
    cur = t
    for p in parts:
        d = dur * len(p.split()) / total
        n += 1
        lines.append(f"{n}\n{ts(cur)} --> {ts(cur + d)}\n{p}\n")
        cur += d
    t += dur + 0.4
open(srt, "w", encoding="utf8").write("\n".join(lines))
PY
echo "wrote $out.mp4 and $out.srt"
