"""3x3 (or Nx3) contact sheet of all posters in OUT."""
import os, sys
from PIL import Image
from cities import CITIES
from common import OUT
keys = [k for k in (sys.argv[1:] or CITIES) if os.path.exists(os.path.join(OUT, f"{k}.png"))]
tw, th, g, cols = 600, 800, 40, 3
rows = (len(keys)+cols-1)//cols
S = Image.new("RGB", (cols*tw+(cols+1)*g, rows*th+(rows+1)*g), "#D3D7DC")
for i,k in enumerate(keys):
    im = Image.open(os.path.join(OUT, f"{k}.png")).resize((tw,th), Image.LANCZOS)
    S.paste(im, (g+(i%cols)*(tw+g), g+(i//cols)*(th+g)))
S.save(os.path.join(OUT, "contact_sheet.png")); print("saved", os.path.join(OUT, "contact_sheet.png"))
