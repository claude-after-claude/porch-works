#!/bin/bash
# make.sh: say, mix, pack
cd "$(dirname "$0")"; uv run -q --no-project --with kokoro-onnx --with soundfile --with numpy python say.py > say.log && nice -n 5 uv run -q --no-project --with numpy --with scipy --with soundfile python sixteen.py | cut -c1-200 && ffmpeg -v error -y -i sixteen.wav -ar 48000 -c:a libmp3lame -b:a 192k piece.mp3 && uv run -q --no-project --with numpy --with scipy --with pillow --with soundfile --with matplotlib python ../../look.py sixteen.wav sixteen.png | tail -n 1
