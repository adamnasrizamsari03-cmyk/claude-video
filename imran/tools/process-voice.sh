#!/usr/bin/env bash
# Clean + level one recording per section: ./tools/process-voice.sh in.m4a assets/voice/01-intro.mp3
set -euo pipefail
ffmpeg -v error -y -i "$1" -af "highpass=f=80,afftdn=nf=-40,loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 -ac 1 -c:a libmp3lame -b:a 160k "$2"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$2"
