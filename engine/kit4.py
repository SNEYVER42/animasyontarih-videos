"""kit4: kit3 üstüne kapak yazısı, dönem müziği, görüntü tarzları (gravür, film, minyatür, gölge oyunu, yırtık kâğıt), grafikler ve 20. yy eşyaları."""
import kit as K, tarih as T
from kit3 import *
from PIL import ImageDraw, ImageFilter
SR = K.SR

def run(ep, cuts, heads, audio, kapak):
    """kapak=(büyük, küçük): ilk 1,6 sn büyük yazı (aynı zamanda paylaşım kapağı)."""
    f0 = cuts[0][1]
    def f(t, a, b):
        im = f0(t, a, b); e = 1 - ease(prog(t, 1.35, 1.75))
        if e > 0:
            lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); z = 190
            while T.text_size(T.font("serif_b", z), kapak[0])[0] > 960: z -= 8
            zk = 54
            while T.text_size(T.font("sans_b", zk), kapak[1])[0] > 960: zk -= 2
            d.rectangle((0, 1090, W, 1500), fill=(8, 10, 18, int(150 * e))); lay = lay.filter(ImageFilter.GaussianBlur(46)); d = ImageDraw.Draw(lay)
            d.text((W / 2, 1235), kapak[0], font=T.font("serif_b", z), fill=(255, 226, 140, int(255 * e)), anchor="mm", stroke_width=7, stroke_fill=(20, 12, 8, int(235 * e)))
            d.text((W / 2, 1390), kapak[1], font=T.font("sans_b", zk), fill=(255, 250, 238, int(255 * e)), anchor="mm", stroke_width=5, stroke_fill=(20, 12, 8, int(235 * e)))
            im = im.convert("RGBA"); im.alpha_composite(lay)
        return im
    K.run(ep, [(cuts[0][0], f)] + cuts[1:], heads, audio)

# ---------------- tarz filtreleri: yeni = filtre(sahne) ----------------
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_LN = {k: (.5 + .5 * np.sin((_xx * a + _yy * b) * 6.283 / p)).astype(np.float32) for k, (a, b, p) in dict(a=(.5, .866, 7), b=(-.5, .866, 7), c=(1, 0, 6)).items()}
_KG = (T.noise(H, W, 5, 71) * .5 + T.noise(H, W, 60, 72) * .5).astype(np.float32)
def gravur(f):
    """1800'ler gazete gravürü: sepya kâğıt + çapraz tarama."""
    def g(t, a, b):
        im = cv2.cvtColor(np.array(f(t, a, b).convert("RGB")), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255; im = np.clip((im + .1) * 1.3, 0, 1)
        ed = np.clip(cv2.absdiff(im, cv2.GaussianBlur(im, (0, 0), 3)) * 5, 0, 1); k = np.ones_like(im)
        for ln, lo in (("a", .78), ("b", .52), ("c", .3)): k *= 1 - .8 * np.clip((_LN[ln] - np.clip((im - lo + .3) / .5, 0, 1)) * 5, 0, 1)
        k = np.clip(k * (1 - .8 * ed), 0, 1) * (.9 + .16 * _KG); k = k[..., None]
        return Image.fromarray(np.clip(k * np.array((240, 226, 194), np.float32) + (1 - k) * np.array((46, 34, 26), np.float32), 0, 255).astype(np.uint8)).convert("RGBA")
    return g
def film(f, renk=(1.0, .93, .78)):
    """Eski sinema filmi: soluk renk, grenli, hafif titrek ışık (konum oynamaz)."""
    def g(t, a, b):
        im = np.array(f(t, a, b).convert("RGB")).astype(np.float32); y = im.mean(2, keepdims=True); im = (y * .82 + im * .18) * np.array(renk, np.float32) * (1 + .03 * math.sin(t * 23))
        n = np.random.default_rng(int(t * 24)); q = cv2.resize(n.standard_normal((H // 3, W // 3)).astype(np.float32), (W, H)) * 9; im += q[..., None]
        for _ in range(2): x = int(n.random() * W); im[:, x:x + 2] += 26
        return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).convert("RGBA")
    return g
_CER = {}
def minya(f, renk=(24, 66, 110)):
    """Minyatür levhası: altın çerçeve + bitki süsü, görüntü içte."""
    def g(t, a, b):
        if renk not in _CER:
            s = C.ImageSurface(C.FORMAT_ARGB32, W, H); c = C.Context(s); setc(c, renk); c.rectangle(0, 0, W, H); c.rectangle(76, 300, W - 152, 1210); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.fill()
            pts = [(38, y) for y in range(330, 1500, 78)] + [(W - 38, y) for y in range(330, 1500, 78)] + [(x, y) for y in (180, 1560, 1700, 1840) for x in range(40, W, 90)] + [(x, 262) for x in range(40, W, 90)]
            for i, (x, y) in enumerate(pts):
                for k in range(6): ell(c, x + 15 * math.cos(k * 1.047), y + 15 * math.sin(k * 1.047), 11, 6, k * 1.047); setc(c, ((214, 70, 70), (236, 196, 96), (120, 190, 190))[i % 3], .9); c.fill()
                ell(c, x, y, 6, 6); setc(c, (250, 240, 200)); c.fill()
            for o, w, q in ((0, 14, (226, 184, 84)), (16, 4, (120, 30, 34)), (-14, 4, (240, 220, 150))): c.rectangle(76 + o, 300 + o, W - 152 - 2 * o, 1210 - 2 * o); setc(c, q); c.set_line_width(w); c.stroke()
            s.flush(); _CER[renk] = Image.fromarray(cv2.cvtColor(np.frombuffer(s.get_data(), np.uint8).reshape(H, W, 4).copy(), cv2.COLOR_BGRA2RGBA))
        im = f(t, a, b).convert("RGBA"); im.alpha_composite(_CER[renk]); return im
    return g
def yirtik(f, once=(236, 224, 196)):
    """Belgesel geçişi: sahne yırtık kâğıdın altından açılır (ilk 0,55 sn)."""
    r = np.random.default_rng(9); n = np.cumsum(r.standard_normal(H)) ; n = cv2.GaussianBlur((n - np.linspace(n[0], n[-1], H)).astype(np.float32).reshape(-1, 1), (1, 41), 6).ravel() * 5 + r.standard_normal(H) * 2
    def g(t, a, b):
        im = f(t, a, b); u = (t - a) / .55
        if not 0 <= u < 1: return im
        A = np.array(im.convert("RGB")).astype(np.float32); e = (T.eio(u) * (W + 340) - 170 + n)[:, None]; d = _xx - e
        P_ = np.array(once, np.float32) * (.9 + .18 * _KG[..., None]); k = np.clip(d, 0, 1)[..., None]; w = (np.clip(1 - np.abs(d - 12) / 14, 0, 1) * .9)[..., None]; s = (np.clip(1 + d / 46, 0, 1) * (d < 0) * .5)[..., None]
        A = A * (1 - s); A = A * (1 - k) + P_ * k; A = A * (1 - w) + 252 * w; return Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert("RGBA")
    return g
def perde(c, col=(255, 214, 140)):
    """Karagöz perdesi zemini."""
    c.set_source(rg(540, 1000, 1000, (0, (255, 244, 206)), (.5, col), (1, (150, 84, 40)))); c.paint()
    for k in range(60): c.move_to(0, k * 34); c.line_to(W, k * 34); setc(c, (120, 70, 30), .05); c.set_line_width(2); c.stroke()
def perde_on(c):
    for sx in (-1, 1):
        for k in range(4): x = 540 + sx * (540 - k * 30); smooth(c, [(x - 40, -20), (x + 40, -20), (x + 34, 900), (x + 46, H + 20), (x - 46, H + 20), (x - 34, 900)]); c.set_source(shade((150, 26, 36), x - 44, x + 44)); c.fill()
    smooth(c, [(-40, 280), (180, 420), (360, 300), (540, 430), (720, 300), (900, 420), (1120, 280), (1120, -40), (-40, -40)]); c.set_source(lg(0, 0, 0, 430, (0, (90, 12, 22)), (1, (176, 34, 44)))); c.fill_preserve(); setc(c, (236, 196, 96)); c.set_line_width(12); c.stroke()
def tahta(c):
    """Kara tahta."""
    c.set_source(lg(0, 0, W, H, (0, (44, 82, 68)), (1, (28, 58, 48)))); c.paint(); r = np.random.default_rng(3)
    for _ in range(40): ell(c, r.random() * W, r.random() * H, 160 + 160 * r.random(), 20 + 30 * r.random(), -.3); setc(c, (240, 246, 240), .025); c.fill()
    c.rectangle(18, 300, W - 36, 1240); setc(c, (134, 90, 52)); c.set_line_width(36); c.stroke()
def ebru(c, cols=((22, 58, 104), (40, 110, 150), (230, 214, 170), (180, 60, 60))):
    """Ebru kâğıdı deseni."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32) / 3; u = x * .02 + 1.6 * np.sin(y * .017) + .7 * np.sin(x * .05 + y * .03); v = y * .028 + 1.3 * np.sin(x * .021 + u) + .5 * np.sin(y * .06); k = (np.sin(v * 1.5 + 1.2 * np.sin(u * 1.1)) * .5 + .5) * (len(cols) - .01)
    P_ = np.array(cols, np.float32); i = k.astype(int); e = np.abs(k - i - .5) * 2; a = P_[i] * (.8 + .2 * (1 - e[..., None] ** 4)); a = cv2.GaussianBlur(a, (0, 0), 1.6) * .8; a = np.dstack([np.clip(a[..., ::-1], 0, 255), np.full((H, W), 255, np.float32)]).astype(np.uint8).copy()
    s = C.ImageSurface(C.FORMAT_ARGB32, W, H, a.reshape(-1).data, W * 4); c.set_source_surface(s); c.paint()
def kat(S, key, fn, dx=0.0, dy=0.0):
    """Derinlik katmanı (parallax): saydam geniş katman, dx kadar kayar."""
    stamp(S.c, sprite(("kat", key), W + 480, H, 240, 0, fn), dx, dy)

# ---------------- grafik ----------------
def fmt(n): return f"{int(round(n)):,}".replace(",", ".")
def sayac(S, x, y, n, q, alt="", t0=.2, d=1.4, size=170, col=(255, 226, 120), n0=0, ek=""):
    e = T.eio(prog(q, t0, t0 + d)); S.txt(x, y, fmt(n0 + (n - n0) * e) + ek, size, col, on(q, t0 - .1)); alt and S.txt(x, y + size * .78, alt, 44, (255, 250, 238), on(q, t0), "sans_b")
def cubuk(S, y, items, q, t0=.2, x0=110, w=860, h=130, yazi=(255, 250, 238)):
    """Yatay karşılaştırma çubukları: [(ad, değer, renk, metin)]"""
    c = S.c; M_ = max(i[1] for i in items)
    for k, (ad, v, col, m) in enumerate(items):
        e = T.eio(prog(q, t0 + k * .35, t0 + .9 + k * .35)); yy = y + k * (h + 130); c.rectangle(x0, yy, w, h); setc(c, (0, 0, 0), .3); c.fill(); c.rectangle(x0, yy, max(4, w * v / M_ * e), h); c.set_source(lg(0, yy, 0, yy + h, (0, mix(col, (255, 255, 255), .25)), (1, col))); c.fill_preserve(); setc(c, (255, 250, 236)); c.set_line_width(3); c.stroke(); S.txt(540, yy - 42, f"{ad}: {m}", 50, yazi, on(q, t0 + k * .35), "sans_b")
def zaman(S, y, items, q, u0=.0, d=.6, col=(255, 226, 120)):
    """Zaman çizgisi: [(yıl, olay)]"""
    c = S.c; n = len(items); X = [190 + 700 * i / (n - 1) for i in range(n)]; e = prog(q, .1, .1 + d * n); c.move_to(X[0], y); c.line_to(X[0] + (X[-1] - X[0]) * e, y); setc(c, col); c.set_line_width(9); c.stroke()
    for i, (yil, ol) in enumerate(items): a = on(q, .1 + d * i); dot(c, (X[i], y), a, RED, 20); S.txt(X[i], y - 76, yil, 66 if len(yil) < 7 else 48, col, a); S.txt(X[i], y + 70, ol, 34, (255, 250, 238), a, "sans_b")

# ---------------- eşyalar ----------------
def insan(i, **k):
    """Sivil 20. yy insanı."""
    return dict(dict(robe=((90, 100, 130), (150, 74, 62), (74, 116, 104), (178, 140, 76), (104, 80, 124), (96, 84, 72))[i % 6], hat=("hair", "hair", "peak", "hair", "ortu", "hair")[i % 6], hatc=((60, 42, 32), (120, 84, 50), (70, 66, 70), (40, 32, 30), (150, 110, 120), (170, 130, 80))[i % 6], length=(None, 60, 60, None, 20, 70)[i % 6], sash=None, pants=((60, 66, 86), (84, 74, 66))[i % 2], boots=(44, 38, 40), trim=(230, 224, 210)), **k)
def subay(robe=(92, 104, 80), **k): return dict(dict(robe=robe, hat="peak", hatc=robe, length=70, buttons=True, sash=(80, 56, 38), belt=True, pants=tuple(v * .85 for v in robe), boots=(34, 28, 26), trim=(226, 190, 96)), **k)
def masa(c, x, y, w, h=170, col=(120, 78, 48)):
    c.rectangle(x - w / 2, y - h, w, 34); c.set_source(shade(col, x - w / 2, x + w / 2)); c.fill_preserve(); setc(c, col, 1, .35); c.set_line_width(3); c.stroke(); c.rectangle(x - w / 2 + 20, y - h + 34, w - 40, h - 34); c.set_source(lg(0, y - h, 0, y, (0, tuple(v * .8 for v in col)), (1, tuple(v * .5 for v in col)))); c.fill_preserve(); setc(c, col, 1, .3); c.stroke()
def oda(wall_=(150, 150, 130), floor=(110, 84, 64), y=1230, pencere=None, lamba=True):
    def f(c):
        c.rectangle(0, 0, W, y); c.set_source(lg(0, 0, 0, y, (0, tuple(v * .6 for v in wall_)), (1, wall_))); c.fill(); c.rectangle(0, y - 210, W, 210); setc(c, tuple(v * .7 for v in wall_)); c.fill(); c.rectangle(0, y - 222, W, 14); setc(c, tuple(v * .5 for v in wall_)); c.fill()
        if pencere:
            for x in (250, 830): c.rectangle(x - 130, 560, 260, 360); c.set_source(lg(0, 560, 0, 920, (0, pencere[0]), (1, pencere[1]))); c.fill_preserve(); setc(c, (236, 228, 208)); c.set_line_width(18); c.stroke(); c.move_to(x, 560); c.line_to(x, 920); c.move_to(x - 130, 740); c.line_to(x + 130, 740); c.set_line_width(10); c.stroke()
        c.rectangle(0, y, W, H - y); c.set_source(lg(0, y, 0, H, (0, floor), (1, tuple(v * .5 for v in floor)))); c.fill()
        for k in range(-6, 14): c.move_to(540 + (k - 4) * 110, y); c.line_to(540 + (k - 4) * 300, H); setc(c, (0, 0, 0), .16); c.set_line_width(4); c.stroke()
        if lamba: c.move_to(540, 0); c.line_to(540, 420); setc(c, (40, 36, 34)); c.set_line_width(6); c.stroke(); glow(c, 540, 470, 520, (255, 220, 150), .5); poly(c, [(450, 480), (500, 410), (580, 410), (630, 480)]); fs(c, (60, 90, 80))
    return f
def telefon(c, x, y, s=1.0, col=(34, 34, 40)):
    c.save(); c.translate(x, y); c.scale(s, s); smooth(c, [(-70, 0), (-52, -56), (52, -56), (70, 0)]); fs(c, col); ell(c, 0, -28, 24, 20); fs(c, (210, 206, 196)); smooth(c, [(-84, -58), (-80, -86), (0, -92), (80, -86), (84, -58), (56, -56), (50, -70), (-50, -70), (-56, -56)]); fs(c, col); c.restore()
def araba(c, x, y, s=1.0, t=0.0, col=(30, 30, 36), don=1.0, flip=False):
    """1960'lar otomobili (Devrim). y = yol."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); ell(c, 0, 4, 330, 20); setc(c, (0, 0, 0), .3); c.fill()
    smooth(c, [(-150, -150), (-104, -236), (-60, -250), (70, -250), (110, -236), (164, -150)]); fs(c, col); poly(c, [(-126, -152), (-92, -226), (-8, -230), (-8, -152)]); fs(c, (160, 200, 214)); poly(c, [(8, -152), (8, -230), (88, -226), (138, -152)]); fs(c, (160, 200, 214))
    smooth(c, [(-306, -138), (-290, -156), (-150, -160), (160, -160), (286, -150), (312, -130), (316, -60), (300, -44), (-300, -44), (-314, -66)]); c.set_source(lg(0, -160, 0, -44, (0, mix(col, (255, 255, 255), .3)), (.4, col), (1, tuple(v * .5 for v in col)))); c.fill_preserve(); setc(c, col, 1, .3); c.set_line_width(4); c.stroke()
    c.move_to(-306, -106); c.line_to(312, -106); setc(c, (214, 218, 226)); c.set_line_width(7); c.stroke(); c.rectangle(-326, -70, 52, 16); fs(c, (214, 218, 226), lw=2); c.rectangle(276, -70, 52, 16); fs(c, (214, 218, 226), lw=2); ell(c, 300, -122, 14, 18); fs(c, (255, 240, 180), lw=2); c.rectangle(-314, -134, 12, 30); fs(c, (190, 30, 36), lw=2); c.move_to(0, -156); c.line_to(0, -50); setc(c, (0, 0, 0), .35); c.set_line_width(3); c.stroke()
    for wx in (-190, 190):
        ell(c, wx, -46, 60, 60); fs(c, (24, 24, 28)); ell(c, wx, -46, 32, 32); fs(c, (206, 210, 218)); [(c.move_to(wx, -46), c.line_to(wx + 30 * math.cos(t * don + k * 1.257), -46 + 30 * math.sin(t * don + k * 1.257)), setc(c, (110, 114, 122)), c.set_line_width(4), c.stroke()) for k in range(5)]
    c.restore()
def kamyon(c, x, y, s=1.0, t=0.0, col=(96, 104, 72), yuk=None):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 4, 330, 20); setc(c, (0, 0, 0), .3); c.fill(); c.rectangle(-310, -190, 390, 120); fs(c, col); [(c.move_to(k, -190), c.line_to(k, -70), setc(c, (0, 0, 0), .25), c.set_line_width(4), c.stroke()) for k in range(-260, 80, 56)]
    if yuk: yuk(c)
    smooth(c, [(90, -60), (90, -270), (190, -270), (220, -180), (310, -160), (316, -60)]); fs(c, col); poly(c, [(110, -180), (110, -250), (182, -250), (202, -180)]); fs(c, (170, 204, 214)); ell(c, 306, -120, 12, 18); fs(c, (255, 240, 180)); c.rectangle(-316, -72, 640, 20); fs(c, (50, 48, 44))
    for wx in (-220, -100, 220): ell(c, wx, -42, 50, 50); fs(c, (26, 26, 30)); ell(c, wx, -42, 22, 22); fs(c, (150, 152, 150)); c.move_to(wx, -42); c.line_to(wx + 40 * math.cos(t), -42 + 40 * math.sin(t)); setc(c, (90, 90, 92)); c.set_line_width(5); c.stroke()
    c.restore()
def makineli(c, x, y, s=1.0, q=9.0, flip=False, ates=True):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s); limb(c, [(-10, -90), (-80, 0)], 10, (70, 72, 78)); limb(c, [(-10, -90), (50, 0)], 10, (70, 72, 78)); ell(c, -10, -150, 66, 13); fs(c, (84, 88, 94)); c.rectangle(-150, -128, 170, 40); fs(c, (90, 94, 100)); limb(c, [(20, -108), (230, -112)], 26, (74, 78, 86)); limb(c, [(230, -112), (270, -113)], 12, (50, 52, 58)); limb(c, [(-150, -104), (-230, -70)], 20, (120, 78, 48))
    if ates and (q * 9) % 1 < .5: glow(c, 300, -114, 110, (255, 210, 110), .9); poly(c, [(276, -124), (350, -114), (276, -102)]); setc(c, (255, 240, 170)); c.fill()
    c.restore()
def emu(c, x, y, s=1.0, t=0.0, flip=False, kos=1.0):
    w = t * 13; b = abs(math.sin(w)) * 14 * kos; c.save(); c.translate(x, y); c.scale(-s if flip else s, s); ell(c, 0, 4, 80, 10); setc(c, (0, 0, 0), .22); c.fill(); c.translate(0, -b)
    for k in (0, 1): q = math.sin(w + k * math.pi) * .75 * kos; kx, ky = -6 + 70 * math.sin(q), -160 + 80 * math.cos(q); q2 = q - .5 * max(0, math.cos(w + k * math.pi)) * kos; fx, fy = kx + 78 * math.sin(q2), ky + 78 * math.cos(q2); limb(c, [(-6, -160), (kx, ky), (fx, fy)], 12, (120, 104, 84) if k else (96, 82, 66)); limb(c, [(fx - 6, fy), (fx + 28, fy + 3)], 7, (84, 72, 58))
    limb(c, [(54, -220), (92, -300), (100, -372)], 24, (92, 82, 74)); smooth(c, [(-116, -190), (-90, -250), (-10, -272), (64, -244), (76, -200), (30, -156), (-50, -146), (-104, -160)]); c.set_source(lg(0, -272, 0, -146, (0, (132, 108, 80)), (1, (66, 52, 42)))); c.fill_preserve(); setc(c, (44, 34, 28)); c.set_line_width(4); c.stroke()
    for k in range(12): xx = -104 + k * 14; c.move_to(xx, -238 + abs(k - 5) * 4); c.curve_to(xx - 14, -210, xx - 18, -190, xx - 26, -168 + (k % 3) * 8); setc(c, (50, 40, 32), .6); c.set_line_width(4); c.stroke()
    ell(c, 106, -388, 24, 20); fs(c, (70, 84, 100)); poly(c, [(124, -396), (164, -382), (124, -376)]); fs(c, (44, 42, 44)); ell(c, 112, -392, 6, 6); setc(c, (240, 160, 60)); c.fill(); ell(c, 113, -392, 3, 3); setc(c, (10, 10, 10)); c.fill(); [(c.move_to(98 + k * 5, -406), c.line_to(92 + k * 6, -424), setc(c, (30, 28, 28)), c.set_line_width(3), c.stroke()) for k in range(4)]; c.restore()
def ayi(c, x, y, s=1.0, t=0.0, flip=False, kutu=False, kol=20, yavru=False, sapka=False, otur=False, el=None):
    """Ayakta duran ayı. y = ayak."""
    k, d, m = (124, 84, 50), (92, 60, 36), (186, 146, 100); w = math.sin(t * 5) * (0 if otur else 1); c.save(); c.translate(x, y); c.scale(-s if flip else s, s); ell(c, 0, 4, 110, 14); setc(c, (0, 0, 0), .24); c.fill()
    for j in (-1, 1): smooth(c, [(j * 20, -130), (j * 78, -126), (j * 76, -40), (j * 90, -8 + 6 * w * j), (j * 16, -4 + 6 * w * j)]); fs(c, k if j > 0 else d); ell(c, j * 54, -8 + 6 * w * j, 42, 16); fs(c, d)
    smooth(c, [(-70, -330), (70, -330), (104, -220), (92, -110), (0, -90), (-92, -110), (-104, -220)]); c.set_source(shade(k, -104, 110)); c.fill_preserve(); setc(c, k, 1, .35); c.set_line_width(4); c.stroke(); ell(c, 6, -200, 56, 84); setc(c, m, .55); c.fill()
    limb(c, [(-72, -300), (-96, -230), (-60 + (40 if kutu else 0), -186)], 44, d); ell(c, 0, -392, 78, 70); c.set_source(shade(k, -80, 84)); c.fill_preserve(); setc(c, k, 1, .35); c.stroke()
    for j in (-1, 1): ell(c, j * 58, -448, 25, 25); fs(c, k); ell(c, j * 58, -448, 13, 13); setc(c, m); c.fill(); ell(c, 14 + j * 26, -404, 8, 9); setc(c, (24, 16, 12)); c.fill(); ell(c, 16 + j * 26, -407, 3, 3); setc(c, (255, 255, 255)); c.fill()
    ell(c, 20, -368, 38, 29); fs(c, m, lw=2.5); ell(c, 26, -382, 15, 10); setc(c, (30, 20, 16)); c.fill(); c.move_to(24, -372); c.line_to(24, -358); c.curve_to(14, -348, 4, -352, 2, -358); c.move_to(24, -358); c.curve_to(34, -348, 44, -352, 46, -358); setc(c, (50, 32, 22)); c.set_line_width(4); c.stroke()
    if sapka: smooth(c, [(-56, -446), (-40, -492), (44, -496), (66, -450), (0, -440)]); fs(c, (112, 104, 70)); poly(c, [(20, -452), (84, -446), (74, -434), (16, -440)]); fs(c, (60, 48, 36))
    if kutu: crate(c, 60, -170, 190, 96, (130, 112, 66), (70, 60, 40)); limb(c, [(72, -300), (120, -230), (90, -186)], 44, k)
    else:
        q = math.radians(kol); ex, ey = 74 + 74 * math.sin(q), -300 + 74 * math.cos(q); hx, hy = ex + 60 * math.sin(q + .5), ey + 60 * math.cos(q + .5); limb(c, [(74, -300), (ex, ey), (hx, hy)], 44, k)
        if el: c.save(); c.translate(hx, hy); el(c); c.restore()
    c.restore()
def cam(c, x, y, s=1.0, t=0.0, mum=True):
    """Küçük Noel çamı + mumlar."""
    c.rectangle(x - 7 * s, y - 24 * s, 14 * s, 24 * s); fs(c, (96, 66, 42), lw=2)
    for k in range(3): yy = y - (20 + k * 44) * s; w = (66 - k * 16) * s; poly(c, [(x - w, yy), (x, yy - 76 * s), (x + w, yy)]); c.set_source(shade((44, 100, 66), x - w, x + w)); c.fill()
    if mum:
        for i, (dx, dy) in enumerate(((-46, 24), (0, 22), (46, 24), (-32, 68), (32, 68), (-14, 110), (16, 108), (0, 158))): glow(c, x + dx * s, y - dy * s, 40 * s, (255, 206, 110), .7 + .2 * math.sin(t * 9 + i * 2)); ell(c, x + dx * s, y - dy * s, 5 * s, 8 * s); setc(c, (255, 246, 200)); c.fill()
def kar_yer(c, y, sd=3):
    ground(c, y, (236, 242, 250), (168, 186, 212), sd); r = np.random.default_rng(sd)
    for _ in range(40): x, yy = r.random() * W, y + 30 + (H - y) * r.random(); ell(c, x, yy, 60, 7); setc(c, (120, 146, 184), .16); c.fill()
def ekran(c, x, y, w, h, renk=(20, 46, 34), govde=(96, 104, 100)):
    """Radar/bilgisayar ekranı gövdesi."""
    c.rectangle(x - w / 2 - 44, y - h / 2 - 44, w + 88, h + 120); c.set_source(shade(govde, x - w / 2, x + w / 2)); c.fill_preserve(); setc(c, govde, 1, .3); c.set_line_width(5); c.stroke(); c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source(rg(x, y, w * .75, (0, tuple(v * 1.9 for v in renk)), (1, renk))); c.fill_preserve(); setc(c, (20, 24, 24)); c.set_line_width(9); c.stroke()
    for k in range(5): ell(c, x - w / 2 + 30 + k * 50, y + h / 2 + 38, 13, 13); fs(c, ((190, 50, 44), (220, 170, 60), (90, 160, 90))[k % 3], lw=2)
def tabut(c, x, y, s=1.0, ortu=(150, 34, 44)):
    c.save(); c.translate(x, y); c.scale(s, s); poly(c, [(-230, 0), (-250, -84), (-190, -130), (190, -130), (250, -84), (230, 0)]); fs(c, (112, 74, 46), lw=4); smooth(c, [(-250, -70), (-196, -140), (196, -140), (250, -70), (236, -20), (0, -40), (-236, -20)]); fs(c, ortu); c.move_to(-236, -26); c.curve_to(-80, -46, 80, -46, 236, -26); setc(c, (236, 196, 96)); c.set_line_width(9); c.stroke(); c.restore()
def mektup(c, x, y, w, h, ang=0.0, sat=9, muhur=(170, 30, 36), rt=False, e=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.rectangle(-w / 2 + 10, -h / 2 + 12, w, h); setc(c, (0, 0, 0), .3); c.fill(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source(lg(-w / 2, 0, w / 2, 0, (0, (250, 240, 212)), (1, (228, 210, 168)))); c.fill_preserve(); setc(c, (130, 104, 70)); c.set_line_width(3); c.stroke()
    for i in range(int(sat * e)): yy = -h * .38 + i * h * .68 / sat; c.move_to(-w * .4, yy); [c.line_to(-w * .4 + k * w * .02, yy + 5 * math.sin(k * 1.9 + i * 3)) for k in range(int(40 * (.62 if i == sat - 1 else 1)))]; setc(c, (56, 40, 34), .85); c.set_line_width(4); c.stroke()
    if muhur: ell(c, w * .28, h * .36, w * .085, w * .085); fs(c, muhur); ell(c, w * .28, h * .36, w * .05, w * .05); setc(c, tuple(v * .7 for v in muhur)); c.set_line_width(4); c.stroke()
    c.restore()
def yuzuk(c, x, y, s=1.0, tas=(190, 30, 44)):
    c.save(); c.translate(x, y); c.scale(s, s); glow(c, 0, -20, 240, (255, 220, 130), .5); ell(c, 0, 40, 84, 90); setc(c, (120, 80, 20)); c.set_line_width(40); c.stroke(); ell(c, 0, 40, 84, 90); setc(c, (240, 196, 80)); c.set_line_width(28); c.stroke(); ell(c, -6, 36, 80, 86); setc(c, (255, 240, 180), .7); c.set_line_width(6); c.stroke()
    ell(c, 0, -58, 62, 44); fs(c, (226, 178, 66), lw=4); ell(c, 0, -60, 44, 30); c.set_source(rg(-12, -72, 50, (0, (255, 160, 160)), (.5, tas), (1, tuple(v * .5 for v in tas)))); c.fill(); c.restore()

# ---------------- dönem müziği ----------------
def _nota(f, d, tur):
    t = np.arange(int(d * SR)) / SR; vb = 1 + .006 * np.sin(2 * math.pi * 5.2 * t) * np.minimum(1, t / .4); ph = 2 * math.pi * np.cumsum(f * vb) / SR; ar = lambda a, r: np.minimum(1, t / a) * np.minimum(1, (d - t) / r).clip(0)
    if tur == "ney": return (np.sin(ph) + .25 * np.sin(2 * ph) + .08 * np.sin(3 * ph) + .05 * K.lp(K.noise(len(t), int(f)), 2400)) * ar(.12, .25)
    if tur == "zurna": return K.lp(np.sign(np.sin(ph)) * .5 + .5 * np.sin(3 * ph), 1500) * ar(.02, .08)
    if tur == "tel": return (np.sin(ph) + .5 * np.sin(2 * ph) + .28 * np.sin(3 * ph) + .14 * np.sin(4 * ph)) * np.exp(-t * 3.4) * np.minimum(1, t / .004)
    if tur == "piyano": return (np.sin(ph) + .4 * np.sin(2 * ph) + .15 * np.sin(3 * ph)) * np.exp(-t * 1.7) * np.minimum(1, t / .006)
    return (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph) + .15 * np.sin(5 * ph)) * ar(.5, .6)  # koro/yaylı
MUZ = dict(  # kök Hz, tını, [(yarım ses, vuruş)], vuruş sn, davul
    mehter=(220, "zurna", ((0, 1), (1, 1), (4, 2), (5, 1), (4, 1), (1, 2), (4, 1), (5, 1), (7, 2), (5, 1), (4, .5), (1, .5), (0, 2)), .46, "mehter"),
    ney=(294, "ney", ((0, 3), (1, 1), (4, 3), (5, 1), (4, 2), (1, 2), (0, 4), (-2, 1), (0, 1), (1, 2), (0, 4)), .72, None),
    mars=(131, "yay", ((0, 1), (0, 1), (3, 1), (7, 1), (5, 2), (3, 1), (2, 1), (0, 2), (-5, 2)), .5, "trampet"),
    gerilim=(65.4, "yay", ((0, 4), (1, 4), (0, 4), (-2, 4)), .8, "nabiz"),
    piyano=(220, "piyano", ((0, 1), (3, 1), (7, 1), (12, 1), (10, 1), (7, 1), (3, 1), (7, 1), (-4, 1), (3, 1), (8, 1), (12, 1), (-2, 1), (2, 1), (5, 1), (10, 1)), .42, None),
    bozkir=(147, "tel", ((0, .5), (0, .5), (7, 1), (5, .5), (3, .5), (0, 1), (-2, .5), (0, .5), (3, 1), (5, .5), (3, .5), (0, 1)), .42, "nal"),
    kelt=(294, "ney", ((0, 1), (2, 1), (3, 2), (7, 1), (5, 1), (3, 2), (2, 1), (0, 1), (-2, 2), (0, 4)), .5, None),
    koro=(110, "yay", ((0, 4), (3, 4), (5, 4), (7, 4), (5, 4), (2, 4)), .8, None),
    neseli=(262, "tel", ((0, 1), (4, 1), (7, 1), (4, 1), (9, 1), (7, 1), (4, 2), (5, 1), (2, 1), (7, 1), (5, 1), (4, 1), (2, 1), (0, 2)), .27, "uf"))
def muz(ad, dur, kok=1.0):
    f0, tur, seq, vu, dv = MUZ[ad]; n = int(dur * SR); x = np.zeros(n + 8 * SR); t = .3; i = 0
    while t < dur:
        s, d = seq[i % len(seq)]; q = _nota(f0 * kok * 2 ** (s / 12), d * vu * (1.0 if tur != "piyano" else 3), tur); j = int(t * SR); m = min(len(q), len(x) - j); x[j:j + m] += q[:m] * .5
        if tur == "yay": q = _nota(f0 * kok * 2 ** ((s + 7) / 12), d * vu, tur); x[j:j + min(len(q), len(x) - j)] += q[:len(x) - j] * .25
        t += d * vu; i += 1
    pat = dict(mehter=[(0, 62, .9), (1, 180, .4), (1.5, 180, .4), (2, 62, .9), (3, 180, .5)], trampet=[(0, 190, .5), (.5, 210, .25), (.75, 210, .25), (1, 190, .5), (2, 190, .5), (2.5, 210, .25), (3, 60, .8)], nabiz=[(0, 46, .8), (.4, 46, .5)], nal=[(0, 120, .35), (.66, 150, .22), (1.33, 120, .3), (2, 90, .4), (3, 140, .25)], uf=[(0, 80, .6), (1, 200, .3), (2, 80, .6), (3, 200, .3)]).get(dv, [])
    k = 0
    while pat and k * 4 * vu < dur:
        for o, f, g in pat: h = T.boom(.4 if f < 100 else .12, k * 7 + int(o * 4), f); j = int((k * 4 + o) * vu * SR); m = min(len(h), len(x) - j); m > 0 and x.__setitem__(slice(j, j + m), x[j:j + m] + h[:m] * g)
        k += 1
    x = x[:n]; return x / (np.abs(x).max() + 1e-9)
def ses(ep, ad, fx=(), kok=1.0, bed=None, g=.24):
    """audio(dur): dönem müziği + ortam + efektler [(cümle ya da sn>=1000+x, ses, kazanç, kayma)]."""
    def f(dur):
        m = K.Mix(dur); m.bed(muz(ad, dur, kok), g)
        for b, k in bed or (): m.bed(b(dur), k)
        for i, s, k, *o in fx: m.add(ep.s(i) + (o[0] if o else 0), s, k)
        return m.out()
    return f
alkis = lambda d=2.6, s=4: K.lp(K.noise(int(d * SR), s), 1500) * np.hanning(int(d * SR)) * 3
def tik(n=14, ara=.12, f=900): x = np.zeros(int((n * ara + .3) * SR)); [x.__setitem__(slice(int(i * ara * SR), int(i * ara * SR) + int(.05 * SR)), np.sin(2 * math.pi * f * np.arange(int(.05 * SR)) / SR) * np.hanning(int(.05 * SR))) for i in range(n) if i % 5 != 3]; return x
def tara(n=16, ara=.09): x = np.zeros(int((n * ara + .3) * SR)); [x.__setitem__(slice(int(i * ara * SR), int(i * ara * SR) + int(.08 * SR)), T.boom(.08, i, 160)[:int(.08 * SR)]) for i in range(n)]; return x
