"""Contact sheet: python sheet.py OUT.jpg COLS W H FILE [FILE ...] (labels = file stems)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
out, cols, w, h, *files = sys.argv[1:]
cols, w, h = int(cols), int(w), int(h)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22)
rows = (len(files) + cols - 1) // cols
S = Image.new('RGB', (cols * w, rows * (h + 36)), 'white')
d = ImageDraw.Draw(S)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB').resize((w, h))
    x, y = (i % cols) * w, (i // cols) * (h + 36)
    S.paste(im, (x, y + 36))
    d.text((x + 8, y + 6), Path(f).stem, fill='black', font=font)
S.save(out, quality=88)
print(out, S.size)
