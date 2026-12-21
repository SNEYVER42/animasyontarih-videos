"""1848 Avrupa Devrimleri ve Telgraf — Countryball (fr, at, de), zincirleme protesto, telgraf hızı."""
import math
from PIL import Image, ImageDraw
import tarih as T, kit as K, kit2 as Q
from tarih import W, H, ease, prog

ep = K.Ep("s108_1848_devrimleri")
FR, AT, DE, GOLD, RED = (32, 68, 162), (196, 38, 42), (48, 48, 52), (222, 180, 68), (186, 44, 42)
PAR, VIE, BER = (2.35, 48.86), (16.37, 48.21), (13.4, 52.52)
MAP = T.color_map(-14, 34, 24, 74, 30, seed=108, kx=0.72)

def mp(t, keys, ex):
    cam = T.lerp_cam(MAP, keys, t); im = T.to_pil(cam.render()); ex(im, cam.p, t); return im

def sc_hook(t, a, b):
    im = K.bg((38, 28, 28), (68, 38, 34))
    Q.cball(im, 280, 1020, 110, "fr", look=0.4, t=t)
    Q.cball(im, 540, 1020, 110, "at", look=0.0, t=t + 1)
    Q.cball(im, 800, 1020, 110, "de", look=-0.4, t=t + 2)
    T.tag(im, (W / 2, 430), "PARİS HABERİ AVRUPA'YI TUTUŞTURDU", bg=RED, size=32)
    return im

def sc_1848(t, a, b):
    im = K.bg((24, 28, 36), (48, 34, 34))
    T.year_card(im, W / 2, 560, "1848", "AÇLIK · İŞSİZLİK · SANSÜR", ease(prog(t, a + 0.1, a + 0.45)))
    for i, nm in enumerate(("AÇLIK", "İŞSİZLİK", "SANSÜR")):
        T.tag(im, (220 + i * 320, 960), nm, bg=RED, size=30)
    return im

def sc_spread(t, a, b):
    def ex(im, P, t):
        u = ease(prog(t, a + 0.1, b - 0.1))
        T.arrow(im, [P(PAR), P(VIE)], u, col=RED, w=20)
        T.arrow(im, [P(PAR), P(BER)], u, col=GOLD, w=20)
        for pt, nm in ((PAR, "PARİS"), (VIE, "VİYANA"), (BER, "BERLİN")):
            Q.marker(im, P(pt), a + 0.1, t, col=RED, r=14)
            T.tag(im, tuple(P(pt) + (0, -56)), nm, bg=RED, size=22)
        T.tag(im, (W / 2, 430), "ZİNCİRLEME PROTESTO DALGASI", bg=RED, size=34)
    return mp(t, [(a, 8, 50, 34), (b, 9, 50, 30)], ex)

def sc_demands(t, a, b):
    im = K.bg((24, 34, 48), (16, 22, 34))
    Q.cball(im, 540, 1180, 128, "fr", look=0.0, t=t)
    Q.bubble(im, (W / 2, 680), "ANAYASA VE BASIN ÖZGÜRLÜĞÜ", ease(prog(t, a + 0.1, a + 0.45)), w=780, size=38)
    T.tag(im, (W / 2, 430), "ÖĞRENCİ · İŞÇİ · LİBERAL TALEPLERİ", bg=FR, size=30)
    return im

def sc_telegraph(t, a, b):
    im = K.bg((20, 28, 42), (32, 42, 58))
    Q.vs_card(im, "ULAK", "TELGRAF", (146, 92, 56), GOLD, a=ease(prog(t, a + 0.1, a + 0.45)), y=860, lsub="GÜNLER SÜREN HABER", rsub="ANINDA İLETİM", size=92)
    T.tag(im, (W / 2, 430), "TELGRAF KRİZİ HIZLA TAŞIDI", bg=GOLD, size=34)
    return im

def sc_reform(t, a, b):
    im, d = Q.room(wall=(224, 208, 174), floor=(118, 86, 54))
    Q.cball(im, 320, 1160, 118, "at", look=0.5, t=t)
    Q.cball(im, 760, 1160, 118, "de", look=-0.5, t=t + 1)
    T.tag(im, (W / 2, 430), "SARAYLAR MECLİS VE REFORM ONAYLADI", bg=FR, size=30)
    return im

def sc_split(t, a, b):
    im = K.bg((34, 26, 30), (54, 34, 38)); d = ImageDraw.Draw(im)
    Q.cball(im, 280, 980, 112, "de", look=0.5, t=t)
    Q.cball(im, 800, 980, 112, "at", look=-0.5, t=t + 1)
    d.line([(W / 2, 740), (W / 2, 1220)], fill=RED, width=16)
    T.tag(im, (W / 2, 430), "MİLLİYETÇİ TALEPLER CEPHEYİ BÖLDÜ", bg=RED, size=32)
    return im

def sc_crush(t, a, b):
    im = K.bg((36, 32, 34), (58, 42, 40))
    T.army(im, (540, 1240), AT, GOLD, n=(5, 3), s=2.2, hat="shako", t=t)
    T.tag(im, (W / 2, 430), "ORDULAR DEVRİMLERİN ÇOĞUNU BASTIRDI", bg=RED, size=30)
    return im

def sc_legacy(t, a, b):
    im = K.bg((20, 30, 44), (32, 44, 62))
    Q.chart(im, (170, 620, 910, 1220), [0.22, 0.36, 0.56, 0.72, 0.88], ease(prog(t, a + 0.1, b - 0.1)), col=GOLD, label="SİYASAL KATILIM VE SERFLİK SONU", ylab=("1848", "SONRASI"))
    return im

def sc_end(t, a, b):
    im = K.bg((24, 28, 38), (48, 34, 34))
    K.big_text(im, (W / 2, 510), "1848", size=144, a=ease(prog(t, a + 0.1, a + 0.45)))
    T.tag(im, (W / 2, 660), "AVRUPA'NIN ESKİ DÜZENİ DEĞİŞTİ", bg=RED, size=34, a=ease(prog(t, a + 0.3, a + 0.7)))
    return im

cuts = [(0, sc_hook), (1, sc_1848), (2, sc_spread), (3, sc_demands), (4, sc_telegraph),
        (5, sc_reform), (6, sc_split), (7, sc_crush), (8, sc_legacy), (9, sc_end)]
heads = {0: ("1848", "Avrupa Devrimleri", "HALKLAR"), 2: ("YAYILIM", "Paris · Viyana · Berlin", "AVRUPA"),
         4: ("TEKNOLOJİ", "Telgraf Etkisi", "HABER"), 6: ("BÖLÜNME", "Milliyetçi Kriz", "CEPHE"),
         9: ("1848", "Halkların Baharı", "")}

def audio(dur):
    m = K.Mix(dur); m.bed(K.drone(dur, 64), 0.1); m.bed(K.wind(dur, 108, fc=480), 0.1)
    m.add(ep.s(7), K.boom(0.8, 108, 52), 0.2)
    return m.out()

if __name__ == "__main__": K.run(ep, cuts, heads, audio)
