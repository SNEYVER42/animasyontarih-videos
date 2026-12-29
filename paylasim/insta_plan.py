"""@animasyontarih: Buffer <-> plan.csv esitle, kanali 10 planliya tamamla (gunde 1: 17:30-20:30 karisik).
MODE=probe: sema + org/kanal listesi yazdirir. MODE=dry: yapacagini yazar. MODE=live: planlar.
MODE=degistir + DEGIS="eski.mp4>yeni.mp4[,eski2>yeni2]": eski videonun planli gonderisini ayni saatte yeni videoya cevirir; eski "sırada"ya doner. Ayni ad iki tarafta (x.mp4>x.mp4): video dosyasi yenilendi, Buffer yeniden alsin.
Buffer GraphQL semasi dogrulanmadi: ilk calistirmada probe/dry bak.
Org id: BUFFER_ORG verilmezse token'in hesabindan bulunur (tek org olmali). Kanallar: instagram + tiktok (servise gore).
Tum gonderilerde AI etiketi acik (isAiGenerated)."""
import csv, io, json, os, random, re, subprocess, sys, urllib.request
from datetime import datetime, timedelta, timezone
TR = timezone(timedelta(hours=3)); MODE = os.environ.get("MODE", "dry")
TOKEN = os.environ["BUFFER_TOKEN_ANIM"]; API = os.environ.get("BUFFER_API", "https://api.buffer.com")
AYLAR = ["Oca","Şub","Mar","Nis","May","Haz","Tem","Ağu","Eyl","Eki","Kas","Ara"]
RAW = "https://raw.githubusercontent.com/SNEYVER42/animasyontarih-videos/main/final/"
def aksam(g): return g.replace(hour=17, minute=30, second=0, microsecond=0) + timedelta(minutes=random.randint(0, 175))  # 17:30-20:25 karisik (kullanici, 29.12.2026: 20:30'u gecmesin)
def uygun(d): return "17:30" <= f"{d:%H:%M}" <= "20:30"
COLS = {"instagram": 2, "tiktok": 3}  # plan.csv: başlık,dosya,animasyontarih,tiktok

def gql(q, v=None):
    r = urllib.request.Request(API, json.dumps({"query": q, "variables": v or {}}).encode(),
        {"Authorization": "Bearer " + TOKEN, "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors"): sys.exit("GQL HATA: " + json.dumps(d["errors"], ensure_ascii=False)[:1500])
    return d["data"]

def orgs():
    return gql('{account{organizations{id name}}}')["account"]["organizations"]
def channels(o):
    return gql('query($o:OrganizationId!){channels(input:{organizationId:$o}){id name service}}', {"o": o})["channels"]

if MODE == "probe":
    for t in (os.environ.get("PROBE_TYPES") or "Query AssetInput Mutation").split():
        d = gql('query($n:String!){__type(name:$n){name inputFields(includeDeprecated:true){name isDeprecated deprecationReason type{name kind ofType{name kind ofType{name}}}} fields{name args{name type{name kind ofType{name}}}}}}', {"n": t})
        if t == "Mutation": print("MUTASYON", [f["name"] for f in d["__type"]["fields"]]); continue
        print(t, json.dumps(d["__type"], ensure_ascii=False)[:6000])
    for o in orgs(): print("ORG", o["id"], o["name"], "KANALLAR", channels(o["id"]))
    sys.exit()

ORG = os.environ.get("BUFFER_ORG") or None
if not ORG:
    os_ = orgs()
    if len(os_) != 1: sys.exit(f"Birden fazla org var, BUFFER_ORG ver: {os_}")
    ORG = os_[0]["id"]
CHS = {c["service"]: c["id"] for c in channels(ORG) if c["service"] in COLS}
print("kanallar:", CHS)

def posts(ch):
    out, after = [], None
    while True:
        d = gql('query($o:OrganizationId!,$c:[ChannelId!],$a:String){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled,sent,draft,error]},sort:[{field:dueAt,direction:asc}]},first:100,after:$a){edges{node{id status dueAt text assets{source}}}pageInfo{endCursor hasNextPage}}}',
                {"o": ORG, "c": [ch], "a": after})["posts"]
        out += [e["node"] for e in d["edges"]]
        if not d["pageInfo"]["hasNextPage"]: return out
        after = d["pageInfo"]["endCursor"]

raw = open("paylasim/plan.csv", encoding="utf-8-sig").read()
FINAL = set(subprocess.check_output(["git","ls-tree","--name-only","HEAD","final/"],text=True).replace("final/","").split())
rows = list(csv.reader(raw.splitlines()))
if "tiktok" not in rows[0]: rows[0].append("tiktok")
hdr, body = rows[0], [r for r in rows[1:] if len(r) > 1]
for r in body: r += ["sırada"] * (len(hdr) - len(r))  # yeni sutun: sırada
METIN = json.load(open("paylasim/metin.json", encoding="utf-8"))  # video başına açıklama + etiket
now = datetime.now(TR); sent_n = new = 0; hata = []
def fmt(dt): return f"{dt.day} {AYLAR[dt.month-1]} {dt:%H:%M} planlı"
# kapak: ilk saniyedeki büyük yazılı kare. shortcut: "url" alanı Buffer'da 14 Nis 2027'de kalkıyor, o tarihten önce asset id'ye geç.
VID = lambda ad: {"video": {"url": RAW + ad, "metadata": {"thumbnailOffset": 700}}}
ELLE = set()  # elle paylasilan kanallar: otomatik gonderi eklenmez, ornek {"tiktok"}. 29 Aralik 2026: TikTok da otomatik (kullanici)
META = {"instagram": {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}},
        "tiktok": {"tiktok": {"isAiGenerated": True}}}
if MODE == "degistir":
    for cift in os.environ["DEGIS"].split(","):
        eski, yeni = cift.split(">"); re_, ry = ([r for r in body if r[1] == x] for x in (eski, yeni))
        if len(re_) != 1 or len(ry) != 1 or yeni not in FINAL or yeni not in METIN: sys.exit("degistir: video plan.csv/final/metin.json icinde yok")
        is_ = []
        for svc, CH in CHS.items():
            if svc in ELLE: continue
            p = [p for p in posts(CH) if p["status"] == "scheduled" and any((a.get("source") or "").rsplit("/", 1)[-1] == eski for a in p.get("assets") or [])]
            if len(p) != 1 or "planlı" not in re_[0][COLS[svc]] or (yeni != eski and ry[0][COLS[svc]] != "sırada"): sys.exit(f"degistir: {svc} icin tek planli gonderi bulunamadi ({len(p)})")
            is_.append((svc, p[0]))
        for svc, p in is_:
            gql('mutation($i:EditPostInput!){editPost(input:$i){__typename}}', {"i": {"id": p["id"], "schedulingType": "automatic", "mode": "customScheduled", "dueAt": p["dueAt"], "text": METIN[yeni] if yeni != eski else p["text"], "assets": [VID(yeni)], "metadata": META[svc]}})
            if yeni != eski: ry[0][COLS[svc]], re_[0][COLS[svc]] = re_[0][COLS[svc]], "sırada"
            print("degisti:", svc, p["dueAt"], eski, "->", yeni)
        for svc, _ in is_:  # dogrula
            assert any((a.get("source") or "").endswith(yeni) for p in posts(CHS[svc]) if p["status"] == "scheduled" for a in p.get("assets") or []), svc
    CHS = {}
if MODE == "kaldir":  # ELLE kanallarinin planli gonderilerini Buffer'dan siler, plan.csv'de siraya dondurur
    for svc in ELLE:
        for p in [p for p in posts(CHS[svc]) if p["status"] == "scheduled"]:
            gql('mutation($i:DeletePostInput!){deletePost(input:$i){__typename}}', {"i": {"id": p["id"]}}); print("silindi:", svc, p["dueAt"], [a.get("source") for a in p.get("assets") or []])
        assert not [p for p in posts(CHS[svc]) if p["status"] == "scheduled"], svc
for svc, CH in CHS.items():
    COL = COLS[svc]
    ps = posts(CH); hata += [p["id"] for p in ps if p["status"] == "error"]
    by = {}
    for p in ps:
        if p["dueAt"]: by[datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR).strftime("%Y-%m-%d %H:%M")] = p
    for r in body:  # planli -> paylasildi (Buffer'da gonderilmis ise)
        m = re.match(r"(\d+) (\w+) (\d\d:\d\d) planlı", r[COL])
        if m:
            mo = AYLAR.index(m[2]) + 1; yr = now.year + (1 if mo < now.month - 6 else 0)
            p = by.get(f"{yr}-{mo:02d}-{int(m[1]):02d} {m[3]}")
            if p and p["status"] == "sent": r[COL] = f"paylaşıldı {m[1]} {m[2]}"; sent_n += 1
            elif MODE == "kaldir" and svc in ELLE and not p: r[COL] = "sırada"
    for p in ps:  # aralik disindaki planlilari icine ceker
        if p["status"] != "scheduled" or MODE == "kaldir": continue
        e = datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR); y = aksam(e)
        if uygun(e) or y < now + timedelta(minutes=15): continue
        print(f"[{MODE}] {svc} saat {e:%Y-%m-%d %H:%M} -> {y:%H:%M}")
        if MODE != "live": continue
        s = gql('mutation($i:EditPostInput!){editPost(input:$i){__typename ... on MutationError{message}}}', {"i": {"id": p["id"], "mode": "customScheduled", "dueAt": y.isoformat()}})["editPost"]
        if s["__typename"] != "PostActionSuccess": print("UYARI Buffer reddetti:", s); continue
        p["dueAt"] = y.isoformat()
        for r in body:
            if r[COL] == fmt(e): r[COL] = fmt(y)
    sched = [datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR) for p in ps if p["status"] == "scheduled"]
    used = {(a.get('source') or '').rsplit('/', 1)[-1] for p in ps for a in (p.get('assets') or [])}  # Buffer'da zaten olan videolar
    for p in ps:  # planli gonderinin eski aciklamasini metin.json'dakiyle yeniler
        yeni = METIN.get(((p.get("assets") or [{}])[0].get("source") or "").rsplit("/", 1)[-1])
        if p["status"] != "scheduled" or not yeni or (p.get("text") or "").strip() == yeni or datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")) < now + timedelta(minutes=15): continue
        print(f"[{MODE}] {svc} metin {p['dueAt'][:16]} {yeni[:50]!r}")
        if MODE == "live":
            gql('mutation($i:EditPostInput!){editPost(input:$i){__typename ... on MutationError{message}}}', {"i": {"id": p["id"], "mode": "customScheduled", "dueAt": p["dueAt"], "text": yeni}})
    need = 0 if svc in ELLE or MODE == "kaldir" else 10 - len(sched)
    stock = [r for r in body if r[COL] == "sırada" and r[1] in FINAL and r[1] not in used]  # plan.csv sirasiyla
    dolu = {datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR).date() for p in ps if p["status"] in ("scheduled", "sent") and p["dueAt"]}  # bugun cikan da gunun hakkini doldurur
    day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    while need > 0 and stock and day < now + timedelta(days=30):
        due = aksam(day)
        if due > now + timedelta(minutes=15) and day.date() not in dolu:
            r = stock.pop(0)
            text = METIN.get(r[1]) or f"{r[0]}\n\n#tarih #tarihvideoları #animasyontarih"
            print(f"[{MODE}] {svc} {r[1]} -> {due:%Y-%m-%d %H:%M} | {text[:90]!r}")
            if MODE == "live":
                gql('mutation($i:CreatePostInput!){createPost(input:$i){__typename}}', {"i": {"channelId": CH, "schedulingType": "automatic", "mode": "customScheduled",
                    "dueAt": due.isoformat(), "text": text, "needsApproval": False, "assets": [VID(r[1])], "metadata": META[svc]}})
                r[COL] = fmt(due)
            sched.append(due); need -= 1; new += 1
        day += timedelta(days=1)
if MODE in ("live", "degistir", "kaldir") or sent_n:
    b = io.StringIO(); w = csv.writer(b, lineterminator="\n"); w.writerow(hdr); w.writerows(body)
    open("paylasim/plan.csv", "wb").write(b"\xef\xbb\xbf" + b.getvalue().encode())
print(f"yeni={new} paylasildi={sent_n} hata={hata}")
