"""Seslendirmeyi Whisper ile yazıya çevirip metinle karşılaştırır: eksik, fazla, yanlış kelime (vurgu ve ton denetlenmez).
parca P N OUT ad...: listenin P. dilimini denetler | birlestir DIZIN: parçaları paylasim/ses_kontrol.json + .md yapar | test
Yazım farkı sayılan benzer sözler elenir; kalan her fark ayrı bir ikinci dinlemeyle doğrulanır."""
import difflib, glob, json, os, re, subprocess, sys, time, unicodedata

BIR = "sıfır bir iki üç dört beş altı yedi sekiz dokuz".split(); ON = " on yirmi otuz kırk elli altmış yetmiş seksen doksan".split(" ")
SIRA = "sıfırıncı birinci ikinci üçüncü dördüncü beşinci altıncı yedinci sekizinci dokuzuncu".split()
ONSIRA = " onuncu yirminci otuzuncu kırkıncı ellinci altmışıncı yetmişinci sekseninci doksanıncı".split(" ")
def sayi(n):
    if n < 10: return BIR[n]
    if n < 100: return (ON[n // 10] + (" " + BIR[n % 10] if n % 10 else "")).strip()
    for b, ad in ((10**9, "milyar"), (10**6, "milyon"), (1000, "bin"), (100, "yüz")):
        if n >= b: return ((("" if n // b == 1 and b in (100, 1000) else sayi(n // b) + " ") + ad) + (" " + sayi(n % b) if n % b else ""))
def sira(n): return ONSIRA[n // 10] if n % 10 == 0 and n else ((ON[n // 10] + " ") if n > 9 else "") + SIRA[n % 10]
ROMA = {r: i for i, r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split(), 1)}
KISA = {"M.Ö.": "milattan önce", "MÖ": "milattan önce", "M.S.": "milattan sonra", "MS": "milattan sonra", "Dr.": "doktor", "ABD": "amerika birleşik devletleri"}
def sade(c): return c if c in "çğıöşüÇĞİÖŞÜâîûÂÎÛ" else unicodedata.normalize("NFKD", c)[0]  # ó, ż, ä -> o, z, a
def kelimeler(s):
    s = "".join(map(sade, s)); s = re.sub(r"\[[^\]]*\]", " ", s); s = re.sub(r"(?<!\w)(M\.Ö\.|MÖ|M\.S\.|MS|Dr\.|ABD)(?!\w)", lambda m: KISA[m[1]], s); s = re.sub(r"\b([IVX]+)\.", lambda m: " " + sira(ROMA[m[1]]) + " " if m[1] in ROMA else m[0], s)
    s = re.sub(r"(?<=\d)[.](?=\d{3}\b)", "", s); s = re.sub(r"%\s*(?=\d)", "yüzde ", s); s = re.sub(r"(\d+),(\d+)", r"\1 virgül \2", s)
    s = re.sub(r"\b(\d{1,2})\.(?=\s+\w|\s*$)", lambda m: sira(int(m[1])), s); s = re.sub(r"\d+", lambda m: sayi(int(m[0])), s)
    s = s.replace("İ", "i").replace("I", "ı").lower().translate(str.maketrans("âîû", "aiu")); s = re.sub(r"['’`´]", "", s)
    return re.findall(r"[a-zçğıöşü]+", s)
SES = str.maketrans("dbcgqwx", "tpçkkvk"); KOK = {sira(i): sayi(i) for i in range(1, 32)} | {SIRA[i]: BIR[i] for i in range(1, 10)} | {"buçukta": "otuzda", "buçuk": "otuz"}
es = lambda m: "".join(KOK.get(x, x) for x in m.split()).translate(SES)  # duyuluşu aynı olanlar: art/ard, on dördüncü/14, buçuk/otuz
benzer = lambda a, b: difflib.SequenceMatcher(None, es(a), es(b), autojunk=False).ratio()
def farklar(met, duy):  # duy: [(kelime, sn)]
    dk = [x for x, _ in duy]; out = []
    for t, a, b, c, e in difflib.SequenceMatcher(None, met, dk, autojunk=False).get_opcodes():
        if t == "equal": continue
        m, d = " ".join(met[a:b]), " ".join(dk[c:e])
        if (m and d and benzer(m, d) >= .7) or (not d and len(m) < 3) or (not m and len(d) < 4): continue
        out.append({"sn": round(duy[min(c, len(duy) - 1)][1], 1) if duy else 0, "metin": " ".join(met[a:b]), "duyulan": " ".join(dk[c:e]), "baglam": " ".join(met[max(0, a - 4):b + 4])})
    return out
def gecer(soz, metin):  # soz, metnin içinde (yazım farkıyla) geçiyor mu
    s, k = soz.split(), metin
    return any(benzer(" ".join(s), " ".join(k[i:i + n])) >= .75 for n in (len(s) - 1, len(s), len(s) + 1) if n > 0 for i in range(max(1, len(k) - n + 1)))

def ozel(soz, metin):  # cümle içinde büyük harfle yazılmış ad mı (Whisper adları sık yanlış yazar)
    ad = {k for m in re.finditer(r"(?<=[\w,;'’] )[A-ZÇĞİÖŞÜ][\w'’]+", "".join(map(sade, metin))) for k in kelimeler(m[0])}
    return any(x in ad for x in soz.split())

def parca(p, n, out, adlar):
    import numpy as np
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8"); son = {}
    def yaz(pcm, **k):
        par = []
        for s in m.transcribe(pcm, language="tr", word_timestamps=True, condition_on_previous_text=False, **k)[0]:
            for w in s.words:  # "10" + ".000" gibi bölünen sözler birleşir
                if par and not w.word.startswith(" "): par[-1][0] += w.word
                else: par.append([w.word, w.start])
        return [(x, t) for w, t in par for x in kelimeler(w)]
    for ad in adlar[p::n]:
        t0 = time.time(); met = kelimeler((ham_metin := json.load(open(f"aud/{ad}.json", encoding="utf-8"))["text"]))
        pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"aud/{ad}.mp3", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
        ham = farklar(met, yaz(pcm, beam_size=5)); kalan = []
        for f in ham:
            i = max(0, int((f["sn"] - 3) * 16000)); ik = [x for x, _ in yaz(pcm[i:i + 16000 * (7 + len(f["metin"].split()) // 2)], beam_size=8)]
            if (gecer(f["metin"], ik) if f["metin"] else not gecer(f["duyulan"], ik)): continue
            kalan.append({**f, "ikinci": " ".join(ik), "ozel": bool(f["metin"]) and ozel(f["metin"], ham_metin)})
        son[ad] = {"tarih": time.strftime("%Y-%m-%d"), "kelime": len(met), "fark": kalan}
        print(ad, f"{time.time() - t0:.0f} sn", "ham", len(ham), "kalan", [(f["sn"], f["metin"], f["duyulan"]) for f in kalan], flush=True)
    json.dump(son, open(out, "w", encoding="utf-8"), ensure_ascii=False)

def birlestir(d):
    J = "paylasim/ses_kontrol.json"; hep = json.load(open(J, encoding="utf-8")) if os.path.exists(J) else {}
    for f in glob.glob(f"{d}/**/*.json", recursive=True): hep.update(json.load(open(f, encoding="utf-8")))
    hep = dict(sorted(hep.items(), key=lambda x: (int((re.match(r"s(\d+)", x[0]) or [0, 9999])[1]), x[0]))); json.dump(hep, open(J, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    B = "| Ses | Saniye | Metinde | Duyulan | Cümle |\n|---|---|---|---|---|"; tab = lambda o: "\n".join([B] + [f"| [{a}](../aud/{a}.mp3) | {f['sn']} | {f['metin'] or '—'} | {f['duyulan'] or '—'} | {f['baglam']} |" for a, v in hep.items() for f in v["fark"] if bool(f.get("ozel")) == o])
    n = len({a for a, v in hep.items() for f in v["fark"] if not f.get("ozel")}); md = f"# Ses kontrolü\n\n{len(hep)} ses denetlendi, {n} tanesinde dinlenecek yer var. Yalnız kelimeler denetlenir; vurgu ve ton denetlenmez. Yanlış uyarı çıkabilir, karar kulakla verilir.\n\n## Dinle\n\n{tab(False)}\n\n## Özel adlar (çoğu yalnız yazım farkı)\n\n{tab(True)}\n"
    open("paylasim/ses_kontrol.md", "w", encoding="utf-8").write(md); print(len(hep), "ses,", n, "dinlenecek")

def test():
    assert kelimeler("1538'de Papa") == "bin beş yüz otuz sekizde papa".split(); assert kelimeler("10.000 asker, %50") == "on bin asker yüzde elli".split()
    assert kelimeler("II. Abdülhamid 14. yüzyıl") == "ikinci abdülhamid on dördüncü yüzyıl".split(); assert kelimeler("20. yüzyıl") == ["yirminci", "yüzyıl"]
    assert kelimeler("MÖ 53, Dr. Różycki") == "milattan önce elli üç doktor rozycki".split() and kelimeler("14.") == ["on", "dördüncü"]
    assert farklar(kelimeler("Amerika Birleşik Devletleri'ne sattı"), [(x, 0) for x in kelimeler("ABD'ye sattı")]) == []
    assert ozel("sevilla", "külçeler Sevilla üzerinden") and not ozel("kürekti", "Kazandıran, kürekti.")
    assert farklar("on dördüncü louis ard arda".split(), [(x, 0) for x in "on dört louis art arda".split()]) == []
    m = kelimeler("Osmanlı kadırgaları kürekle yaklaştı ve kazandı"); z = lambda s: [(x, i) for i, x in enumerate(kelimeler(s))]
    assert farklar(m, z("Osmanlı kadirgaları kürekle yaklaştı ve kazandı")) == []  # yazım farkı
    assert farklar(m, z("Osmanlı kadırgaları yaklaştı ve kazandı"))[0]["metin"] == "kürekle"; assert farklar(m, z("Osmanlı kadırgaları kürekle uzaklaşıp gitti ve kazandı"))
    assert gecer("kürekle", ["kadırgaları", "kurekle"]) and not gecer("kürekle", ["yaklaştı", "ve"]); print("test tamam")

if __name__ == "__main__":
    a = sys.argv
    {"parca": lambda: parca(int(a[2]), int(a[3]), a[4], a[5:]), "birlestir": lambda: birlestir(a[2]), "test": test}[a[1]]()
