"""Prüft Clip: Korrelation erstes Bild ↔ Startbild, Bewegung bei 0,5 s, größte Bildsprünge (Schnitte). python3 tools/clipcheck5.py clip.mp4 start.png"""
import sys, subprocess, numpy as np
from PIL import Image
clip, start = sys.argv[1], sys.argv[2]
W, H = 320, 180
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vf', f'fps=24,scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
s = np.asarray(Image.open(start).convert('L').resize((W, H)), np.float32)
def corr(a, b): a = a - a.mean(); b = b - b.mean(); return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))
d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
print(f'Bilder {len(fr)}  Korr(1. Bild, Start) {corr(fr[0], s):.3f}  Diff 0→0,5s {np.abs(fr[12]-fr[0]).mean():.1f}  mittl. Bildsprung {d.mean():.2f}  max {d.max():.2f} bei Bild {int(d.argmax())+1} ({(d.argmax()+1)/24:.1f}s)  Sprünge>6×Median: {[round((i+1)/24,1) for i in np.where(d > 6*np.median(d))[0]][:8]}')
