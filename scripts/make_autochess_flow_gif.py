"""GIF per il post 20261218-autochess-publish: flusso automatico partita -> clip -> social."""
import math
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else "20261218-autochess-publish.gif"
S = 2  # supersampling
W, H = 800, 800
FONTS = "C:/Windows/Fonts/"

BG = (243, 239, 232)
CARD = (255, 255, 255)
INK = (30, 32, 45)
MUTED = (115, 115, 125)
LINE = (205, 200, 190)
ORANGE = (217, 119, 87)
ORANGE_SOFT = (248, 226, 216)
BLUE = (70, 120, 200)
GREEN = (40, 150, 85)
RED = (215, 60, 60)
SCREEN = (38, 42, 58)


def font(name, size):
    return ImageFont.truetype(FONTS + name, size * S)


F_TITLE = font("segoeuib.ttf", 30)
F_SUB = font("segoeui.ttf", 17)
F_H = font("segoeuib.ttf", 21)
F_T = font("segoeui.ttf", 16)
F_SMALL = font("segoeuib.ttf", 13)
F_FOOT = font("segoeuib.ttf", 21)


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
        a = layer.getchannel("A").point(lambda v: int(v * alpha))
        layer.putalpha(a)
    base.alpha_composite(layer)


def card(d, x0, y0, x1, y1):
    d.rounded_rectangle(box([x0 + 2, y0 + 3, x1 + 2, y1 + 3]), radius=s(16), fill=(225, 220, 210))
    d.rounded_rectangle(box([x0, y0, x1, y1]), radius=s(16), fill=CARD)


def text(d, xy, t, f, fill=INK, anchor="la"):
    d.text((s(xy[0]), s(xy[1])), t, font=f, fill=fill, anchor=anchor)


def check(d, cx, cy, r, color):
    d.ellipse(box([cx - r, cy - r, cx + r, cy + r]), fill=color)
    d.line(box([cx - r * 0.45, cy, cx - r * 0.1, cy + r * 0.38, cx + r * 0.5, cy - r * 0.35]),
           fill=(255, 255, 255), width=s(3), joint="curve")


# ---------- elementi ----------

def draw_title(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    text(d, (40, 28), "Una clip al giorno, senza toccare niente", F_TITLE)
    text(d, (40, 72), "Come si promuove da solo Autochess of Ages", F_SUB, MUTED)
    return l


def draw_card1(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    card(d, 40, 110, 760, 260)
    # schermo dell'emulatore
    d.rounded_rectangle(box([95, 122, 195, 248]), radius=s(10), fill=SCREEN)
    for i in range(1, 4):  # scacchiera stilizzata
        y = 122 + i * 31.5
        d.line(box([103, y, 187, y]), fill=(60, 66, 88), width=s(1))
    t = f / 9.0
    bx = 145 + 26 * math.sin(t)
    rx = 145 + 26 * math.sin(t * 1.3 + 2)
    d.ellipse(box([bx - 10, 150, bx + 10, 170]), fill=ORANGE)
    d.ellipse(box([rx - 10, 200, rx + 10, 220]), fill=BLUE)
    if (f // 4) % 3 == 0:  # scontro
        mx = (bx + rx) / 2
        d.line(box([mx - 6, 185, mx + 6, 185]), fill=(255, 220, 120), width=s(2))
    text(d, (260, 132), "1. Partita tra bot", F_H)
    text(d, (260, 172), "Claude avvia una partita sull'emulatore", F_T, MUTED)
    text(d, (260, 196), "e registra lo schermo del pc", F_T, MUTED)
    # REC
    if (f // 8) % 2 == 0:
        d.ellipse(box([668, 130, 680, 142]), fill=RED)
    text(d, (688, 136), "REC", F_SMALL, RED, "lm")
    return l


def draw_card2(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    card(d, 40, 300, 760, 450)
    cut = prog(f, 64, 86)
    # pellicola che si divide in 3 clip
    x0, total, y0, h = 62, 166, 328, 36
    gap = 14 * cut
    seg = (total - 2 * gap) / 3
    for i in range(3):
        sx = x0 + i * (seg + gap)
        col = ORANGE if cut >= 1 else (90, 96, 120)
        if 0 < cut < 1:
            col = tuple(int(a + (b - a) * cut) for a, b in zip((90, 96, 120), ORANGE))
        d.rounded_rectangle(box([sx, y0, sx + seg, y0 + h]), radius=s(5), fill=col)
        n = 3
        for k in range(n):  # fori della pellicola
            hx = sx + 6 + k * (seg - 12) / max(1, n - 1)
            d.rectangle(box([hx - 2, y0 + 4, hx + 2, y0 + 8]), fill=(255, 255, 255))
            d.rectangle(box([hx - 2, y0 + h - 8, hx + 2, y0 + h - 4]), fill=(255, 255, 255))
    # sottotitoli e onda vocale
    sub = prog(f, 82, 96)
    if sub > 0:
        w = 166 * sub
        d.rounded_rectangle(box([62, 380, 62 + w * 0.8, 390]), radius=s(4), fill=(200, 200, 208))
        d.rounded_rectangle(box([62, 396, 62 + w * 0.55, 406]), radius=s(4), fill=(200, 200, 208))
        bars = int(22 * sub)
        for k in range(bars):
            amp = 4 + 7 * abs(math.sin(k * 0.9 + f * 0.5))
            x = 64 + k * 7.5
            d.line(box([x, 425 - amp, x, 425 + amp]), fill=ORANGE, width=s(3))
    text(d, (260, 322), "2. Montaggio automatico", F_H)
    text(d, (260, 362), "taglia la partita in clip brevi", F_T, MUTED)
    text(d, (260, 386), "e aggiunge commenti scritti e vocali", F_T, MUTED)
    return l


def draw_card3(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    card(d, 40, 500, 390, 700)
    text(d, (64, 518), "3. Instagram", F_H)
    text(d, (64, 556), "API di Facebook Business", F_T, MUTED)
    text(d, (64, 580), "job programmato ogni giorno", F_T, MUTED)
    # orologio
    cx, cy, r = 88, 648, 22
    d.ellipse(box([cx - r, cy - r, cx + r, cy + r]), outline=INK, width=s(2))
    ang = f * 0.25
    d.line(box([cx, cy, cx + 15 * math.sin(ang), cy - 15 * math.cos(ang)]), fill=ORANGE, width=s(2))
    d.line(box([cx, cy, cx + 9 * math.sin(ang / 12), cy - 9 * math.cos(ang / 12)]), fill=INK, width=s(3))
    # caricamento
    p = prog(f, 122, 150)
    d.rounded_rectangle(box([130, 640, 360, 656]), radius=s(8), fill=(232, 228, 220))
    if p > 0:
        d.rounded_rectangle(box([130, 640, 130 + 230 * p, 656]), radius=s(8), fill=ORANGE if p < 1 else GREEN)
    if p >= 1:
        check(d, 142, 680, 9, GREEN)
        text(d, (158, 680), "clip pubblicata", F_SMALL, GREEN, "lm")
    else:
        text(d, (130, 680), "caricamento clip...", F_SMALL, MUTED, "lm")
    return l


def draw_card4(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    card(d, 410, 500, 760, 700)
    text(d, (434, 518), "4. TikTok", F_H)
    text(d, (434, 556), "API troppo complesse:", F_T, MUTED)
    text(d, (434, 580), "Claude carica i video dal browser", F_T, MUTED)
    filled = int(max(0, min(15, (f - 124) / 3)))
    cw, ch, gx, gy = 30, 18, 6, 6
    for i in range(15):
        col, row = i % 5, i // 5
        x = 434 + col * (cw + gx)
        y = 616 + row * (ch + gy)
        if i < filled:
            d.rounded_rectangle(box([x, y, x + cw, y + ch]), radius=s(4), fill=ORANGE)
        else:
            d.rounded_rectangle(box([x, y, x + cw, y + ch]), radius=s(4), outline=LINE, width=s(1))
    text(d, (624, 634), str(filled), font("segoeuib.ttf", 30), INK if filled < 15 else GREEN, "lm")
    text(d, (624, 662), "giorni", F_SMALL, MUTED, "lm")
    text(d, (624, 680), "programmati", F_SMALL, MUTED, "lm")
    return l


def draw_footer(f):
    l = new_layer()
    d = ImageDraw.Draw(l)
    text(d, (400, 748), "Ogni giorno: 1 clip su Instagram e 1 su TikTok", F_FOOT, INK, "mm")
    return l


def connectors(d, f):
    d.line(box([400, 260, 400, 300]), fill=LINE, width=s(2))
    split = prog(f, 98, 106)
    if split > 0:
        d.line(box([400, 450, 400, 475]), fill=LINE, width=s(2))
        d.line(box([400 - 185 * split, 475, 400 + 185 * split, 475]), fill=LINE, width=s(2))
        if split >= 1:
            d.line(box([215, 475, 215, 500]), fill=LINE, width=s(2))
            d.line(box([585, 475, 585, 500]), fill=LINE, width=s(2))


def along(path, t):
    """Punto a frazione t lungo una polilinea."""
    lens = [math.dist(path[i], path[i + 1]) for i in range(len(path) - 1)]
    tot = sum(lens)
    dist = t * tot
    for i, L in enumerate(lens):
        if dist <= L or i == len(lens) - 1:
            k = dist / L if L else 0
            (x0, y0), (x1, y1) = path[i], path[i + 1]
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        dist -= L


def token(d, x, y):
    d.rounded_rectangle(box([x - 11, y - 8, x + 11, y + 8]), radius=s(4), fill=ORANGE)
    d.polygon(box([x - 3, y - 4, x - 3, y + 4, x + 4, y]), fill=(255, 255, 255))


def frame(f):
    base = Image.new("RGBA", (W * S, H * S), BG + (255,))
    composite(base, draw_title(f), prog(f, 0, 8))
    d = ImageDraw.Draw(base)
    if f >= 20:
        connectors(d, f)
    composite(base, draw_card1(f), prog(f, 8, 20))
    if f >= 50:
        composite(base, draw_card2(f), prog(f, 50, 62))
    if f >= 108:
        composite(base, draw_card3(f), prog(f, 108, 120))
        composite(base, draw_card4(f), prog(f, 108, 120))
    if f >= 172:
        composite(base, draw_footer(f), prog(f, 172, 184))
    d = ImageDraw.Draw(base)
    if 42 <= f <= 60:
        x, y = along([(400, 250), (400, 310)], prog(f, 42, 60))
        token(d, x, y)
    if 98 <= f <= 120:
        t = prog(f, 98, 120)
        for side in (215, 585):
            x, y = along([(400, 445), (400, 475), (side, 475), (side, 510)], t)
            token(d, x, y)
    return base.convert("RGB").resize((W, H), Image.LANCZOS)


N = 232
frames = [frame(f) for f in range(N)]
pal = frames[-1].quantize(colors=255, method=Image.Quantize.MEDIANCUT)
out = [fr.quantize(palette=pal, dither=Image.Dither.NONE) for fr in frames]
durations = [50] * N
durations[-1] = 3000
out[0].save(OUT, save_all=True, append_images=out[1:], duration=durations, loop=0, optimize=True)
print("ok", OUT)
