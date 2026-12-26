#!/bin/bash
# DATOS=carpeta de trabajo (fotos preparadas, da.onnx, sans.ttf)   PY=python con opencv, numpy, pillow
A=$(cd "$(dirname "$0")" && pwd); cd "$DATOS" || exit 1; P=""
"$PY" "$A/son.py"
for q in "0 0 107" "1 107 214" "2 214 320" "3 320 426"; do set -- $q; "$PY" "$A/noche.py" video $2 $3 p$1.mp4 & P="$P $!"; done; wait $P
printf "file 'p0.mp4'\nfile 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\n" > l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.wav -map 0:v -map 1:a -af "aresample=192000,alimiter=limit=0.76:attack=2:release=60:level=false,aresample=48000" -c:v libx264 -preset medium -crf 20 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 14.2 reel.mp4
