"""GIF per il post 20261219-anthropic-dormite-a-natale: gennaio 2026 vs dicembre 2026 vs 2027."""
import math
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "20261219-anthropic-dormite-a-natale.gif"
PREVIEW = len(sys.argv) > 2 and sys.argv[2] == "--preview"
S = 2
W, H = 800, 800
FONTS = "C:/Windows/Fonts/"

BG = (243, 239, 232)
CARD = (255, 255, 255)
INK = (30, 32, 45)
MUTED = (115, 115, 125)
LINE = (220, 215, 205)
ORANGE = (217, 119, 87)
GREEN = (40, 150, 85)
SCREEN = (38, 42, 58)
CODE = [(120, 170, 230), (200, 200, 210), (217, 160, 110), (150, 200, 140)]


def font(name, size):
    return ImageFont.truetype(FONTS + name, size * S)


F_TITLE = font("segoeuib.ttf", 30)
F_SUB = font("segoeui.ttf", 17)
F_TAG = font("segoeuib.ttf", 14)
F_H = font("segoeuib.ttf", 21)
F_T = font("segoeui.ttf", 16)
F_TASK = font("segoeui.ttf", 15)
F_BIG = font("segoeuib.ttf", 44)
F_Q = font("segoeuib.ttf", 64)


def s(v):
    return int(round(v * S))


def box(v):
    return [s(x) for x in v]


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def prog(f, a, b):
    return ease((f - a) / (b - a))


def new_layer():
    return Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))


def composite(base, layer, alpha):
    if alpha <= 0:
        return
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    base.alpha_composite(layer)


def card(d, x0, y0, x1, y1):
    d.rounded_rectangle(box([x0 + 2, y0 + 3, x1 + 2, y1 + 3]), radius=s(16), fill=(225, 220, 210))
    d.rounded_rectangle(box([x0, y0, x1, y1]), radius=s(16), fill=CARD)


def text(d, xy, t, f, fill=INK, anchor="la"):
    d.text((s(xy[0]), s(xy[1])), t, font=f, fill=fill, anchor=anchor)


def tag(d, x, y, t, color):
    w = d.textlength(t, font=F_TAG) / S
    d.rounded_rectangle(box([x, y, x + w + 20, y + 24]), radius=s(12), fill=color)
    text(d, (x + 10, y + 12), t, F_TAG, (255, 255, 255), "lm")


def check(d, cx, cy, r, color):
    d.ellipse(box([cx - r, cy - r, cx + r, cy + r]), fill=color)
    d.line(box([cx - r * 0.45, cy, cx - r * 0.1, cy + r * 0.38, cx + r * 0.5, cy - r * 0.35]),
           fill=(255, 255, 255), width=s(2), joint="curve")


def draw_title(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    text(d, (40, 28), "Il mio 2026 con l'IA", F_TITLE)
    text(d, (40, 72), "e cosa promettono per il 2027", F_SUB, MUTED)
    return l


# riga di codice: (indentazione, [(lunghezza, colore)])
CODE_LINES = [
    (0, [(40, 0), (70, 1)]),
    (1, [(30, 2), (50, 1), (25, 3)]),
    (1, [(60, 1), (35, 0)]),
    (2, [(45, 3), (40, 1)]),
    (1, [(25, 2)]),
]


def draw_card1(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    card(d, 40, 110, 760, 290)
    tag(d, 64, 128, "GENNAIO 2026", MUTED)
    text(d, (64, 172), "Il codice lo scrivo anche io", F_H)
    text(d, (64, 210), "e l'IA la guido", F_T, MUTED)
    text(d, (64, 234), "un passo alla volta", F_T, MUTED)
    # editor
    ex0, ey0, ex1, ey1 = 400, 128, 736, 272
    d.rounded_rectangle(box([ex0, ey0, ex1, ey1]), radius=s(10), fill=SCREEN)
    for i, c in enumerate([(230, 90, 80), (230, 180, 70), (90, 190, 100)]):
        d.ellipse(box([ex0 + 14 + i * 14, ey0 + 12, ex0 + 22 + i * 14, ey0 + 20]), fill=c)
    # caratteri digitati: lento, un pezzo alla volta
    typed = max(0, (f - 16) * 6)
    y = ey0 + 34
    cur = None
    for indent, parts in CODE_LINES:
        x = ex0 + 16 + indent * 18
        for ln, ci in parts:
            if typed <= 0:
                break
            w = min(ln, typed)
            d.rounded_rectangle(box([x, y, x + w, y + 9]), radius=s(3), fill=CODE[ci])
            typed -= ln
            x += w + 8
            cur = (x - 4, y)
        if typed <= 0:
            break
        y += 21
    if cur is None:
        cur = (ex0 + 16, ey0 + 34)
    if (f // 6) % 2 == 0:
        d.rectangle(box([cur[0], cur[1] - 2, cur[0] + 2, cur[1] + 11]), fill=(240, 240, 240))
    return l


TASKS = [
    ("pianifica il lavoro", 82, 112),
    ("si collega al server", 86, 124),
    ("installa i programmi", 92, 120),
    ("usa il browser", 88, 130),
]


def draw_card2(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    card(d, 40, 320, 760, 560)
    tag(d, 64, 338, "DICEMBRE 2026", ORANGE)
    text(d, (64, 382), "L'IA porta avanti il lavoro", F_H)
    text(d, (64, 420), "da sola, più attività insieme.", F_T, MUTED)
    text(d, (64, 444), "Io pianifico e controllo.", F_T, MUTED)
    for i, (name, a, b) in enumerate(TASKS):
        y = 346 + i * 52
        text(d, (400, y), name, F_TASK, INK)
        p = prog(f, a, b)
        d.rounded_rectangle(box([400, y + 24, 700, y + 34]), radius=s(5), fill=(236, 232, 224))
        if p > 0:
            d.rounded_rectangle(box([400, y + 24, 400 + 300 * p, y + 34]), radius=s(5),
                                fill=GREEN if p >= 1 else ORANGE)
        if p >= 1:
            check(d, 722, y + 29, 10, GREEN)
    return l


def draw_card3(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    card(d, 40, 590, 760, 760)
    tag(d, 64, 608, "2027", INK)
    text(d, (64, 652), "\"10 volte quest'anno\"", F_H)
    q = prog(f, 172, 182)
    if q > 0:
        text(d, (64, 690), "Lo scopriremo.", F_T, MUTED)
        text(d, (64, 714), "Intanto, buone feste.", F_T, MUTED)
    # barra x10 che accelera e si ferma
    p = prog(f, 144, 170) ** 1.6 * 0.62
    if f > 170:
        p = 0.62 + 0.006 * math.sin(f * 0.9) * max(0, 1 - (f - 170) / 40)
    bx0, bx1, by = 400, 690, 668
    d.rounded_rectangle(box([bx0, by, bx1, by + 16]), radius=s(8), fill=(236, 232, 224))
    for k in range(1, 10):  # tacche
        x = bx0 + (bx1 - bx0) * k / 10
        d.line(box([x, by + 20, x, by + 26]), fill=LINE, width=s(1))
    if p > 0:
        d.rounded_rectangle(box([bx0, by, bx0 + (bx1 - bx0) * p, by + 16]), radius=s(8), fill=ORANGE)
    text(d, (bx0, by - 30), "1x", F_TAG, MUTED, "lm")
    text(d, (bx1, by - 30), "10x", F_TAG, MUTED, "rm")
    if q > 0:
        qa = int(255 * q)
        qc = tuple(int(BG[i] + (ORANGE[i] - BG[i]) * q) for i in range(3))
        text(d, (722, 676), "?", F_Q, qc, "mm")
    return l


def frame(f):
    base = Image.new("RGBA", (W * S, H * S), BG + (255,))
    composite(base, draw_title(f), prog(f, 0, 8))
    composite(base, draw_card1(f), prog(f, 6, 16))
    if f >= 70:
        composite(base, draw_card2(f), prog(f, 70, 80))
    if f >= 132:
        composite(base, draw_card3(f), prog(f, 132, 142))
    return base.convert("RGB").resize((W, H), Image.LANCZOS)


N = 236
frames = [frame(f) for f in range(N)]
pal = frames[-1].quantize(colors=255, method=Image.Quantize.MEDIANCUT)
out = [fr.quantize(palette=pal, dither=Image.Dither.NONE) for fr in frames]
durations = [50] * N
durations[-1] = 3000
out[0].save(OUT, save_all=True, append_images=out[1:], duration=durations, loop=0, optimize=True)
if PREVIEW:
    stem = OUT.rsplit(".", 1)[0]
    for k in (60, 105, 160, N - 1):
        frames[k].save(f"{stem}-f{k}.png")
print("ok", OUT)
