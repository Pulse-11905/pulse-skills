"""Extract every picture of a source pptx, with its crop applied, as PNG.
usage: python extract_images.py source.pptx PREFIX OUTDIR
Files: OUTDIR/PREFIX_<slide 2 digits>_<n>.png ; also prints position (inches) so you can
infer reading order / which caption belongs to which picture."""
import sys, os, io
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE as T
def walk(shapes):
    for s in shapes:
        if s.shape_type == T.GROUP: yield from walk(s.shapes)
        else: yield s
src, prefix, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
for i, sl in enumerate(Presentation(src).slides, 1):
    n = 0
    for s in walk(sl.shapes):
        if s.shape_type != T.PICTURE: continue
        n += 1
        im = Image.open(io.BytesIO(s.image.blob)).convert("RGBA"); w, h = im.size
        im = im.crop((int(w*s.crop_left), int(h*s.crop_top), int(w*(1-s.crop_right)), int(h*(1-s.crop_bottom))))
        fn = f"{prefix}_{i:02d}_{n}.png"; im.save(os.path.join(out, fn))
        print(fn, im.size, f"x={s.left/914400:.1f} y={s.top/914400:.1f} w={s.width/914400:.1f} h={s.height/914400:.1f}")
