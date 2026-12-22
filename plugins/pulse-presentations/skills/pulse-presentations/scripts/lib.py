import copy, os
from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.util import Emu, Pt, Inches
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

BG = "503321"
CARD = "3B2A14"
CARD_LINE = "5E4722"
DARK = "26180A"
CREAM = "F7E6A9"
CREAM2 = "F7EFDF"
MUTED = "C9B394"
GOLD = "FFC400"
GOLD2 = "D9A441"
HEAD = "Rubik"
BODY = "Assistant"

W, H = 13.333, 7.5
_HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(_HERE, "..", "assets")
TEMPLATE = os.path.join(ASSETS, "base.pptx")  # empty deck: 13.333x7.5in, blank layout
# folder with the images extracted from the source deck (see extract_images.py)
IMG_DIR = os.environ.get("PULSE_IMG_DIR", ASSETS)


def rgb(h):
    return RGBColor.from_string(h)


def new_deck():
    prs = Presentation(TEMPLATE)
    lst = prs.slides._sldIdLst
    for sldId in list(lst):
        prs.part.drop_rel(sldId.rId)
        lst.remove(sldId)
    return prs


def add_slide(prs, hidden=False):
    s = prs.slides.add_slide(prs.slide_layouts[0])
    for ph in list(s.placeholders):
        ph._element.getparent().remove(ph._element)
    cSld = s._element.find(qn("p:cSld"))
    bg = etree.SubElement(cSld, qn("p:bg"))
    cSld.remove(bg)
    cSld.insert(0, bg)
    bgPr = etree.SubElement(bg, qn("p:bgPr"))
    sf = etree.SubElement(bgPr, qn("a:solidFill"))
    c = etree.SubElement(sf, qn("a:srgbClr"))
    c.set("val", BG)
    etree.SubElement(bgPr, qn("a:effectLst"))
    if hidden:
        s._element.set("show", "0")
    return s


def _set_font(run, size, bold, color, font, italic=False):
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = rgb(color)
    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", "iw-IL" if font != "Arial" else "en-US")
    for tag in ("a:latin", "a:ea", "a:cs", "a:sym"):
        for e in rPr.findall(qn(tag)):
            rPr.remove(e)
    for tag in ("a:latin", "a:ea", "a:cs", "a:sym"):
        e = etree.SubElement(rPr, qn(tag))
        e.set("typeface", font)


def tb(slide, x, y, w, h, paras, size=16, bold=False, color=CREAM2, font=BODY,
       align="r", anchor="t", inset=0.0, space_after=6, line=None, name=None, rtl=True):
    """paras: list of str | (str, opts) | list-of-runs [(str, opts)...]
    opts: size,bold,color,font,bullet,align,space_after,italic"""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        box.name = name
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(inset)
    tf.margin_top = tf.margin_bottom = Inches(inset)
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    if isinstance(paras, str):
        paras = [paras]
    first = True
    for p in paras:
        para = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        if isinstance(p, str):
            runs, popts = [(p, {})], {}
        elif isinstance(p, tuple):
            runs, popts = [(p[0], p[1])], p[1]
        else:
            runs, popts = p, (p[0][1] if p else {})
        al = popts.get("align", align)
        para.alignment = {"r": PP_ALIGN.RIGHT, "l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER}[al]
        pPr = para._p.get_or_add_pPr()
        if rtl and popts.get("rtl", True):
            pPr.set("rtl", "1")
        para.space_after = Pt(popts.get("space_after", space_after))
        para.space_before = Pt(0)
        if line:
            para.line_spacing = line
        bullet = popts.get("bullet")
        if bullet:
            pPr.set("marL", str(int(Inches(0.32))))
            pPr.set("indent", str(-int(Inches(0.32))))
            bc = etree.SubElement(pPr, qn("a:buClr"))
            c = etree.SubElement(bc, qn("a:srgbClr")); c.set("val", GOLD)
            bf = etree.SubElement(pPr, qn("a:buFont")); bf.set("typeface", "Arial")
            bu = etree.SubElement(pPr, qn("a:buChar")); bu.set("char", "•" if bullet is True else bullet)
        for t, o in runs:
            r = para.add_run()
            r.text = t
            _set_font(r, o.get("size", size), o.get("bold", bold), o.get("color", color),
                      o.get("font", font), o.get("italic", False))
    return box


def shape(slide, kind, x, y, w, h, fill=CARD, line=CARD_LINE, lw=1.0, radius=0.08, name=None):
    sh = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        sh.name = name
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
    sh.shadow.inherit = False
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    return sh


def card(slide, x, y, w, h, fill=CARD, line=CARD_LINE, radius=0.07, name=None):
    r = min(0.5, radius * 1.0 / max(0.1, min(w, h)) * 1.0) if radius > 0.2 else radius
    return shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill, line, 1.0,
                 min(0.5, 0.18 / min(w, h)) if radius <= 0.2 else radius, name)


def pill(slide, x, y, w, h, text, fill=CREAM, color=DARK, size=18, bold=True, font=HEAD, margin=0.2):
    sh = shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill, None, 0, 0.5)
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    p._p.get_or_add_pPr().set("rtl", "1")
    r = p.add_run(); r.text = text
    _set_font(r, size, bold, color, font)
    return sh


def circle_num(slide, x, y, d, text, fill=CREAM, color=DARK, size=16):
    sh = shape(slide, MSO_SHAPE.OVAL, x, y, d, d, fill, None, 0)
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = text
    _set_font(r, size, True, color, HEAD)
    return sh


def line(slide, x1, y1, x2, y2, color=GOLD2, w=1.5):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color); c.line.width = Pt(w)
    return c


def logo(slide):
    im = Image.open(f"{ASSETS}/logo.png")
    h = 1.15; w = h * im.size[0] / im.size[1]
    p = slide.shapes.add_picture(f"{ASSETS}/logo.png", Inches(0.25), Inches(0.15), Inches(w), Inches(h))
    p.name = "PULSE logo"
    return p


def number(slide, n):
    tb(slide, 12.2, 6.95, 0.7, 0.3, [(str(n), {})], size=12, color=MUTED, align="l", name="Slide number")


def title(slide, text, size=36, n=None):
    tb(slide, 1.9, 0.45, 10.85, 0.8, [(text, {"bold": True})], size=size, color=CREAM, font=HEAD,
       align="r", anchor="m", name="Title")
    logo(slide)
    if n:
        number(slide, n)


def is_cutout(path):
    im = Image.open(path).convert("RGBA")
    w, h = im.size
    px = im.load()
    pts = []
    for i in range(0, w, max(1, w // 24)):
        pts += [px[i, 0], px[i, h - 1]]
    for j in range(0, h, max(1, h // 24)):
        pts += [px[0, j], px[w - 1, j]]
    n = 0
    for r, g, b, a in pts:
        if a < 40 or (r > 225 and g > 225 and b > 225):
            n += 1
    return n / len(pts) > 0.6


def picture(slide, path, x, y, w, h, mode="auto", pad=0.1, border=True, name=None):
    """Place image in rounded white tile (cutouts) or rounded cover-crop (photos)."""
    if path.startswith("/"):
        p = path
    else:
        p = os.path.join(IMG_DIR, path)
        if not os.path.exists(p):
            p = os.path.join(ASSETS, path)
    if mode == "auto":
        mode = "contain" if is_cutout(p) else "cover"
    iw, ih = Image.open(p).size
    if mode == "contain":
        shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, "FFFFFF", GOLD2 if border else None, 1.25,
              min(0.5, 0.14 / min(w, h)), name=(name or "Image tile"))
        bw, bh = w - 2 * pad, h - 2 * pad
        sc = min(bw / iw, bh / ih)
        pw, ph = iw * sc, ih * sc
        pic = slide.shapes.add_picture(p, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))
        if name: pic.name = name + " image"
        return pic
    pic = slide.shapes.add_picture(p, Inches(x), Inches(y), Inches(w), Inches(h))
    tr, ir = w / h, iw / ih
    if ir > tr:
        c = (1 - tr / ir) / 2; pic.crop_left = c; pic.crop_right = c
    else:
        c = (1 - ir / tr) / 2; pic.crop_top = c; pic.crop_bottom = c
    pic.auto_shape_type = MSO_SHAPE.ROUNDED_RECTANGLE
    pic._element.spPr.find(qn("a:prstGeom")).find(qn("a:avLst")).clear() if False else None
    try:
        pic.adjustments[0] = min(0.5, 0.14 / min(w, h))
    except Exception:
        pass
    if border:
        pic.line.color.rgb = rgb(GOLD2); pic.line.width = Pt(1.25)
    if name: pic.name = name
    return pic


def media_card(slide, x, y, w, h, img, caption=None, cap_size=15, img_frac=0.62, mode="auto", cap_bold_prefix=True):
    card(slide, x, y, w, h)
    ins = 0.14
    if caption:
        ih = (h - 2 * ins) * img_frac
        picture(slide, img, x + ins, y + ins, w - 2 * ins, ih, mode=mode)
        ty = y + ins + ih + 0.1
        tb(slide, x + ins + 0.05, ty, w - 2 * ins - 0.1, y + h - ty - ins, caption_runs(caption, cap_size),
           size=cap_size, color=CREAM2, name="Caption")
    else:
        picture(slide, img, x + ins, y + ins, w - 2 * ins, h - 2 * ins, mode=mode)


def caption_runs(caption, size):
    """'term - description' -> bold term + description. Plain text otherwise."""
    if isinstance(caption, list):
        return caption
    for sep in (" - ", " – "):
        if sep in caption and caption.index(sep) < 24:
            a, b = caption.split(sep, 1)
            return [[(a, {"bold": True, "color": CREAM, "size": size, "font": HEAD}), (" – " + b, {"size": size})]]
    return [(caption, {"size": size})]


def row_cards(slide, items, y, h, x0=0.6, x1=12.73, gap=0.3, cap_size=15, img_frac=0.62, mode="auto"):
    """items in RTL reading order (first = rightmost). item=(img, caption)"""
    n = len(items)
    cw = (x1 - x0 - gap * (n - 1)) / n
    for i, (img, cap) in enumerate(items):
        x = x1 - cw - i * (cw + gap)
        media_card(slide, x, y, cw, h, img, cap, cap_size, img_frac if cap else 1, mode)


def intro_card(slide, x, y, w, h, text, size=18, color=CREAM2):
    card(slide, x, y, w, h)
    paras = [(t, {}) for t in text] if isinstance(text, list) else [(text, {})]
    tb(slide, x + 0.3, y + 0.12, w - 0.6, h - 0.24, paras, size=size, color=color, anchor="m", name="Intro")


def note_pill(slide, text, y=6.3, h=0.62, size=18, x=0.6, w=12.13):
    pill(slide, x, y, w, h, text, size=size)


def cover(prs, title, number=None, series="הכשרות 2026", team="צוות מכניקה וייצור", title_size=None):
    """Opening slide (team template): half-bleed PULSE gear badge on the left, cream card on the right
    with '<number>. <title>' at the top and the series / team lines at the bottom, partner logos below.
    Example: cover(prs, "חיבורים", number=4)  ->  "4. חיבורים" / "הכשרות 2026" / "צוות מכניקה וייצור"."""
    s = add_slide(prs)
    # badge geometry (inches): centre (2.14, 3.53), ring radius 3.09, dark disc radius 3.37
    cx, cy, R, RD = 2.14, 3.53, 3.09, 3.37
    # cream card (its left side is hidden behind the dark disc)
    cd = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 3.6, 0.97, 12.13 - 3.6, 3.82, CREAM, None, 0, 0.06, name="Title card")
    disc = shape(s, MSO_SHAPE.OVAL, cx - RD, cy - RD, 2 * RD, 2 * RD, BG, None, 0, name="Badge disc")
    bw = 5.23; bh = 6.18
    s.shapes.add_picture(f"{ASSETS}/cover_badge.png", Inches(0), Inches(cy - R - 0.0), Inches(bw), Inches(bh)).name = "PULSE badge"
    # text, right-aligned inside the card
    txt = f"{number}. {title}" if number is not None else title
    if title_size is None:
        title_size = 54 if len(txt) <= 14 else (46 if len(txt) <= 20 else 40)
    tb(s, 5.9, 1.55, 5.33, 1.9, [(txt, {"bold": True})], size=title_size, color=DARK, font=HEAD,
       anchor="t", line=0.95, space_after=0, name="Title")
    tb(s, 5.9, 3.25, 5.33, 1.2, [(series, {"bold": True, "size": 30, "font": HEAD, "space_after": 2}),
                                 (team, {"bold": True, "size": 21, "font": HEAD})],
       color=DARK, anchor="b", space_after=0, name="Series")
    # partner logos, right-aligned under the card
    pr = Image.open(f"{ASSETS}/partners.png")
    ph = 1.41; pw = ph * pr.size[0] / pr.size[1]
    s.shapes.add_picture(f"{ASSETS}/partners.png", Inches(11.71 - pw), Inches(5.41), Inches(pw), Inches(ph)).name = "Partners"
    return s


def closing(prs, text, n=None):
    s = add_slide(prs)
    tb(s, 1.5, 0.75, 10.33, 1.3, [(text, {})], size=54, color=CREAM, font=HEAD, align="c", anchor="m", name="Title")
    im = Image.open(f"{ASSETS}/logo.png")
    h = 4.6; w = h * im.size[0] / im.size[1]
    s.shapes.add_picture(f"{ASSETS}/logo.png", Inches((W - w) / 2), Inches(2.3), Inches(w), Inches(h)).name = "PULSE logo"
    return s
