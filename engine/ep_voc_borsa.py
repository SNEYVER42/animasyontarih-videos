"""Amsterdam Borsası: VOC (1602) — Hollanda haritası, tek gemi vs ortak kasa, Asya baharat rotası, borsa."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s102_voc_borsa")
NL, GOLD, TEAL, DARK = (206, 98, 34), (222, 180, 68), (34, 118, 126), (26, 34, 46)
AMS = (4.90, 52.37)
MAP = T.color_map(-14, 28, 34, 72, 34, seed=102, kx=0.72)
G = T.Globe(tex_ppd=10, seed=102)
VOC_R = [(4.9, 52.3), (-14, 34), (-16, 12), (18, -35), (56, -12), (82, 6), (106, -6)]

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((24, 30, 44), (16, 20, 30))
    Q.coin_rain(im, t, a, n=24, seed=102)
    T.tag(im, (W / 2, 460), "RİSKİ BİNLERCE CÜZDANA BÖLEN DÜZENEK", bg=NL, size=30)
    return im

def sc_1602(t, a, b):
    def ex(im, P, t):
        Q.flag(im, int(P(AMS)[0]) - 20, int(P(AMS)[1]) - 150, "nl", s=0.95, t=t)
        Q.marker(im, P(AMS), a + 0.1, t, col=NL, r=18)
        T.tag(im, tuple(P(AMS) + (0, 68)), "AMSTERDAM · VOC", bg=NL, size=26)
        T.year_card(im, W / 2, 520, "1602", "KALICI SERMAYELİ ŞİRKET", ease(prog(t, a + 0.1, a + 0.5)))
    return mp(t, [(a, 5.0, 52.4, 20), (b, 4.9, 52.4, 15)], ex)

def sc_pool(t, a, b):
    im = K.bg((24, 32, 44), (38, 46, 58))
    Q.vs_card(im, "TEK GEMİ", "ORTAK KASA", (156, 78, 62), GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="ESKİ TİCARET", rsub="KALICI SERMAYE", size=78)
    T.tag(im, (W / 2, 440), "SEFER SONU DEĞİL, SÜREKLİ SERMAYE", bg=NL, size=32)
    return im

def sc_asia(t, a, b):
    bg = K.bg((12, 22, 42), (24, 46, 78)); K.stars(bg, a=0.7, seed=102, ymax=H)
    u = ease(prog(t, a + 0.1, b - 0.1))
    im = Q.globe_img(G, 30 + 18 * u, 2, 500, W / 2, 1020, bg)
    Q.globe_route(im, VOC_R, u, 30 + 18 * u, 2, 500, W / 2, 1020, col=GOLD, w=12)
    T.tag(im, (W / 2, 420), "ASYA BAHARAT VE İPEK PAYI", bg=NL, size=34)
    return im

def sc_exchange(t, a, b):
    im, d = Q.room(wall=(224, 208, 174), floor=(124, 88, 56))
    Q.flag(im, 200, 620, "nl", s=0.95, t=t)
    Q.person(im, 310, 1410, 0.88, NL, head=None, look=1, arm=0.5)
    Q.person(im, 770, 1410, 0.88, TEAL, head=None, look=-1, arm=0.5)
    T.tag(im, (W / 2, 430), "AMSTERDAM'DA HAREKETLİ BORSA", bg=NL, size=34)
    return im

def sc_chart(t, a, b):
    im = K.bg((20, 28, 40), (32, 40, 54))
    Q.chart(im, (170, 620, 910, 1220), [0.3, 0.54, 0.44, 0.72, 0.62, 0.88], ease(prog(t, a + 0.1, b - 0.1)), col=GOLD, label="HİSSE FİYATLARI · VADELİ İŞLEMLER", ylab=("1602", "1610+"))
    return im

def sc_state(t, a, b):
    im = T.to_pil(T.sea_bg(102, top=(42, 114, 152), bot=(18, 62, 92), hz=880))
    Q.warship(im, 320, 1120, 220, flag_kind="nl", t=t)
    Q.warship(im, 720, 1180, 220, flag_kind="nl", t=t + 1)
    T.tag(im, (W / 2, 430), "TİCARİ TEKEL + ASKERİ YETKİ", bg=NL, size=34)
    return im

def sc_ledger(t, a, b):
    im = K.bg((42, 34, 28), (68, 54, 42)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((170, 620, W - 170, 1240), radius=16, fill=(242, 232, 206), outline=GOLD, width=6)
    d.text((W / 2, 740), "ŞİRKET DEFTERİ", font=T.font("serif_b", 46), fill=DARK, anchor="mm")
    for y in range(840, 1160, 70): d.line([(230, y), (850, y)], fill=(120, 98, 72), width=5)
    T.tag(im, (W / 2, 430), "DENETİM VE MUHASEBE TARTIŞMALARI", bg=TEAL, size=32)
    return im

def sc_modern(t, a, b):
    im = K.bg((18, 28, 42), (28, 44, 62))
    Q.chart(im, (170, 620, 910, 1220), [0.22, 0.36, 0.48, 0.42, 0.68, 0.85], ease(prog(t, a + 0.1, b - 0.1)), col=(56, 186, 118), label="MODERN PİYASA REFLEKSLERİ", ylab=("VOC", "BUGÜN"))
    return im

def sc_end(t, a, b):
    im = K.bg((20, 28, 42), (34, 44, 58))
    K.big_text(im, (W / 2, 510), "VOC 1602", size=116, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 650), "AMSTERDAM · PAYLAŞILAN RİSK", bg=NL, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1602), (2, sc_pool), (3, sc_asia), (4, sc_exchange),
        (5, sc_chart), (6, sc_state), (7, sc_ledger), (8, sc_modern), (9, sc_end)]
heads = {0: ("1602", "Amsterdam Borsası", "HOLLANDA"), 2: ("MODEL", "Ortak Kasa", "VOC"),
         5: ("BORSA", "Vadeli İşlem", "FİYATLAR"), 7: ("ŞEFFAFLIK", "Denetim", "DEFTER"),
         9: ("1602", "VOC", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 76), 0.1); m.bed(K.sea(dur, 102), 0.08)
    m.add(ep.s(4), K.hit(102, 200, 0.25), 0.14)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
