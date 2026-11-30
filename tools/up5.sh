#!/bin/zsh
# GPU-Warteschlange SERVICE POINT: 720P-Clips assets-roh/v5/video/F<n>.mp4 -> 4K-Master (Real-ESRGAN x2plus, --fps 24) -> neu/assets/vid/<name>.mp4 (3840 all-intra) + -m (1920)
# Aufruf: tools/up5.sh F1:f1-glas F2:f2-buero ...  (wartet, bis Quelle da ist und keine fremde Hochrechnung läuft)
cd "${0:A:h}/.."
UP=~/Library/Caches/video-upscale; W=$UP/work/servicepoint
for pair in "$@"; do
  n=${pair%%:*}; name=${pair#*:}; src=assets-roh/v5/video/$n.mp4; m=$W/$n-4k.mp4
  until [[ -s $src ]]; do sleep 60; done
  if [[ ! -s $m ]]; then
    while pgrep -f "python[^ ]* [^ ]*upscale_vid[.]py --gewichte" >/dev/null; do sleep 60; done
    echo "$(date +%H:%M) start $n"
    $UP/venv/bin/python $UP/upscale_vid.py --gewichte $UP/RealESRGAN_x2plus.pth --in $src --out $m.tmp.mp4 --breite 3840 --fps 24 && mv $m.tmp.mp4 $m
  fi
  out=neu/assets/vid/$name
  ffmpeg -v error -y -i $m -an -vf "fps=24,unsharp=5:5:0.6" -c:v libx264 -preset medium -crf 26 -g 1 -keyint_min 1 -pix_fmt yuv420p -movflags +faststart $out.mp4
  ffmpeg -v error -y -i $m -an -vf "fps=24,scale=1920:-2:flags=lanczos,unsharp=5:5:0.6" -c:v libx264 -preset medium -crf 24 -g 1 -keyint_min 1 -pix_fmt yuv420p -movflags +faststart $out-m.mp4
  echo "$(date +%H:%M) fertig $n $(ls -la $out.mp4 $out-m.mp4 | awk '{printf "%s:%dMB ", $9, $5/1048576}')"
done
