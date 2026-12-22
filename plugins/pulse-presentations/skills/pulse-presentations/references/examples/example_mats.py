import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
from lib import *
from lib import _set_font

prs = new_deck()
A = lambda s, n: f"mats_{s:02d}_{n}.png"
n = [1]
def new(ttl=None, hidden=False):
    n[0] += 1
    s = add_slide(prs, hidden)
    if ttl:
        title(s, ttl, n=n[0])
    else:
        logo(s); number(s, n[0])
    return s

def bl(items, size=None, extra=None):
    out = []
    for t in items:
        o = {"bullet": True}
        if extra: o.update(extra)
        if size: o["size"] = size
        out.append((t, o))
    return out

def grid(s, imgs, x, y, w, h, cols, gap=0.3, mode="auto"):
    """imgs in RTL order, filled row by row from the right."""
    rows = (len(imgs) + cols - 1) // cols
    cw = (w - gap * (cols - 1)) / cols
    ch = (h - gap * (rows - 1)) / rows
    for i, im in enumerate(imgs):
        r, c = divmod(i, cols)
        picture(s, im, x + w - cw - c * (cw + gap), y + r * (ch + gap), cw, ch, mode=mode)

def text_card(s, x, y, w, h, paras, size=20, anchor="m", fill=CARD, line_=CARD_LINE, color=CREAM2, pad=0.3, **kw):
    card(s, x, y, w, h, fill=fill, line=line_)
    return tb(s, x + pad, y + 0.12, w - 2 * pad, h - 0.24, paras, size=size, color=color, anchor=anchor, name="Text", **kw)

# 1 cover
cover(prs, "חומרי גלם", number=3)

# 2 matter
s = new("חומר")
picture(s, A(2, 1), 0.6, 1.5, 7.6, 5.3, mode="contain", pad=0.15)
card(s, 8.5, 1.5, 4.23, 5.3, fill=CREAM, line=None)
tb(s, 8.8, 1.8, 3.63, 4.7, [("חומר הוא כל דבר בעל מסה התופס נפח במרחב.", {"bold": True})], size=30, color=DARK, font=HEAD, anchor="m", line=1.1, name="Definition")

# 3 FIRST logo divider
s = new()
picture(s, A(3, 1), 2.4, 1.0, 8.53, 5.9, mode="contain", pad=0.2)

# 4 aluminum
s = new("אלומיניום")
picture(s, A(4, 1), 0.6, 1.5, 3.2, 2.6, mode="cover")
picture(s, A(4, 2), 0.6, 4.3, 3.2, 2.5, mode="contain")
text_card(s, 4.1, 1.5, 8.63, 3.55, bl([
    "מתכת קלה, צפיפותה שליש מצפיפות פלדה או נחושת.",
    "חשיל (מחושל בקלות, השני בחשילותו אחרי זהב), רקיע (מקום שישי ברקיעותו), מתגבש ומעוצב בקלות.",
    "רך יחסית ונוח לעיבוד שבבי.",
    "חסר תכונות מגנטיות.",
    "מוליך בצורה טובה חשמל וחום."]), size=20, space_after=7)
text_card(s, 4.1, 5.3, 5.5, 1.5, [
    ("אלומיניום 6061", {"bold": True, "size": 22, "font": HEAD, "color": DARK}),
    ("סגסוגת הכוללת בין מרכיביה העיקריים מגנזיום וסיליקון.", {"size": 18, "color": DARK})],
    fill=CREAM, line_=None, color=DARK, space_after=4)
pill(s, 9.85, 5.3, 2.88, 1.5, "היסוד השלישי בשכיחותו :)", size=20)

# 5 profile
s = new("פרופיל אלומיניום")
card(s, 6.0, 1.5, 6.73, 2.35, fill=CREAM, line=None)
tb(s, 6.3, 1.65, 6.13, 0.5, [("הכי נפוץ בסדנא (500 ק\"מ)", {"bold": True})], size=20, color=DARK, font=HEAD, name="Label")
tb(s, 6.3, 2.2, 6.13, 1.5, [("50/25/1.5", {"size": 54, "bold": True, "font": HEAD}), ("mm", {"size": 20, "font": "Arial"})], color=DARK, space_after=0, name="Stat")
card(s, 6.0, 4.1, 6.73, 1.65)
tb(s, 6.3, 4.2, 6.13, 0.45, [("פרופילים נוספים בשימוש", {"bold": True})], size=18, color=CREAM, font=HEAD, name="Label")
x = 12.43
for t, cw in [("50/25/3", 1.55), ("25/25/1.5", 1.65), ("50/50/1.5", 1.65), ("ועוד…", 1.0)]:
    pill(s, x - cw, 4.8, cw, 0.7, t, fill=CARD_LINE, color=CREAM, size=15, margin=0.04)
    x -= cw + 0.1
pill(s, 6.0, 6.0, 6.73, 0.8, "איפה משתמשים ברובוט?", size=22)
picture(s, A(5, 2), 0.6, 1.5, 5.1, 2.9, mode="contain")
picture(s, A(5, 3), 3.2, 4.7, 2.5, 2.1, mode="contain")
picture(s, A(5, 1), 0.6, 4.7, 2.3, 2.1, mode="contain")

# 6 profile uses
s = new("פרופיל אלומיניום - שימושים")
grid(s, [A(6, 3), A(6, 4), A(6, 2), A(6, 1), A(6, 5), A(6, 6)], 0.6, 1.5, 7.9, 5.3, cols=3, gap=0.25)
card(s, 8.8, 1.5, 3.93, 5.3)
for i, t in enumerate(["מרכב!", "מעלית", "מעלית טלסקופית", "חיזוק"]):
    y = 1.85 + i * 1.2
    circle_num(s, 12.73 - 0.3 - 0.7, y, 0.7, str(i + 1), size=22)
    tb(s, 8.95, y, 12.73 - 0.3 - 0.7 - 0.15 - 8.95, 0.7, [(t, {"bold": True})], size=24, color=CREAM, font=HEAD, anchor="m", name="Item")

# 7 item profile
s = new("פרופיל אייטם")
text_card(s, 7.9, 1.5, 4.83, 5.3, [("פרופיל מיוחד עם חריצים המאפשרים התממשקות עם חלקים ספציפיים.", {"bold": True})], size=28, font=HEAD, color=CREAM, line=1.1)
picture(s, A(7, 2), 0.6, 1.5, 7.0, 2.1, mode="contain")
picture(s, A(7, 1), 0.6, 3.85, 7.0, 2.95, mode="contain")

# 8 tube
s = new("צינור אלומיניום")
text_card(s, 8.6, 1.5, 4.13, 5.3, [
    ("צינור אלומיניום בגדלים שונים.", {"size": 22, "space_after": 18}),
    ("שימושים עיקריים:", {"bold": True, "color": CREAM, "font": HEAD, "size": 22})] + bl(["מעלית", "איסוף", "כננת"], size=22), size=22, anchor="t", pad=0.3)
picture(s, A(8, 1), 4.5, 1.5, 3.9, 2.55, mode="contain")
picture(s, A(8, 2), 0.6, 1.5, 3.65, 2.55, mode="contain")
picture(s, A(8, 3), 5.55, 4.3, 2.85, 2.5, mode="contain")
picture(s, A(8, 4), 2.55, 4.3, 2.75, 2.5, mode="contain")
picture(s, A(8, 5), 0.6, 4.3, 1.7, 2.5, mode="cover")

# 9 plate
s = new("פלטת אלומיניום")
picture(s, A(9, 1), 0.6, 1.5, 5.8, 3.9, mode="contain")
pill(s, 0.6, 5.7, 5.8, 1.0, "איפה משתמשים ברובוט?", size=22)
card(s, 6.7, 1.5, 6.03, 2.1, fill=CREAM, line=None)
tb(s, 7.0, 1.6, 5.43, 1.9, [("1-8 מ״מ", {"size": 48, "bold": True, "font": HEAD}), ("משטח אלומיניום 6061 קיים בעוביים שונים", {"size": 18, "bold": True})], color=DARK, anchor="m", space_after=2, name="Stat")
text_card(s, 6.7, 3.85, 6.03, 1.6, [("נוח לעבודה ב-CNC - ייצור פשוט של חלקים ופלטות מורכבות.", {})], size=22)
text_card(s, 6.7, 5.7, 6.03, 1.0, [("ניתן לכיפוף", {"bold": True, "font": HEAD, "color": CREAM})], size=24)

# 10 anywhere
s = new("בכל מקום שיש צורך..")
grid(s, [A(10, 1), A(10, 2), A(10, 3), A(10, 4)], 0.6, 1.5, 7.9, 5.3, cols=2, gap=0.3)
for i, t in enumerate(["מערכות", "חיזוק", "גירים", "מיכלים", "הגנה"]):
    y = 1.5 + i * 1.07
    card(s, 8.8, y, 3.93, 0.9)
    circle_num(s, 12.73 - 0.2 - 0.5, y + 0.2, 0.5, str(i + 1), size=16)
    tb(s, 8.95, y, 12.73 - 0.2 - 0.5 - 0.15 - 8.95, 0.9, [(t, {"bold": True})], size=24, color=CREAM, font=HEAD, anchor="m", name="Item")

# 11 shim
s = new("Shim אלומיניום")
text_card(s, 7.0, 1.5, 5.73, 5.3, [
    ("נייר אלומיניום דק.", {"bold": True, "size": 30, "font": HEAD, "color": CREAM, "space_after": 18}),
    ("בשימוש למניעת תזוזות עדינות בין רכיבים לצירים.", {"size": 24})], size=24)
picture(s, A(11, 1), 0.6, 1.5, 6.1, 5.3, mode="contain", pad=0.3)

# 12 shim photos
s = new("Shim אלומיניום")
for i, im in enumerate([A(12, 1), A(12, 2), A(12, 3), A(12, 4)]):
    cw = 2.85
    picture(s, im, 12.73 - cw - i * (cw + 0.243), 1.9, cw, 3.8, mode="cover")

# 13 shim photo
s = new("Shim אלומיניום")
picture(s, A(13, 1), (W - 4.0) / 2, 1.5, 4.0, 5.33, mode="cover")

# 14 blocks
s = new("גושי אלומיניום")
grid(s, [A(14, 1), A(14, 2), A(14, 3), A(14, 4)], 0.6, 1.5, 7.4, 5.3, cols=2, gap=0.3)
text_card(s, 8.3, 1.5, 4.43, 5.3, [
    ("גושי אלומיניום 6061 קיים בעוביים וגדלים שונים", {"bold": True, "font": HEAD, "color": CREAM, "size": 24, "space_after": 16}),
    ("בשימוש ליצירת רכיבים מורכבים.", {"space_after": 12}),
    ("עיבוד ב-CNC או בכרסומת / ייצור חיצוני.", {})], size=21, anchor="m", pad=0.3)

# 15 poly plate
s = new("פלטת פולי")
picture(s, A(15, 1), 0.6, 1.5, 3.7, 2.5, mode="contain")
picture(s, A(15, 2), 0.6, 4.2, 3.7, 2.6, mode="cover")
text_card(s, 4.6, 1.5, 8.13, 2.15, [("פוליקרבונט שם כללי למשפחת פולימרים סינתטיים תרמופלסטיים. פוליקרבונט בעל עמידות מעולה לנגיפה (עומס גדול לזמן קצר), עמידות טובה בחומרים חריפים וחום רב יחסית יחד עם תכונות שקיפות מצוינות.", {})], size=18, line=1.05)
pill(s, 7.0, 3.85, 5.73, 0.75, "לרוב אינו שביר ואף בעל תכונות גמישות", size=17, fill=CARD_LINE, color=CREAM, margin=0.08)
pill(s, 4.6, 3.85, 2.2, 0.75, "קל יותר מאלומיניום.", size=15, margin=0.05)
text_card(s, 8.7, 4.85, 4.03, 1.95, [("בסדנא", {"bold": True, "font": HEAD, "color": CREAM, "size": 20, "space_after": 4})] + bl(["פלטות 1-5 מ״מ לרוב", "נוח לשימוש ועיבוד ב-CNC"], size=17), size=17, anchor="m", pad=0.25, space_after=3)
text_card(s, 4.6, 4.85, 3.9, 1.95, [("צינור פולי", {"bold": True, "font": HEAD, "color": CREAM, "size": 20, "space_after": 4}), ("דומה מאוד לצינור אלומיניום אך לרוב ישומש במערכת ללא עומס.", {"size": 16})], size=16, anchor="m", pad=0.25, space_after=3)

# 16 poly uses
s = new("פלטת פולי - שימושים")
picture(s, A(16, 3), 3.9, 1.5, 4.6, 5.3, mode="contain")
picture(s, A(16, 1), 0.6, 1.5, 3.0, 2.5, mode="contain")
picture(s, A(16, 2), 0.6, 4.3, 3.0, 2.5, mode="contain")
card(s, 8.8, 1.5, 3.93, 5.3)
for i, t in enumerate(["פלטה לאלקטרוניקה", "איסוף", "חיזוק/ עיצוב", "מיכל"]):
    y = 1.85 + i * 1.2
    circle_num(s, 12.73 - 0.3 - 0.7, y, 0.7, str(i + 1), size=22)
    tb(s, 8.95, y, 12.73 - 0.3 - 0.7 - 0.15 - 8.95, 0.7, [(t, {"bold": True})], size=22, color=CREAM, font=HEAD, anchor="m", name="Item")

# 17 carbon
def material(ttl, imgs, para, facts, para_size=18, note=None):
    s = new(ttl)
    picture(s, imgs[0], 0.6, 1.5, 3.8, 2.4, mode="auto")
    picture(s, imgs[1], 0.6, 4.1, 3.8, 2.7, mode="auto")
    text_card(s, 4.7, 1.5, 8.03, 3.3 if note else 3.5, [(para, {})], size=para_size, line=1.08)
    y = 5.0 if note else 5.1
    if note:
        text_card(s, 4.7, 4.95, 8.03, 0.95, [(note, {"bold": True, "font": HEAD, "color": DARK})], size=17, fill=CREAM, line_=None, color=DARK)
        y = 6.05
    w = (8.03 - 0.3 * (len(facts) - 1)) / len(facts)
    for i, f in enumerate(facts):
        pill(s, 12.73 - w - i * (w + 0.3), y, w, 0.75 if note else 1.0, f, size=19)
    return s

material("קרבון", [A(17, 1), A(17, 2)],
         "חומר המורכב מסיבים דקים במיוחד המכילים בעיקר אטומי פחמן. קוטר הסיבים נע בין 0.005 ל-0.010 מילימטר. סיבי הפחמן מאורגנים בגבישים זעירים הסדורים בהתאמה טובה לאורך הסיב. מבנה זה מקנה להם חוזק רב יחסית לגודלם הזעיר.",
         ["יקר…", "יכול להגיע בפלטה/ צינור"], note="סיבי פחמן נמצאים בשימוש במוצרים הדורשים חוזק גבוה יחסית למשקל.")
# 18 delrin
material("דלרין", [A(18, 1), A(18, 2)],
         "חומר קשיח מאוד שגם עמיד מאוד מפני שחיקה ובעל רמת חיכוך נמוכה מאוד. שומר על צורתו היטב במצבים שבהם מופעל עליו לחץ או שהוא נושא משקל וכן במצבים שבהם הוא מקבל מכה. דלרין עמיד גם בפני חומרים רבים וכן, עמיד בפני טווח טמפרטורות רחב.",
         ["ניתן לכיפוף", "ייצור ב-CNC/ כרסומת"], para_size=19)

# 19 principles
s = new("עקרונות בסיס")
tb(s, 0.6, 1.4, 12.13, 0.5, [("צפיפות", {"bold": True})], size=22, color=CREAM, font=HEAD, name="Label")
dens = [("דלרין", "1.41"), ("קרבון", "1.75–2.00"), ("פולי", "1.22"), ("אלומיניום", "2.7")]
cw = (12.13 - 3 * 0.25) / 4
for i, (m, v) in enumerate(dens):
    x = 12.73 - cw - i * (cw + 0.25)
    card(s, x, 1.95, cw, 1.5)
    tb(s, x + 0.2, 2.02, cw - 0.4, 0.45, [(m, {"bold": True})], size=20, color=CREAM, font=HEAD, align="c", name="Material")
    tb(s, x + 0.2, 2.5, cw - 0.4, 0.9, [[(v, {"size": 26, "bold": True, "font": HEAD, "color": GOLD, "align": "c"}), (" g/cm³", {"size": 16, "font": "Arial", "color": MUTED})]], align="c", anchor="m", rtl=False, name="Density")
text_card(s, 0.6, 3.7, 12.13, 2.15, bl([
    "עובי גדול יותר ← עומס גדול יותר",
    "צפיפות גדולה יותר ← עומס גדול יותר",
    "צפיפות קטנה יותר ← פחות חירורים",
    "מערכות חיצוניות (איסוף) - סיכוי גבוה יותר לפגיעות - דורשות גמישות גדולה יותר"]), size=19, space_after=5)
pill(s, 0.6, 6.05, 12.13, 0.8, "מסקנה - להתאים חומר לשימוש!!! התאמת מבנה לתפקוד :)", size=22)

# 20 wood
s = new("עץ")
intro_card(s, 0.6, 1.45, 12.13, 1.05, ["בשימוש לבניית המגרש, אבות טיפוס וארגז הרובוט.", "לכל אחת מהמטרות נשתמש בסוג עץ שונה:"], size=19)
cols = [("קרש עץ אורן", A(20, 3), ["בניית מגרש", "רגלי ארגז רובוט"]),
        ("צפצפה", A(20, 1), ["אבות טיפוס", "פריטי לייזר"]),
        ("סנדוויץ'", A(20, 2), ["בניית מגרש", "אבות טיפוס", "ארגז הרובוט", "עגלה"])]
cw = (12.13 - 2 * 0.3) / 3
for i, (nm, im, uses) in enumerate(cols):
    x = 12.73 - cw - i * (cw + 0.3)
    card(s, x, 2.75, cw, 4.1)
    picture(s, im, x + 0.15, 2.9, cw - 0.3, 1.55, mode="cover")
    tb(s, x + 0.2, 4.55, cw - 0.4, 0.5, [(nm, {"bold": True})], size=22, color=CREAM, font=HEAD, name="Wood")
    tb(s, x + 0.2, 5.1, cw - 0.4, 1.7, bl(uses), size=17, color=CREAM2, space_after=3, name="Uses")

# 21 3D printing
s = new("הדפסה בתלת מימד")
picture(s, A(21, 1), 0.6, 1.5, 5.6, 5.3, mode="cover")
card(s, 6.5, 1.5, 6.23, 2.9)
pill(s, 12.73 - 0.3 - 2.2, 1.75, 2.2, 0.65, "קשיחים", size=22)
tb(s, 6.8, 2.65, 5.63, 1.6, [("ABS (Acrylonitrile Butadiene Styrene)", {"rtl": False, "align": "l"}), ("PLA (Polylactic Acid)", {"rtl": False, "align": "l"})], size=20, color=CREAM2, name="Rigid")
card(s, 6.5, 4.65, 6.23, 2.15)
pill(s, 12.73 - 0.3 - 2.2, 4.9, 2.2, 0.65, "גמישים", size=22)
tb(s, 6.8, 5.75, 5.63, 0.9, [("TPU (פוליאוריטן תרמופלסטי)", {})], size=20, color=CREAM2, name="Flexible")

# 22 PLA vs ABS
s = new("PLA מול ABS")
lw, pw, aw, g = 2.5, 4.8, 4.4, 0.2
xl = 12.73 - lw; xp = xl - g - pw; xa = xp - g - aw
pill(s, xp, 1.5, pw, 0.65, "PLA", size=24)
pill(s, xa, 1.5, aw, 0.65, "ABS", size=24)
rows = [("Performance", ["Higher strength", "Higher rigidity", "Stronger layer bond"],
         ["Higher impact resistance", "Higher flexibility", "Higher temperature resistance (higher Tg)"], 2.35, 1.75),
        ("Quality", ["Sharper details (features, corners, surfaces)"], [], 4.3, 1.1),
        ("Process", ["Lower warping", "Better odor", "Less particle emissions"], ["Lower risk of jamming"], 5.55, 1.3)]
for lab, p, a, y, h in rows:
    card(s, xl, y, lw, h, fill=CARD_LINE, line=None)
    tb(s, xl + 0.1, y, lw - 0.2, h, [(lab, {"bold": True, "rtl": False, "align": "c"})], size=18, color=CREAM, font=HEAD, anchor="m", name="Row label")
    for x, w, items in [(xp, pw, p), (xa, aw, a)]:
        card(s, x, y, w, h)
        if items:
            tb(s, x + 0.25, y, w - 0.5, h, [(t, {"bullet": True, "rtl": False, "align": "l"}) for t in items], size=17, color=CREAM2, anchor="m", space_after=2, rtl=False, name="Cell")

# 23 photos
s = new()
for i, im in enumerate([A(23, 2), A(23, 1)]):
    picture(s, im, 2.27 + (1 - i) * 4.6 if False else (W / 2 + 0.2 if i == 0 else W / 2 - 0.2 - 4.2), 1.2, 4.2, 5.6, mode="cover")

# 24 practice (hidden)
s = new("תרגול", hidden=True)
qa = [("באיזה חומר אשתמש לבניית מרכב סוורב בעונה עם הרבה הגנה?", "פרופיל 50/25/3"),
      ("באיזה חומר עדיף להשתמש לבניית מערכת איסוף שיוצאת מחוץ לרובוט?", "פולי 5 מ״מ"),
      ("באיזה חומר אבחר כדי להפחית במשקל אך בלי לפגוע בחוזק של המערכת?", "קרבון"),
      ("באיזה חומר עדיף שלא אעשה חירורים?", "פולי / דלרין")]
for i, (q, a) in enumerate(qa):
    y = 1.5 + i * 1.35
    card(s, 4.9, y, 7.83, 1.15)
    circle_num(s, 12.73 - 0.25 - 0.65, y + 0.25, 0.65, str(i + 1), size=20)
    tb(s, 5.1, y, 7.83 - 0.25 - 0.65 - 0.4 - 0.1, 1.15, [(q, {})], size=19, color=CREAM2, anchor="m", name="Question")
    pill(s, 0.6, y, 4.0, 1.15, a, size=24)

# 25 closing
closing(prs, "תודה רבה!")
prs.save("out_mats.pptx")
print("saved", len(prs.slides))
