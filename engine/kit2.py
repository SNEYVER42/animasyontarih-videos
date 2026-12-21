"""s57-s61 ortak ek çizimler: countryball, zırhlı/buharlı gemi, detaylı karakter, Kore/Japon gemileri,
kervan/deve, altın, grafik, kuşatma kulesi, globe izdüşümü. Hepsi 1080x1920 tuval üzerinde PIL RGBA."""
import math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import tarih as T
from tarih import W, H, ease, prog, fade, clamp

def layer(): return Image.new("RGBA", (W, H))

def k(ep, frag, i):
    """i. cümleden sonra frag ile başlayan kelimenin zamanı; bulunamazsa cümle başı + 0,3."""
    try: return ep.at(frag, ep.s(i) - 0.05)
    except (KeyError, IndexError): return ep.s(min(i, len(ep.S) - 1)) + 0.3

def marker(im, c, t0, t, col=T.RED, r=13):
    """PIL RGBA üzerine kırmızı/renkli nokta + nabız halkası."""
    u = prog(t, t0, t0 + 0.4)
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); x, y = float(c[0]), float(c[1])
    rr = r * (0.3 + 0.7 * ease(u) + 0.15 * math.sin(min(u, 1) * math.pi))
    ph = ((t - t0) % 1.4) / 1.4; rp = r + 40 * ph
    d.ellipse((x - rp, y - rp, x + rp, y + rp), outline=col + (int(204 * (1 - ph) * ease(u)),), width=3)
    d.ellipse((x - rr - 4, y - rr - 4, x + rr + 4, y + rr + 4), fill=(250, 244, 230, int(255 * ease(u))))
    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=col + (int(255 * ease(u)),))
    im.alpha_composite(lay)

def pop(t, t0, d=0.35): return ease(prog(t, t0, t0 + d))

# ---------------- bayraklar ----------------
def draw_flag(d, box, kind):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    if kind == "de":  # Alman İmparatorluğu: siyah-beyaz-kırmızı
        for i, c in enumerate(((20, 20, 20), (250, 250, 250), (210, 30, 40))): d.rectangle((x0, y0 + h * i / 3, x1, y0 + h * (i + 1) / 3), fill=c)
    elif kind == "ru":
        for i, c in enumerate(((250, 250, 250), (30, 60, 170), (210, 30, 40))): d.rectangle((x0, y0 + h * i / 3, x1, y0 + h * (i + 1) / 3), fill=c)
    elif kind == "it":
        for i, c in enumerate(((20, 140, 70), (250, 250, 250), (210, 40, 50))): d.rectangle((x0 + w * i / 3, y0, x0 + w * (i + 1) / 3, y1), fill=c)
    elif kind == "uk":
        d.rectangle(box, fill=(20, 40, 110)); lw = max(3, int(h * 0.12))
        d.line([(x0, y0), (x1, y1)], fill=(250, 250, 250), width=lw * 2); d.line([(x0, y1), (x1, y0)], fill=(250, 250, 250), width=lw * 2)
        d.line([(x0, y0), (x1, y1)], fill=(200, 30, 40), width=lw); d.line([(x0, y1), (x1, y0)], fill=(200, 30, 40), width=lw)
        d.rectangle((x0 + w * 0.42, y0, x0 + w * 0.58, y1), fill=(250, 250, 250)); d.rectangle((x0, y0 + h * 0.38, x1, y0 + h * 0.62), fill=(250, 250, 250))
        d.rectangle((x0 + w * 0.455, y0, x0 + w * 0.545, y1), fill=(200, 30, 40)); d.rectangle((x0, y0 + h * 0.43, x1, y0 + h * 0.57), fill=(200, 30, 40))
    elif kind == "ott":
        d.rectangle(box, fill=(200, 24, 36)); cx, cy, r = x0 + w * 0.42, y0 + h / 2, h * 0.28
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(250, 250, 250)); d.ellipse((cx - r * 0.55, cy - r * 0.82, cx + r * 1.05, cy + r * 0.82), fill=(200, 24, 36))
        sx = cx + r * 0.95; sr = r * 0.42
        d.polygon([(sx + sr * math.cos(math.radians(a)) * (1 if j % 2 == 0 else 0.42), cy + sr * math.sin(math.radians(a)) * (1 if j % 2 == 0 else 0.42)) for j, a in enumerate(range(0, 360, 36))], fill=(250, 250, 250))
    elif kind == "jp":
        d.rectangle(box, fill=(250, 250, 250)); r = h * 0.3; d.ellipse((x0 + w / 2 - r, y0 + h / 2 - r, x0 + w / 2 + r, y0 + h / 2 + r), fill=(200, 20, 40))
    elif kind == "jpnavy":
        d.rectangle(box, fill=(250, 250, 250)); cx, cy = x0 + w * 0.42, y0 + h / 2; r = h * 0.22
        for a in range(0, 360, 22): d.polygon([(cx, cy), (cx + w * math.cos(math.radians(a - 5)), cy + w * math.sin(math.radians(a - 5))), (cx + w * math.cos(math.radians(a + 5)), cy + w * math.sin(math.radians(a + 5)))], fill=(200, 20, 40))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(200, 20, 40))
    elif kind == "runavy":  # St Andrew: beyaz zemin mavi çapraz
        d.rectangle(box, fill=(250, 250, 250)); lw = max(3, int(h * 0.16))
        d.line([(x0, y0), (x1, y1)], fill=(30, 70, 170), width=lw); d.line([(x0, y1), (x1, y0)], fill=(30, 70, 170), width=lw)
    elif kind == "us":
        for i in range(7): d.rectangle((x0, y0 + h * i / 7, x1, y0 + h * (i + 1) / 7), fill=(196, 30, 44) if i % 2 == 0 else (248, 248, 248))
        d.rectangle((x0, y0, x0 + w * 0.44, y0 + h * 4 / 7), fill=(26, 48, 118))
        for ry in range(3):
            for rx in range(4):
                sx, sy = x0 + w * (0.08 + rx * 0.095), y0 + h * (0.12 + ry * 0.16)
                d.ellipse((sx - 2, sy - 2, sx + 2, sy + 2), fill=(250, 250, 250))
    elif kind == "su":
        d.rectangle(box, fill=(204, 24, 30)); sx, sy, sr = x0 + w * 0.24, y0 + h * 0.3, h * 0.13
        d.polygon([(sx + sr * math.cos(math.radians(a)) * (1 if j % 2 == 0 else 0.42), sy + sr * math.sin(math.radians(a)) * (1 if j % 2 == 0 else 0.42)) for j, a in enumerate(range(-90, 270, 36))], fill=(246, 206, 46))
    elif kind == "es":
        d.rectangle((x0, y0, x1, y0 + h * 0.25), fill=(198, 28, 36)); d.rectangle((x0, y0 + h * 0.25, x1, y0 + h * 0.75), fill=(242, 196, 34)); d.rectangle((x0, y0 + h * 0.75, x1, y1), fill=(198, 28, 36))
    elif kind == "pt":  # 1494 beyaz zemin mavi kalkanlar + altın çerçeve
        d.rectangle(box, fill=(246, 244, 236)); d.rectangle((x0, y0, x1, y1), outline=(180, 140, 50), width=max(2, int(h * 0.06)))
        cx, cy, r = x0 + w * 0.5, y0 + h * 0.5, h * 0.18
        for dx, dy in ((0, 0), (-r * 1.1, 0), (r * 1.1, 0), (0, -r * 1.1), (0, r * 1.1)):
            d.ellipse((cx + dx - r * 0.42, cy + dy - r * 0.42, cx + dx + r * 0.42, cy + dy + r * 0.42), fill=(30, 68, 160))
    elif kind == "nl":
        for i, c in enumerate(((186, 28, 42), (248, 248, 248), (32, 68, 154))): d.rectangle((x0, y0 + h * i / 3, x1, y0 + h * (i + 1) / 3), fill=c)
    elif kind == "fr":
        for i, c in enumerate(((30, 64, 160), (248, 248, 248), (206, 34, 44))): d.rectangle((x0 + w * i / 3, y0, x0 + w * (i + 1) / 3, y1), fill=c)
    elif kind == "se":
        d.rectangle(box, fill=(24, 98, 168))
        d.rectangle((x0 + w * 0.28, y0, x0 + w * 0.44, y1), fill=(246, 202, 26))
        d.rectangle((x0, y0 + h * 0.38, x1, y0 + h * 0.62), fill=(246, 202, 26))
    elif kind == "eg":
        for i, c in enumerate(((206, 24, 38), (248, 248, 248), (22, 22, 24))): d.rectangle((x0, y0 + h * i / 3, x1, y0 + h * (i + 1) / 3), fill=c)
        d.ellipse((x0 + w * 0.44, y0 + h * 0.4, x0 + w * 0.56, y0 + h * 0.6), fill=(210, 168, 52))
    elif kind == "cl":
        d.rectangle((x0, y0, x1, y0 + h / 2), fill=(248, 248, 248)); d.rectangle((x0, y0 + h / 2, x1, y1), fill=(208, 32, 42))
        d.rectangle((x0, y0, x0 + w * 0.38, y0 + h / 2), fill=(24, 54, 138))
        sx, sy, sr = x0 + w * 0.19, y0 + h * 0.25, h * 0.13
        d.polygon([(sx + sr * math.cos(math.radians(a)) * (1 if j % 2 == 0 else 0.42), sy + sr * math.sin(math.radians(a)) * (1 if j % 2 == 0 else 0.42)) for j, a in enumerate(range(-90, 270, 36))], fill=(250, 250, 250))
    elif kind == "et":
        for i, c in enumerate(((24, 138, 66), (246, 204, 34), (206, 30, 42))): d.rectangle((x0, y0 + h * i / 3, x1, y0 + h * (i + 1) / 3), fill=c)
        d.ellipse((x0 + w * 0.36, y0 + h * 0.3, x0 + w * 0.64, y0 + h * 0.7), fill=(26, 72, 168))
    elif kind == "cn":  # Ming: altın/kırmızı ejderha rengi
        d.rectangle(box, fill=(238, 186, 44)); d.ellipse((x0 + w * 0.32, y0 + h * 0.28, x0 + w * 0.68, y0 + h * 0.72), outline=(186, 28, 32), width=max(3, int(h * 0.1)))
    elif kind == "mx":
        for i, c in enumerate(((18, 118, 68), (248, 248, 248), (206, 28, 42))): d.rectangle((x0 + w * i / 3, y0, x0 + w * (i + 1) / 3, y1), fill=c)
        d.ellipse((x0 + w * 0.44, y0 + h * 0.4, x0 + w * 0.56, y0 + h * 0.6), fill=(134, 90, 46))
    elif kind == "tz":  # Zanzibar kırmızı bayrak
        d.rectangle(box, fill=(196, 24, 36))
    elif kind == "at":
        for i, c in enumerate(((206, 28, 42), (248, 248, 248), (206, 28, 42))): d.rectangle((x0, y0 + h * i / 3, x1, y0 + h * (i + 1) / 3), fill=c)
    elif kind == "ch":
        d.rectangle(box, fill=(210, 26, 36))
        d.rectangle((x0 + w * 0.42, y0 + h * 0.22, x0 + w * 0.58, y0 + h * 0.78), fill=(250, 250, 250))
        d.rectangle((x0 + w * 0.26, y0 + h * 0.4, x0 + w * 0.74, y0 + h * 0.6), fill=(250, 250, 250))
    elif kind == "pl":
        d.rectangle((x0, y0, x1, y0 + h / 2), fill=(248, 248, 248))
        d.rectangle((x0, y0 + h / 2, x1, y1), fill=(210, 26, 46))
    elif kind == "de_w":  # Weimar Cumhuriyeti: siyah-kırmızı-altın
        for i, c in enumerate(((20, 20, 20), (210, 26, 36), (244, 198, 34))):
            d.rectangle((x0, y0 + h * i / 3, x1, y0 + h * (i + 1) / 3), fill=c)
    else:
        d.rectangle(box, fill=kind if isinstance(kind, tuple) else (180, 180, 180))

def flag(im, x, y, kind, s=1.0, t=0.0, a=1.0):
    """Direkli dalgalanan bayrak (x,y direk tepesi)."""
    w, h = int(90 * s), int(60 * s)
    f = Image.new("RGBA", (w, h)); draw_flag(ImageDraw.Draw(f), (0, 0, w - 1, h - 1), kind)
    arr = np.array(f); out = np.zeros_like(arr)
    for xx in range(w):
        dy = int(math.sin(t * 6 + xx * 0.12) * 4 * s * xx / w); out[:, xx] = np.roll(arr[:, xx], dy, axis=0)
    f = Image.fromarray(out)
    if a < 1: f.putalpha(f.getchannel("A").point(lambda v: int(v * a)))
    d = ImageDraw.Draw(im); d.line([(x, y - 4), (x, y + h * 2.2)], fill=(70, 60, 50, int(255 * a)), width=max(2, int(4 * s)))
    im.paste(f, (int(x), int(y)), f)

# ---------------- countryball ----------------
def cball(im, x, y, r, kind, look=0.0, angry=False, scared=False, hat=None, a=1.0, t=0.0, bob=True):
    """Bayraklı top karakter. look: -1 sola, 1 sağa bakış. hat: 'fez' | 'cap' | None."""
    if a <= 0: return
    y = y + (math.sin(t * 3 + x * 0.01) * r * 0.04 if bob else 0)
    R = int(r); S = 2 * R + 8; b = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(b)
    draw_flag(d, (4, 4, S - 4, S - 4), kind)
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse((4, 4, S - 4, S - 4), fill=255)
    b.putalpha(m); d = ImageDraw.Draw(b)
    sh = Image.new("RGBA", (S, S)); ImageDraw.Draw(sh).ellipse((4 + R * 0.25, 4 + R * 0.9, S - 4, S - 4), fill=(0, 0, 0, 60))
    sh.putalpha(Image.fromarray(np.minimum(np.array(sh.getchannel("A")), np.array(m)))); b.alpha_composite(sh)
    d.ellipse((4, 4, S - 4, S - 4), outline=(20, 18, 16, 255), width=max(3, R // 18))
    ex = R + look * R * 0.28; ey = R * 0.9
    for sx in (-1, 1):
        cx = ex + sx * R * 0.3; rw, rh = R * 0.17, R * (0.12 if angry else 0.21)
        if scared: rw, rh = R * 0.2, R * 0.26
        d.ellipse((cx - rw, ey - rh, cx + rw, ey + rh), fill=(255, 255, 255), outline=(20, 18, 16), width=max(2, R // 30))
    if angry:  # kaşlar içe eğik
        for sx in (-1, 1):
            cx = ex + sx * R * 0.3; d.line([(cx - sx * R * 0.22, ey - R * 0.3), (cx + sx * R * 0.18, ey - R * 0.2)], fill=(20, 18, 16), width=max(4, R // 12))
    if a < 1: b.putalpha(b.getchannel("A").point(lambda v: int(v * a)))
    im.paste(b, (int(x - R - 4), int(y - R - 4)), b)
    if hat == "fez":
        d2 = ImageDraw.Draw(im); A = int(255 * a); hx = x + look * r * 0.1; ty = y - r * 0.82
        d2.polygon([(hx - r * 0.36, ty), (hx - r * 0.28, ty - r * 0.55), (hx + r * 0.28, ty - r * 0.55), (hx + r * 0.36, ty)], fill=(190, 20, 30, A), outline=(20, 18, 16, A))
        d2.line([(hx, ty - r * 0.55), (hx + r * 0.32, ty - r * 0.2)], fill=(20, 18, 16, A), width=max(3, int(r * 0.05)))
        d2.ellipse((hx + r * 0.27, ty - r * 0.25, hx + r * 0.39, ty - r * 0.1), fill=(20, 18, 16, A))
    elif hat == "cap":
        d2 = ImageDraw.Draw(im); A = int(255 * a); ty = y - r * 0.85
        d2.ellipse((x - r * 0.5, ty - r * 0.2, x + r * 0.5, ty + r * 0.12), fill=(250, 250, 250, A), outline=(20, 18, 16, A), width=3)
        d2.rectangle((x - r * 0.42, ty - r * 0.02, x + r * 0.42, ty + r * 0.12), fill=(20, 24, 40, A))

def sweat(im, x, y, s=1.0, a=1.0):
    d = ImageDraw.Draw(im); d.polygon([(x, y - 22 * s), (x - 12 * s, y), (x + 12 * s, y)], fill=(130, 200, 250, int(255 * a))); d.ellipse((x - 12 * s, y - 8 * s, x + 12 * s, y + 14 * s), fill=(130, 200, 250, int(255 * a)))

# ---------------- buharlı zırhlı (1904-1914) ----------------
def warship(im, x, y, L, col=(96, 100, 108), flag_kind=None, t=0.0, kind="battle", flip=False, smoke=True, tilt=0.0, a=1.0, fire=0.0, wake=True):
    """Yandan büyük zırhlı/kruvazör. L = boy px. kind: battle | cruiser | torpedo | fishing."""
    s = L / 700.0; f = -1 if flip else 1
    if kind == "battle":
        hull = [(-350, 0), (360, -6), (330, 58), (-320, 58), (-350, 22)]; sup = [(-110, -60), (100, -60), (120, 0), (-130, 0)]
        tops = [(-30, -130), (30, -130), (36, -60), (-36, -60)]; funnels = [(-20, -60, 30, 110), (50, -60, 30, 100)]
        turrets = [(-240, -28, 95, 30), (210, -28, 95, 30)]; guns = [((-250, -16), (-345, -22)), ((240, -16), (340, -22))]
        masts = [(-70, -60, -70, -240), (140, -60, 140, -210)]
    elif kind == "cruiser":
        hull = [(-350, 0), (360, -4), (330, 48), (-320, 48), (-350, 18)]; sup = [(-80, -48), (80, -48), (95, 0), (-100, 0)]
        tops = [(170, -100), (220, -100), (226, -48), (164, -48)]; funnels = [(-60, -48, 26, 100), (-10, -48, 26, 100), (40, -48, 26, 96), (90, -48, 26, 92)]
        turrets = [(-260, -22, 70, 24), (240, -22, 70, 24)]; guns = [((-270, -12), (-340, -16)), ((250, -12), (330, -16))]
        masts = [(-150, -48, -150, -220), (200, -100, 200, -230)]
    elif kind == "torpedo":
        hull = [(-330, 0), (360, -2), (320, 34), (-310, 34), (-330, 12)]; sup = [(100, -40), (180, -40), (190, 0), (90, 0)]
        tops = []; funnels = [(-40, -10, 24, 80), (20, -10, 24, 80)]; turrets = []; guns = []; masts = [(140, -40, 140, -150)]
    else:  # balıkçı teknesi
        hull = [(-300, -20), (300, -40), (260, 50), (-260, 50), (-310, 0)]; sup = [(60, -100), (170, -100), (175, -30), (55, -30)]
        tops = []; funnels = [(110, -100, 22, 50)]; turrets = []; guns = []; masts = [(-120, -20, -120, -260), (0, -30, 0, -200)]
    lay = layer(); d = ImageDraw.Draw(lay); ca, sa = math.cos(tilt), math.sin(tilt)
    bob = math.sin(t * 1.8 + x * 0.01) * 5 * s
    def tr(p): px, py = p[0] * s * f, p[1] * s; return (x + px * ca - py * sa, y + bob + px * sa + py * ca)
    A = int(255 * a); dark = tuple(int(c * 0.66) for c in col); light = tuple(min(255, c + 30) for c in col)
    if wake:
        d.polygon([tr((360, 30)), tr((420, 70)), tr((300, 64))], fill=(240, 248, 250, int(170 * a)))
        d.line([tr((-330, 62)), tr((340, 62))], fill=(240, 248, 250, int(150 * a)), width=max(2, int(8 * s)))
    for (x0, y0, x1, y1) in masts: d.line([tr((x0, y0)), tr((x1, y1))], fill=dark + (A,), width=max(2, int(6 * s)))
    if kind == "fishing":
        d.polygon([tr((-120, -250)), tr((-20, -60)), tr((-120, -40))], fill=(200, 120, 70, A)); d.polygon([tr((0, -190)), tr((80, -70)), tr((0, -50))], fill=(220, 200, 160, A))
    for (cx, cy, w, h) in funnels:
        d.polygon([tr((cx - w / 2, cy)), tr((cx + w / 2, cy)), tr((cx + w / 2, cy - h)), tr((cx - w / 2, cy - h))], fill=(64, 60, 58, A))
        d.polygon([tr((cx - w / 2, cy - h)), tr((cx + w / 2, cy - h)), tr((cx + w / 2, cy - h + 16)), tr((cx - w / 2, cy - h + 16))], fill=(30, 28, 28, A))
    if sup: d.polygon([tr(p) for p in sup], fill=light + (A,))
    if tops: d.polygon([tr(p) for p in tops], fill=tuple(min(255, c + 50) for c in col) + (A,))
    for (cx, cy, w, h) in turrets: d.polygon([tr((cx - w / 2, cy)), tr((cx + w / 2, cy)), tr((cx + w / 2 - 8, cy + h)), tr((cx - w / 2 + 8, cy + h))], fill=dark + (A,))
    for (p, q) in guns: d.line([tr(p), tr(q)], fill=dark + (A,), width=max(3, int(10 * s)))
    hc = col if kind != "fishing" else (140, 70, 40)
    d.polygon([tr(p) for p in hull], fill=hc + (A,))
    if kind != "fishing":
        d.line([tr((-345, 40)), tr((340, 40))], fill=(150, 50, 44, A), width=max(2, int(12 * s)))
        for i in range(14):
            cx_, cy_ = tr((-290 + i * 44, 15)); rr_ = max(2.0, 5.0 * s)
            d.ellipse((cx_ - rr_, cy_ - rr_, cx_ + rr_, cy_ + rr_), fill=(30, 30, 34, A))
    else:
        d.line([tr((-300, 10)), tr((290, -8))], fill=(240, 220, 170, A), width=max(2, int(8 * s)))
    im.alpha_composite(lay)
    if flag_kind:
        px, py = tr((-330 if kind != "fishing" else -290, -60)); flag(im, px - (0 if not flip else 60 * s * 1.6), py - 70 * s * 1.6, flag_kind, s=max(0.4, s * 1.5), t=t, a=a)
    if smoke:
        sm = layer(); ds = ImageDraw.Draw(sm)
        for (cx, cy, w, h) in funnels:
            for j in range(7):
                ph = (t * 0.5 + j / 7) % 1; px, py = tr((cx + 240 * ph, cy - h - 30 - ph * 150))
                rr = (16 + 60 * ph) * s * 1.5; ds.ellipse((px - rr, py - rr, px + rr, py + rr), fill=(80, 78, 76, int(130 * (1 - ph) * a)))
        im.alpha_composite(sm.filter(ImageFilter.GaussianBlur(4)))
    if fire > 0:
        fl = layer(); df = ImageDraw.Draw(fl)
        for j, px in enumerate((-150, 60, 220)):
            fx, fy = tr((px, -20)); hh = (60 + 30 * math.sin(t * 9 + j)) * s * 1.4 * fire
            df.polygon([(fx - 30 * s, fy), (fx, fy - hh), (fx + 30 * s, fy)], fill=(250, 150, 40, int(230 * a)))
        im.alpha_composite(fl)

def gunflash(im, x, y, t, t0, size=70):
    u = (t - t0) / 0.3
    if 0 <= u < 1:
        lay = layer(); d = ImageDraw.Draw(lay); s = size * (0.6 + 0.8 * u)
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 220, 120, int(255 * (1 - u)))); d.ellipse((x - s * 0.5, y - s * 0.5, x + s * 0.5, y + s * 0.5), fill=(255, 255, 230, int(255 * (1 - u))))
        im.alpha_composite(lay)

def splash(im, x, y, t, t0, R=120):
    u = (t - t0) / 0.9
    if 0 <= u < 1:
        lay = layer(); d = ImageDraw.Draw(lay); h = R * 2.2 * math.sin(u * math.pi)
        d.polygon([(x - R * 0.45, y), (x - R * 0.15, y - h), (x, y - h * 1.1), (x + R * 0.15, y - h), (x + R * 0.45, y)], fill=(236, 246, 250, int(220 * (1 - u))))
        im.alpha_composite(lay)

def searchlight(im, x, y, ang, L=1400, a=0.5):
    lay = layer(); d = ImageDraw.Draw(lay); w = 0.09
    d.polygon([(x, y), (x + L * math.cos(ang - w), y + L * math.sin(ang - w)), (x + L * math.cos(ang + w), y + L * math.sin(ang + w))], fill=(255, 250, 210, int(90 * a)))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))

# ---------------- karakter ----------------
SKIN = (236, 196, 160)
def person(im, x, y, s, robe, head=None, skin=SKIN, beard=None, look=0, arm=0.0, a=1.0, mouth=0.0, belt=(200, 160, 70), robe2=None):
    """Detaylı büyük kafalı karakter (y = ayak). head: fez|cap|crown|turban|greek|gat|mali|kefiye|navy|hood."""
    lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a); dk = tuple(int(c * 0.72) for c in robe)
    d.ellipse((x - 70 * s, y - 14 * s, x + 70 * s, y + 10 * s), fill=(0, 0, 0, int(60 * a)))
    d.polygon([(x - 62 * s, y), (x - 44 * s, y - 210 * s), (x + 44 * s, y - 210 * s), (x + 62 * s, y)], fill=robe + (A,))
    d.polygon([(x - 6 * s, y - 210 * s), (x + 6 * s, y - 210 * s), (x + 14 * s, y), (x - 14 * s, y)], fill=(robe2 or dk) + (A,))
    d.rectangle((x - 48 * s, y - 120 * s, x + 48 * s, y - 104 * s), fill=belt + (A,))
    for sx in (-1, 1):  # kollar
        ang = math.radians(100 - (arm * 70 if sx == 1 else 0)); ax, ay = x + sx * 44 * s, y - 196 * s
        hx, hy = ax + sx * math.cos(ang) * 0 + (sx * 20 * s if sx == -1 else math.cos(math.radians(80 - arm * 120)) * 110 * s), ay + (110 * s if sx == -1 else math.sin(math.radians(80 - arm * 120)) * 110 * s)
        d.line([(ax, ay), (hx, hy)], fill=dk + (A,), width=int(30 * s)); d.ellipse((hx - 14 * s, hy - 14 * s, hx + 14 * s, hy + 14 * s), fill=skin + (A,))
    hy = y - 210 * s; cx = x + look * 6 * s
    d.ellipse((cx - 62 * s, hy - 128 * s, cx + 62 * s, hy + 4 * s), fill=skin + (A,), outline=tuple(int(c * 0.75) for c in skin) + (A,), width=max(1, int(3 * s)))
    if beard: d.chord((cx - 58 * s, hy - 70 * s, cx + 58 * s, hy + 30 * s), 0, 180, fill=beard + (A,))
    ex = cx + look * 14 * s
    for sx in (-1, 1):
        d.ellipse((ex + sx * 22 * s - 9 * s, hy - 74 * s, ex + sx * 22 * s + 9 * s, hy - 54 * s), fill=(30, 26, 24, A))
        d.ellipse((ex + sx * 22 * s - 3 * s, hy - 71 * s, ex + sx * 22 * s + 2 * s, hy - 66 * s), fill=(255, 255, 255, A))
        d.line([(ex + sx * 22 * s - 12 * s, hy - 86 * s), (ex + sx * 22 * s + 12 * s, hy - 84 * s)], fill=(60, 44, 34, A), width=max(2, int(5 * s)))
    my = hy - 30 * s if not beard else hy - 34 * s
    if mouth > 0: d.ellipse((ex - 12 * s, my - 8 * s * mouth, ex + 12 * s, my + 10 * s * mouth), fill=(110, 40, 40, A))
    else: d.arc((ex - 14 * s, my - 10 * s, ex + 14 * s, my + 6 * s), 20, 160, fill=(110, 50, 44, A), width=max(2, int(4 * s)))
    top = hy - 128 * s
    if head == "fez":
        d.polygon([(cx - 40 * s, top + 26 * s), (cx - 32 * s, top - 40 * s), (cx + 32 * s, top - 40 * s), (cx + 40 * s, top + 26 * s)], fill=(190, 20, 30, A)); d.line([(cx, top - 40 * s), (cx + 34 * s, top)], fill=(20, 18, 16, A), width=max(2, int(4 * s)))
    elif head == "cap":
        d.ellipse((cx - 66 * s, top - 14 * s, cx + 66 * s, top + 30 * s), fill=(250, 250, 250, A)); d.rectangle((cx - 58 * s, top + 14 * s, cx + 58 * s, top + 30 * s), fill=(20, 24, 40, A))
    elif head == "navy":
        d.rectangle((cx - 60 * s, top - 6 * s, cx + 60 * s, top + 30 * s), fill=(24, 30, 50, A)); d.polygon([(cx - 70 * s, top + 30 * s), (cx + 70 * s, top + 30 * s), (cx + 40 * s, top + 44 * s), (cx - 40 * s, top + 44 * s)], fill=(14, 16, 24, A)); d.ellipse((cx - 10 * s, top + 4 * s, cx + 10 * s, top + 22 * s), fill=(230, 190, 80, A))
    elif head == "crown":
        d.polygon([(cx - 50 * s, top + 26 * s), (cx - 50 * s, top - 26 * s), (cx - 25 * s, top), (cx, top - 36 * s), (cx + 25 * s, top), (cx + 50 * s, top - 26 * s), (cx + 50 * s, top + 26 * s)], fill=(230, 180, 60, A))
    elif head == "turban":
        d.ellipse((cx - 72 * s, top - 40 * s, cx + 72 * s, top + 40 * s), fill=(246, 242, 232, A)); d.line([(cx - 60 * s, top + 10 * s), (cx + 60 * s, top - 20 * s)], fill=(210, 200, 186, A), width=max(2, int(6 * s)))
    elif head == "greek":  # Korint miğferi + sorguç
        d.chord((cx - 66 * s, top - 30 * s, cx + 66 * s, top + 100 * s), 180, 360, fill=(200, 150, 60, A)); d.ellipse((cx - 70 * s, top - 70 * s, cx + 70 * s, top - 10 * s), fill=(190, 30, 30, A))
    elif head == "gat":  # Kore şapkası
        d.ellipse((cx - 110 * s, top + 10 * s, cx + 110 * s, top + 34 * s), fill=(20, 20, 22, A)); d.rectangle((cx - 40 * s, top - 50 * s, cx + 40 * s, top + 22 * s), fill=(20, 20, 22, A))
    elif head == "kabuto":
        d.chord((cx - 70 * s, top - 40 * s, cx + 70 * s, top + 70 * s), 180, 360, fill=(40, 36, 40, A)); d.polygon([(cx - 40 * s, top - 30 * s), (cx - 70 * s, top - 90 * s), (cx - 20 * s, top - 36 * s)], fill=(220, 180, 60, A)); d.polygon([(cx + 40 * s, top - 30 * s), (cx + 70 * s, top - 90 * s), (cx + 20 * s, top - 36 * s)], fill=(220, 180, 60, A))
    elif head == "mali":  # altın taç + beyaz sarık
        d.ellipse((cx - 70 * s, top - 30 * s, cx + 70 * s, top + 40 * s), fill=(246, 242, 232, A)); d.polygon([(cx - 46 * s, top - 10 * s), (cx - 40 * s, top - 56 * s), (cx - 14 * s, top - 30 * s), (cx, top - 66 * s), (cx + 14 * s, top - 30 * s), (cx + 40 * s, top - 56 * s), (cx + 46 * s, top - 10 * s)], fill=(236, 186, 50, A))
    elif head == "kefiye":
        d.chord((cx - 72 * s, top - 30 * s, cx + 72 * s, top + 120 * s), 180, 360, fill=(240, 236, 226, A)); d.rectangle((cx - 72 * s, top + 44 * s, cx - 52 * s, top + 160 * s), fill=(240, 236, 226, A)); d.rectangle((cx + 52 * s, top + 44 * s, cx + 72 * s, top + 160 * s), fill=(240, 236, 226, A))
    elif head == "hood":  # kapalı başörtü (kadın)
        d.chord((cx - 74 * s, top - 30 * s, cx + 74 * s, top + 150 * s), 180, 360, fill=robe + (A,)); d.rectangle((cx - 74 * s, top + 60 * s, cx - 58 * s, top + 140 * s), fill=robe + (A,)); d.rectangle((cx + 58 * s, top + 60 * s, cx + 74 * s, top + 140 * s), fill=robe + (A,))
    im.alpha_composite(lay)

def bubble(im, xy, s, a, w=820, size=50):
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); x, y = xy
    d.rounded_rectangle((x - w / 2, y - 70, x + w / 2, y + 70), 30, fill=(255, 252, 240, int(245 * a)), outline=(40, 30, 20, int(255 * a)), width=4)
    d.polygon([(x - 40, y + 68), (x, y + 130), (x + 20, y + 68)], fill=(255, 252, 240, int(245 * a)))
    d.text((x, y), s, font=T.font("serif_b", size), fill=(30, 24, 20, int(255 * a)), anchor="mm"); im.alpha_composite(lay)

def room(wall=(222, 196, 160), floor=(150, 104, 70), y=1420):
    im = Image.fromarray(np.clip(T.vgrad(tuple(min(255, c + 16) for c in wall), wall), 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    d.rectangle((0, y, W, H), fill=floor); d.rectangle((0, y - 12, W, y), fill=tuple(int(c * 0.8) for c in floor))
    return im, d

# ---------------- eski gemiler ----------------
def panokseon(im, x, y, L, t=0.0, flip=False, a=1.0, tilt=0.0, hit=0.0):
    """Kore savaş gemisi: geniş düz gövde, iki kat, kırmızı-mavi sancaklar, kürekler."""
    s = L / 600.0; f = -1 if flip else 1; lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a); ca, sa = math.cos(tilt), math.sin(tilt)
    bob = math.sin(t * 2 + x * 0.01) * 6 * s
    def P(px, py): px *= f; return (x + (px * ca - py * sa) * s, y + bob + (px * sa + py * ca) * s)
    for i in range(16):
        ox = -240 + i * 32; ph = math.sin(t * 4 + i * 0.4) * 16; d.line([P(ox, 20), P(ox - 26 + ph, 100)], fill=(90, 60, 40, A), width=max(2, int(5 * s)))
    def box(x0, y0, x1, y1): return [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]
    d.polygon([P(-300, -20), P(300, -20), P(280, 50), P(-280, 50)], fill=(120, 80, 48, A))
    d.polygon(box(-240, -110, 240, -20), fill=(150, 104, 64, A))
    for k in range(9): d.polygon(box(-220 + k * 52, -80, -200 + k * 52, -50), fill=(40, 30, 24, A))
    d.polygon([P(-250, -110), P(250, -110), P(220, -130), P(-220, -130)], fill=(100, 66, 40, A))
    d.polygon(box(-60, -200, 60, -130), fill=(170, 60, 50, A)); d.polygon([P(-80, -200), P(80, -200), P(0, -240)], fill=(60, 40, 30, A))
    for mx in (-120, 120):
        d.line([P(mx, -130), P(mx, -380)], fill=(80, 56, 36, A), width=max(3, int(8 * s)))
        d.polygon([P(mx - 70, -370), P(mx + 70, -370), P(mx + 80, -170), P(mx - 80, -170)], fill=(232, 214, 170, A), outline=(150, 120, 90, A))
        for j in range(5): d.line([P(mx - 75, -330 + j * 36), P(mx + 75, -330 + j * 36)], fill=(150, 120, 90, A), width=max(1, int(3 * s)))
    for j, c in enumerate(((200, 40, 40), (40, 70, 170), (230, 190, 60))):
        fx = -260 + j * 20; d.line([P(fx, -110), P(fx, -260)], fill=(70, 50, 30, A), width=max(2, int(4 * s))); d.polygon([P(fx, -260), P(fx - 50, -240), P(fx, -220)], fill=c + (A,))
    d.line([P(-290, 54), P(290, 54)], fill=(230, 240, 240, int(150 * a)), width=max(2, int(6 * s)))
    im.alpha_composite(lay)

def atakebune(im, x, y, L, t=0.0, flip=False, a=1.0, tilt=0.0, broken=0.0):
    """Japon savaş gemisi: kutu gövde, siyah-beyaz kale, kare yelken, mon sancak."""
    s = L / 600.0; f = -1 if flip else 1; lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a); ca, sa = math.cos(tilt), math.sin(tilt)
    bob = math.sin(t * 2.3 + x * 0.013) * 6 * s
    def P(px, py): px *= f; return (x + (px * ca - py * sa) * s, y + bob + (px * sa + py * ca) * s)
    def box(x0, y0, x1, y1): return [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]
    d.polygon([P(-280, -10), P(300, -30), P(270, 50), P(-260, 50)], fill=(80, 56, 40, A))
    d.polygon([P(-220, -10), P(220, -10), P(220, -120), P(-220, -120)], fill=(40, 34, 32, A))
    for k in range(8): d.polygon(box(-200 + k * 52, -90, -176 + k * 52, -60), fill=(236, 230, 214, A))
    d.polygon([P(-120, -120), P(120, -120), P(100, -200), P(-100, -200)], fill=(236, 230, 214, A)); d.polygon([P(-140, -200), P(140, -200), P(0, -250)], fill=(40, 34, 32, A))
    if broken < 0.5:
        d.line([P(0, -250), P(0, -420)], fill=(70, 50, 34, A), width=max(3, int(8 * s)))
        d.polygon([P(-90, -410), P(90, -410), P(90, -260), P(-90, -260)], fill=(238, 228, 200, A), outline=(140, 120, 90, A))
        mc = P(0, -335); mr = 30 * s; d.ellipse((mc[0] - mr, mc[1] - mr, mc[0] + mr, mc[1] + mr), outline=(30, 30, 30, A), width=max(2, int(6 * s)))
    for j in range(3):
        fx = 180 + j * 30; d.line([P(fx, -120), P(fx, -280)], fill=(70, 50, 30, A), width=max(2, int(4 * s))); d.polygon(box(fx, -280, fx + 26, -200), fill=((250, 250, 250) if j % 2 else (30, 30, 30)) + (A,))
    d.line([P(-260, 54), P(280, 54)], fill=(230, 240, 240, int(150 * a)), width=max(2, int(6 * s)))
    im.alpha_composite(lay)

def trireme(im, x, y, L, t=0.0, flip=False, a=1.0, col=(150, 60, 40), sail=(236, 220, 180), fire=0.0):
    """Antik kürekli savaş gemisi (Fenike/Kıbrıs)."""
    s = L / 600.0; f = -1 if flip else 1; lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a); bob = math.sin(t * 2 + x * 0.01) * 6 * s
    def P(px, py): return (x + px * f * s, y + bob + py * s)
    for r_ in range(2):
        for i in range(14):
            ox = -230 + i * 34; ph = math.sin(t * 4 + i * 0.3 + r_) * 16; d.line([P(ox, 10 + r_ * 14), P(ox - 30 + ph, 96 + r_ * 10)], fill=(90, 60, 40, A), width=max(2, int(4 * s)))
    d.polygon([P(-300, -40), P(-250, -10), P(260, -10), P(340, 20), P(280, 40), P(-260, 40)], fill=col + (A,))
    ey = P(235, 5); d.polygon([P(-300, -40), P(-330, -110), P(-280, -30)], fill=col + (A,))
    d.ellipse((ey[0] - 15 * s, ey[1] - 11 * s, ey[0] + 15 * s, ey[1] + 11 * s), fill=(250, 250, 250, A)); d.ellipse((ey[0] - 7 * s, ey[1] - 6 * s, ey[0] + 7 * s, ey[1] + 6 * s), fill=(20, 20, 20, A))
    d.line([P(-260, 0), P(260, 0)], fill=(230, 190, 90, A), width=max(2, int(5 * s)))
    d.line([P(0, -10), P(0, -330)], fill=(80, 56, 36, A), width=max(3, int(8 * s))); d.polygon([P(-130, -320), P(130, -320), P(120, -100), P(-120, -100)], fill=sail + (A,), outline=(150, 120, 90, A))
    for j in range(4): d.line([P(-120 + j * 80, -320), P(-110 + j * 75, -100)], fill=(200, 80, 60, A), width=max(2, int(5 * s)))
    im.alpha_composite(lay)
    if fire > 0:
        fl = layer(); df = ImageDraw.Draw(fl)
        for j, px in enumerate((-160, -40, 80, 200)):
            fx, fy = P(px, -10); hh = (120 + 60 * math.sin(t * 9 + j)) * s * fire
            for kk, c in enumerate(((250, 200, 80), (246, 130, 40), (220, 60, 30))): w = (40 - kk * 10) * s; df.polygon([(fx - w, fy), (fx + math.sin(t * 7 + kk) * 8 * s, fy - hh + kk * 20 * s), (fx + w, fy)], fill=c + (int(230 * a),))
        im.alpha_composite(fl)

# ---------------- kara / kervan ----------------
def camel(d, x, y, s, t=0.0, load=(220, 176, 60), a=255, flip=False):
    f = -1 if flip else 1; g = math.sin(t * 6 + x * 0.02); col = (196, 150, 96)
    for k, (lx, ph) in enumerate(((-34, 0), (-24, 1.6), (26, 0.8), (36, 2.4))):
        sw = math.sin(t * 6 + ph + x * 0.02) * 10; d.line([(x + lx * s * f, y), (x + (lx + sw) * s * f, y + 60 * s)], fill=(160, 120, 76, a), width=max(2, int(7 * s)))
    d.ellipse((x - 50 * s, y - 40 * s, x + 50 * s, y + 12 * s), fill=col + (a,))
    d.ellipse((x - 26 * s, y - 70 * s + g, x + 22 * s, y - 20 * s + g), fill=col + (a,))
    d.line([(x + 44 * s * f, y - 20 * s), (x + 70 * s * f, y - 66 * s)], fill=col + (a,), width=max(3, int(16 * s)))
    d.ellipse((x + (60 * f - 16) * s, y - 82 * s, x + (60 * f + 22) * s, y - 60 * s), fill=col + (a,))
    if load:
        d.rectangle((x - 46 * s, y - 52 * s, x - 22 * s, y - 14 * s), fill=load + (a,)); d.rectangle((x + 18 * s, y - 52 * s, x + 42 * s, y - 14 * s), fill=load + (a,))
        d.rectangle((x - 40 * s, y - 90 * s, x + 30 * s, y - 64 * s), fill=(160, 40, 40, a))

def coin(d, x, y, r, a=255, spin=0.0):
    w = r * max(0.15, abs(math.cos(spin)))
    d.ellipse((x - w, y - r, x + w, y + r), fill=(236, 190, 60, a), outline=(160, 110, 30, a), width=max(1, int(r * 0.15)))
    if w > r * 0.5: d.ellipse((x - w * 0.55, y - r * 0.55, x + w * 0.55, y + r * 0.55), outline=(250, 224, 120, a), width=max(1, int(r * 0.1)))

def coin_rain(im, t, t0, n=60, a=1.0, seed=3, x0=0, x1=W, y_end=H):
    if t < t0 or a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for i in range(n):
        x = x0 + r.random() * (x1 - x0); v = 500 + r.random() * 500; st = r.random() * 1.5; y = -60 + (t - t0 - st) * v
        if y < -60: continue
        y = min(y, y_end - 20 - (i % 5) * 18); coin(d, x, y, 18 + r.random() * 12, int(255 * a), spin=t * 6 + i)
    im.alpha_composite(lay)

def siege_tower(d, x, y, s, a=255, burn=0.0):
    d.polygon([(x - 70 * s, y), (x - 50 * s, y - 380 * s), (x + 50 * s, y - 380 * s), (x + 70 * s, y)], fill=(130, 90, 56, a))
    for j in range(6): d.line([(x - 66 * s + j * 2 * s, y - j * 64 * s), (x + 66 * s - j * 2 * s, y - j * 64 * s)], fill=(90, 60, 36, a), width=max(2, int(6 * s)))
    d.rectangle((x - 60 * s, y - 400 * s, x + 60 * s, y - 380 * s), fill=(100, 70, 44, a))
    for w in (-30, 30): d.ellipse((x + w * s - 26 * s, y - 26 * s, x + w * s + 26 * s, y + 26 * s), fill=(70, 50, 30, a))

def wall_seg(d, x0, x1, y, h, col=(206, 186, 150), a=255, crenel=True):
    d.rectangle((x0, y - h, x1, y), fill=col + (a,))
    if crenel:
        n = int((x1 - x0) / 40)
        for j in range(n): d.rectangle((x0 + j * 40, y - h - 22, x0 + j * 40 + 24, y - h), fill=col + (a,))
    for j in range(int((x1 - x0) / 60)):
        for r_ in range(int(h / 40)): d.line([(x0 + j * 60 + (r_ % 2) * 30, y - r_ * 40), (x0 + j * 60 + (r_ % 2) * 30, y - r_ * 40 - 40)], fill=tuple(int(c * 0.85) for c in col) + (a,), width=2)

# ---------------- grafik ----------------
def chart(im, box, vals, u, col=(236, 190, 60), label=None, a=1.0, ylab=("", "")):
    if a <= 0: return
    x0, y0, x1, y1 = box; T.card(im, (x0 - 40, y0 - 90, x1 + 40, y1 + 70), a)
    lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a)
    d.line([(x0, y1), (x1, y1)], fill=(200, 190, 170, A), width=3); d.line([(x0, y0), (x0, y1)], fill=(200, 190, 170, A), width=3)
    n = len(vals); pts = [(x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * v) for i, v in enumerate(vals)]
    m = u * (n - 1); i = int(min(n - 2, m)); fr = m - i
    sh = pts[:i + 1] + [(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * fr, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * fr)]
    if len(sh) >= 2: d.line(sh, fill=col + (A,), width=10, joint="curve"); d.ellipse((sh[-1][0] - 14, sh[-1][1] - 14, sh[-1][0] + 14, sh[-1][1] + 14), fill=col + (A,))
    if label: d.text(((x0 + x1) / 2, y0 - 50), label, font=T.font("sans_b", 34), fill=(240, 226, 190, A), anchor="mm")
    d.text((x0, y1 + 36), ylab[0], font=T.font("sans_b", 28), fill=(200, 190, 170, A), anchor="lm"); d.text((x1, y1 + 36), ylab[1], font=T.font("sans_b", 28), fill=(200, 190, 170, A), anchor="rm")
    im.alpha_composite(lay)

def vs_card(im, l, r, lc, rc, a=1.0, y=760, lsub="", rsub="", size=190):
    if a <= 0: return
    T.card(im, (90, y - 170, W - 90, y + 170), a)
    lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a)
    sz = size
    while sz > 36 and (d.textlength(l, font=T.font("num", sz)) > 350 or d.textlength(r, font=T.font("num", sz)) > 350):
        sz -= 4
    d.text((300, y - 10), l, font=T.font("num", sz), fill=lc + (A,), anchor="mm"); d.text((W - 300, y - 10), r, font=T.font("num", sz), fill=rc + (A,), anchor="mm")
    d.text((W / 2, y - 10), "vs", font=T.font("serif_i", 80), fill=(240, 226, 190, A), anchor="mm")
    d.text((300, y + 120), lsub, font=T.font("sans_b", 30), fill=(240, 226, 190, A), anchor="mm"); d.text((W - 300, y + 120), rsub, font=T.font("sans_b", 30), fill=(240, 226, 190, A), anchor="mm")
    im.alpha_composite(lay)

def counter(im, xy, val, unit, a=1.0, size=150):
    if a <= 0: return
    x, y = xy; T.card(im, (x - 330, y - 130, x + 330, y + 130), a)
    lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a)
    d.text((x, y - 10), val, font=T.font("num", size), fill=(246, 236, 210, A), anchor="mm"); d.text((x, y + 92), unit, font=T.font("sans_b", 32), fill=T.GOLD + (A,), anchor="mm")
    im.alpha_composite(lay)

# ---------------- globe izdüşümü ----------------
def gproj(lon, lat, lon0, lat0, R, cx, cy):
    la, lo, la0, lo0 = map(math.radians, (lat, lon, lat0, lon0))
    cosc = math.sin(la0) * math.sin(la) + math.cos(la0) * math.cos(la) * math.cos(lo - lo0)
    x = R * math.cos(la) * math.sin(lo - lo0); y = R * (math.cos(la0) * math.sin(la) - math.sin(la0) * math.cos(la) * math.cos(lo - lo0))
    return np.array((cx + x, cy - y)), cosc > 0

def globe_img(G, lon0, lat0, R, cx, cy, bg):
    x0, y0, out, al = G.render(lon0, lat0, R, cx, cy)
    arr = np.array(bg.convert("RGB")).astype(np.float32); h, w = out.shape[:2]
    arr[y0:y0 + h, x0:x0 + w] = arr[y0:y0 + h, x0:x0 + w] * (1 - al) + out * al
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

def dense(pts, k=20):
    out = []
    for p, q in zip(pts, pts[1:]):
        for i in range(k): out.append((p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k))
    out.append(pts[-1]); return out

def globe_route(im, pts, u, lon0, lat0, R, cx, cy, col=(220, 40, 40), w=12):
    P = dense(pts); n = max(2, int(len(P) * clamp(u)))
    lay = layer(); d = ImageDraw.Draw(lay); seg = []
    for lo, la in P[:n]:
        p, vis = gproj(lo, la, lon0, lat0, R, cx, cy)
        if vis: seg.append(tuple(p))
        elif len(seg) > 1: d.line(seg, fill=col + (240,), width=w, joint="curve"); seg = []
    if len(seg) > 1: d.line(seg, fill=col + (240,), width=w, joint="curve")
    im.alpha_composite(lay)
    lo, la = P[n - 1]; p, vis = gproj(lo, la, lon0, lat0, R, cx, cy); return p, vis

# ---------------- uçak & lale ----------------
def plane(im, x, y, L, col=(214, 218, 226), a=1.0, ang=0.0):
    """Üstten/hafif açılı nakliye uçağı (C-47/C-54). ang derece."""
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); s = L / 200.0; A = int(255 * a)
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def P(px, py): return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    dk = tuple(int(c * 0.65) for c in col)
    d.polygon([P(-20, -14), P(16, -98), P(32, -98), P(14, -14)], fill=col + (A,))
    d.polygon([P(-20, 14), P(16, 98), P(32, 98), P(14, 14)], fill=col + (A,))
    d.polygon([P(-78, -8), P(-62, -40), P(-52, -40), P(-62, -8)], fill=col + (A,))
    d.polygon([P(-78, 8), P(-62, 40), P(-52, 40), P(-62, 8)], fill=col + (A,))
    d.polygon([P(-88, 0), P(-68, -10), P(66, -12), P(96, 0), P(66, 12), P(-68, 10)], fill=col + (A,), outline=dk + (A,))
    d.polygon([P(70, -7), P(86, 0), P(70, 7)], fill=(40, 52, 74, A))
    for py in (-44, -22, 22, 44): d.line([P(24, py - 8), P(24, py + 8)], fill=(60, 64, 70, A), width=max(2, int(3 * s)))
    im.alpha_composite(lay)

def tulip(im, x, y, s, col=(210, 38, 48), stripe=(250, 234, 166), a=1.0, sway=0.0):
    """Alacalı lale çiçeği + sap + yapraklar (y = kök/taban)."""
    if a <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a)
    tx, ty = x + sway * 24 * s, y - 260 * s
    d.line([(x, y), (tx, ty)], fill=(58, 124, 62, A), width=max(4, int(14 * s)))
    d.polygon([(x, y - 20 * s), (x - 90 * s, y - 150 * s), (x - 50 * s, y - 180 * s), (x - 8 * s, y - 60 * s)], fill=(64, 136, 68, A))
    d.polygon([(x, y - 36 * s), (x + 86 * s, y - 166 * s), (x + 48 * s, y - 190 * s), (x + 8 * s, y - 72 * s)], fill=(52, 116, 58, A))
    d.pieslice((tx - 66 * s, ty - 140 * s, tx + 66 * s, ty + 20 * s), 0, 180, fill=col + (A,))
    d.polygon([(tx - 66 * s, ty - 60 * s), (tx - 54 * s, ty - 160 * s), (tx - 16 * s, ty - 110 * s), (tx, ty - 172 * s), (tx + 16 * s, ty - 110 * s), (tx + 54 * s, ty - 160 * s), (tx + 66 * s, ty - 60 * s)], fill=col + (A,))
    if stripe:
        for dx, h_ in ((-28, 126), (0, 152), (28, 126)):
            d.polygon([(tx + dx * s, ty - h_ * s), (tx + (dx - 10) * s, ty - 46 * s), (tx + (dx + 10) * s, ty - 46 * s)], fill=stripe + (A,))
    im.alpha_composite(lay)

# ---------------- uçak gemisi, tren, su kemeri, dalga halkası ----------------
def carrier(im, x, y, L, flag_kind=None, t=0.0, a=1.0, fire=0.0, tilt=0.0, flip=False):
    """Yandan büyük uçak gemisi (Midway)."""
    s = L / 700.0; f = -1 if flip else 1; lay = layer(); d = ImageDraw.Draw(lay)
    ca, sa = math.cos(tilt), math.sin(tilt); bob = math.sin(t * 1.9 + x * 0.01) * 5 * s
    def P(px, py): px *= f; return (x + (px * ca - py * sa) * s, y + bob + (px * sa + py * ca) * s)
    A = int(255 * a)
    d.polygon([P(-340, 0), P(350, -8), P(320, 48), P(-310, 48)], fill=(86, 92, 102, A))
    d.polygon([P(-350, -14), P(360, -14), P(345, 0), P(-335, 0)], fill=(64, 68, 76, A))
    d.line([P(-330, -7), P(330, -7)], fill=(236, 224, 170, A), width=max(2, int(4 * s)))
    d.polygon([P(40, -14), P(140, -14), P(130, -96), P(56, -96)], fill=(116, 122, 132, A))
    d.line([P(96, -96), P(96, -180)], fill=(70, 74, 82, A), width=max(2, int(5 * s)))
    for px in (-200, -110, -20):
        d.polygon([P(px - 22, -16), P(px + 26, -16), P(px + 8, -32), P(px - 18, -28)], fill=(44, 52, 64, A))
    d.line([P(-320, 50), P(330, 50)], fill=(230, 240, 244, int(140 * a)), width=max(2, int(7 * s)))
    im.alpha_composite(lay)
    if flag_kind:
        fx, fy = P(96, -170); flag(im, fx - (0 if not flip else 60 * s), fy - 50 * s, flag_kind, s=max(0.4, s * 1.3), t=t, a=a)
    if fire > 0:
        fl = layer(); df = ImageDraw.Draw(fl)
        for j, px in enumerate((-180, -30, 140)):
            fx, fy = P(px, -14); hh = (70 + 30 * math.sin(t * 9 + j)) * s * 1.4 * fire
            df.polygon([(fx - 34 * s, fy), (fx, fy - hh), (fx + 34 * s, fy)], fill=(250, 150, 40, int(230 * a)))
        im.alpha_composite(fl)

def train(im, x, y, L, t=0.0, a=1.0, flip=False):
    """Yandan buharlı lokomotif + vagon (Demiryolu)."""
    s = L / 600.0; f = -1 if flip else 1; lay = layer(); d = ImageDraw.Draw(lay); A = int(255 * a)
    def P(px, py): return (x + px * f * s, y + py * s)
    def box(x0, y0, x1, y1): return [P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)]
    d.polygon(box(-290, -80, -60, -10), fill=(120, 74, 44, A))
    d.polygon(box(-40, -110, 44, -10), fill=(44, 44, 48, A))
    d.polygon(box(44, -84, 210, -10), fill=(36, 36, 40, A))
    d.polygon([P(210, -10), P(270, 0), P(210, 0)], fill=(170, 44, 40, A))
    d.polygon(box(156, -156, 186, -84), fill=(36, 36, 40, A))
    for wx, r_ in ((-240, 22), (-110, 22), (-10, 32), (80, 32), (164, 22)):
        wc = P(wx, 0); rr = r_ * s; d.ellipse((wc[0] - rr, wc[1] - rr, wc[0] + rr, wc[1] + rr), fill=(64, 60, 56, A), outline=(214, 170, 82, A), width=max(2, int(4 * s)))
    im.alpha_composite(lay)
    sm = layer(); ds = ImageDraw.Draw(sm)
    for j in range(6):
        ph = (t * 0.6 + j / 6) % 1; sc = P(170 - 240 * ph * 0.8, -165 - ph * 130); rr = (18 + 52 * ph) * s
        ds.ellipse((sc[0] - rr, sc[1] - rr, sc[0] + rr, sc[1] + rr), fill=(224, 222, 218, int(150 * (1 - ph) * a)))
    im.alpha_composite(sm.filter(ImageFilter.GaussianBlur(4)))

def aqueduct(d, y, h, col=(208, 188, 152), tiers=3):
    """3 katlı Roma su kemeri (Pont du Gard)."""
    th = h / tiers
    for tr_ in range(tiers):
        yb = y - tr_ * th; yt = yb - th; n = 4 + tr_ * 4; step = W / n
        d.rectangle((0, yt, W, yb), fill=col)
        for j in range(n):
            cx = (j + 0.5) * step; rw = step * 0.34
            d.rectangle((cx - rw, yt + th * 0.35, cx + rw, yb), fill=(136, 186, 220))
            d.pieslice((cx - rw, yt + th * 0.14, cx + rw, yt + th * 0.56), 180, 360, fill=(136, 186, 220))
        d.rectangle((0, yt, W, yt + 12), fill=tuple(int(c * 0.85) for c in col))

def waves_ring(im, cx, cy, u, col=(60, 170, 210), max_r=420):
    """Yayılan tsunami/telsiz halkaları."""
    if u <= 0: return
    lay = layer(); d = ImageDraw.Draw(lay)
    for k in range(3):
        ph = (u + k * 0.33) % 1.0; r = max(8.0, ph * max_r); al = int(220 * (1 - ph))
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col + (al,), width=6)
    im.alpha_composite(lay)
