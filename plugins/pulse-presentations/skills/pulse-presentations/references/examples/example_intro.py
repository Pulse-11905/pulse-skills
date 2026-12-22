import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
from lib import *
from lib import _set_font
prs = new_deck()
A = lambda s, n: f"intro_{s:02d}_{n}.png"
n = [1]
def new(ttl=None, hidden=False):
    n[0] += 1
    s = add_slide(prs, hidden)
    if ttl: title(s, ttl, n=n[0])
    else: logo(s); number(s, n[0])
    return s
def bl(items, size=17):
    return [(t, {"bullet": True, "size": size}) for t in items]

cover(prs, "היכרות")

def duties(ttl, ongoing, season, bottom, sz=17):
    s = new(ttl)
    for x, head, items in [(6.85, "שוטף", ongoing), (0.6, "עונה", season)]:
        card(s, x, 1.5, 5.88, 4.55)
        pill(s, x + 5.88 - 0.3 - 2.0, 1.7, 2.0, 0.6, head, size=22)
        tb(s, x + 0.3, 2.55, 5.28, 3.4, bl(items, sz), size=sz, color=CREAM2, space_after=5, name="List")
    pill(s, 0.6, 6.25, 12.13, 0.65, bottom, size=20)

duties("תחומי אחריות - צוות מכניקה",
 ["שימוש בכלי עבודה, בטיחות, יסודיות, דיוק", "ספירת מלאי ושמירה על ציוד וכלים", "סדר וניקיון בסדנא",
  "רכש, ניהול ובקרת חומרים – פרופילים, פלטות, צינורות וכו'",
  "רכש, ניהול ובקרת ציוד רובוט – מנועים, גלגלים, צירים, גירים וכו'", "למידה והתפתחות מקצועית"],
 ["תכנון בסיסי של הרובוט - Prototypes", "ייעוץ מכני לצוות שרטוט - לאשר שמדובר ברובוט שאפשר לבנות", "בניית מגרש",
  "בנייה והרכבת רובוט ב'", "בנייה והרכבת רובוט א'", "הכנת באמפרים", "תיקון ותפעול הרובוט בתחרות"],
 "השתתפות בפרויקטים טכנולוגיים")

def box(s, cx, y, w, h, text, fill, color, bold=False, line_=None, size=18):
    sh = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx - w / 2, y, w, h, fill, line_, 1, 0.12)
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; p._p.get_or_add_pPr().set("rtl", "1")
    r = p.add_run(); r.text = text; _set_font(r, size, bold, color, HEAD if bold else BODY)

def elbow(s, px, py, kids, ky):
    my = (py + ky) / 2
    line(s, px, py, px, my)
    xs = kids + [px]
    line(s, min(xs), my, max(xs), my)
    for k in kids: line(s, k, my, k, ky)

def org(ttl, top, head, mentors, kids, kw, topcx, headcx, mencx):
    s = new(ttl)
    box(s, topcx, 1.55, 3.0, 0.95, top, CREAM, DARK, True, size=22)
    box(s, headcx, 3.15, 3.0, 0.95, head, GOLD2, DARK, True, size=21)
    box(s, mencx, 3.15, 3.0, 0.95, mentors, GOLD2, DARK, False, size=19)
    elbow(s, topcx, 2.5, [headcx, mencx], 3.15)
    ky = 5.0
    cxs = kids[0]
    elbow(s, headcx, 4.1, cxs, ky)
    for cx, t in zip(cxs, kids[1]):
        box(s, cx, ky, kw, 1.0, t, CARD, CREAM, False, CARD_LINE, size=18)

org("מבנה צוותי - מכניקה", "מנטור ראשי", "ראש הצוות", "מנטורים נוספים ובוגרים",
    ([11.0, 7.0, 3.0], ["שאר חברי הצוות", "אחראי ציוד וכלים", "אחראי בניית מגרש"]), 3.4, 5.0, 7.0, 3.0)
duties("תחומי אחריות - צוות ייצור",
 ["שימוש בכלי עבודה, בטיחות, יסודיות, דיוק", "ספירת מלאי ושמירה על ציוד ומכונות", "סדר וניקיון בסדנא", "רכש, ניהול ובקרת מכונות"],
 ["ייצור חלקי הרובוט - רובוט ב'", "ייצור חלקי הרובוט - רובוט א'", "ייצור חלקי הרובוט לקבוצות שפונות אלינו"],
 "השתתפות בפרויקטים טכנולוגיים", sz=22)
org("מבנה צוותי - ייצור", "מנטור ראשי", "ראש הצוות", "מנטורים נוספים ובוגרים",
    ([11.45, 9.05, 6.65, 4.25, 1.85], ["אחראי תלת מימד", "אחראי CNC", "אחראי כרסומת", "אחראי מסור סרט ומחרטה", "אחראי לייזר"]), 2.2, 6.4, 8.2, 4.6)

# 6 teamwork
s = new("התנהלות צוותית")
def gear(kind, x, y, d, text, fill, color, size):
    g = shape(s, kind, x, y, d, d, fill, None, 0)
    tf = g.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.25)
    for i, t in enumerate(text):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER; p._p.get_or_add_pPr().set("rtl", "1")
        r = p.add_run(); r.text = t; _set_font(r, size, True, color, HEAD)
gear(MSO_SHAPE.GEAR_6, 0.7, 1.6, 2.6, ["תקציב", "הסברה", "קהילה"], CARD_LINE, CREAM, 16)
gear(MSO_SHAPE.GEAR_6, 3.3, 1.6, 2.6, ["צוותי רובוט", "נוספים"], CREAM, DARK, 16)
gear(MSO_SHAPE.GEAR_9, 1.7, 3.95, 3.2, ["שרטוט"], GOLD, DARK, 24)
card(s, 6.3, 1.5, 6.43, 5.3)
paras = [("ממשקים:", {"bold": True, "font": HEAD, "color": CREAM, "size": 22, "space_after": 8}),
 [("שרטוט וייצור – ", {"bullet": True, "bold": True, "color": CREAM, "font": HEAD, "size": 17}),
  ("הממשק הצמוד ביותר, עבודה משותפת רבה – תקשורת שוטפת, חלוקת עבודה, שיתופי פעולה, חברי צוות חופפים (יתרון).", {"size": 17})]]
paras += bl(["תוכנה", "אלקטרוניקה", "משאבים"], 17)
paras += [[("הסברה – ", {"bullet": True, "bold": True, "color": CREAM, "font": HEAD, "size": 17}), ("פרסי רובוט והסברה בפיט", {"size": 17})],
          [("קהילה – ", {"bullet": True, "bold": True, "color": CREAM, "font": HEAD, "size": 17}), ("פרויקטים קהילתיים טכנולוגיים", {"size": 17})]]
tb(s, 6.6, 1.7, 5.83, 4.9, paras, size=17, color=CREAM2, space_after=7, name="Interfaces")

# 7 timeline (hidden)
s = new("לוח זמנים צוותי", hidden=True)
pill(s, 0.6, 1.6, 12.13, 0.7, "התפתחות מקצועית – לאורך כל השנה", size=22)
ph = [("הכשרות בסיס", "מאי - יוני"), ("ספירת מלאי וסידור הציוד", "יוני"), ("פרויקט 1", "יולי - אוגוסט"),
      ("פרויקט אוף סיזן", "אוגוסט - אוקטובר"), ("פרויקט 2 והכנות לעונה", "אוקטובר-ינואר"), ("עונה ותחרויות", "ינואר-אפריל")]
cw, g = 1.85, 0.206
for i, (t, d) in enumerate(ph):
    x = 12.73 - cw - i * (cw + g)
    card(s, x, 2.9, cw, 1.9, fill=CARD if i < 5 else CREAM, line=CARD_LINE)
    circle_num(s, x + cw / 2 - 0.25, 3.05, 0.5, str(i + 1), fill=GOLD, size=16)
    tb(s, x + 0.1, 3.65, cw - 0.2, 1.1, [(t, {"bold": True, "align": "c"})], size=17, color=CREAM if i < 5 else DARK, font=HEAD, anchor="m", name="Phase")
    pill(s, x, 5.1, cw, 0.7, d, fill=CARD_LINE, color=CREAM, size=15, margin=0.05)

# 8 photo
s = new()
picture(s, A(8, 1), (W - 7.2) / 2, 1.4, 7.2, 5.4, mode="cover")

# 9 expectations
s = new("ציפיות")
items = ["השתתפות פעילה בהכשרות והסדנאות", "עבודה בבטיחות", "סדר וניקיון", "כבוד", "עבודת צוות", "מקצועיות", "יוזמה והגדלת ראש"]
cw = (12.13 - 3 * 0.3) / 4
for i, t in enumerate(items):
    r, c = divmod(i, 4)
    off = (cw + 0.3) / 2 if r == 1 else 0
    x = 12.73 - cw - c * (cw + 0.3) - off
    y = 1.7 + r * 2.7
    card(s, x, y, cw, 2.4)
    circle_num(s, x + cw - 0.25 - 0.6, y + 0.25, 0.6, str(i + 1), size=20)
    tb(s, x + 0.25, y + 1.0, cw - 0.5, 1.3, [(t, {"bold": True})], size=21, color=CREAM, font=HEAD, name="Expectation")

closing(prs, "בהצלחה!")
prs.save("out_intro.pptx"); print(len(prs.slides))
