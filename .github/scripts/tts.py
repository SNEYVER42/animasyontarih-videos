"""tts/<ad>.json ({"name","script","text"}) -> ElevenLabs sesi + kelime zamanları.
Çıktı: aud/<ad>.mp3, aud/<ad>.json ({"name","text","words"}), render/<ad>.json ({"name","script"}).
Ses: AHMET AKYALÇIN PRO (9IVUOktoy2pc7WdsXQgd), model eleven_v4, tek take.
Önce with-timestamps denenir; olmazsa düz TTS + forced-alignment ile kelime zamanları alınır.
auto_render true ise render/<ad>.json yazılır; bu adlar /tmp/tts_new.txt dosyasına yazılır (render tetiklemek için)."""
import base64, json, os, sys, uuid, urllib.request, urllib.error

VOICE = "9IVUOktoy2pc7WdsXQgd"
MODEL = os.environ.get("TTS_MODEL", "eleven_v4")
KEY = os.environ["XI_KEY"].strip().strip('"').strip("'")
print("anahtar uzunlugu:", len(KEY), "baslangic:", KEY[:3])
API = "https://api.elevenlabs.io/v1"

def req(url, data, ctype):
    r = urllib.request.Request(url, data=data, headers={"xi-api-key": KEY, "Content-Type": ctype})
    try:
        return urllib.request.urlopen(r, timeout=600).read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} {e.read()[:400]!r}")

def chars_to_words(chars, st, en):
    words, cur, s0, e0 = [], "", None, None
    for c, a, b in zip(chars, st, en):
        if c.isspace():
            if cur: words.append({"text": cur, "start": round(s0, 3), "end": round(e0, 3), "type": "word"})
            cur, s0 = "", None
        else:
            if s0 is None: s0 = a
            cur += c; e0 = b
    if cur: words.append({"text": cur, "start": round(s0, 3), "end": round(e0, 3), "type": "word"})
    return words

def with_ts(text):
    body = json.dumps({"text": text, "model_id": MODEL}).encode()
    r = json.loads(req(f"{API}/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128", body, "application/json"))
    al = r.get("alignment") or r["normalized_alignment"]
    return base64.b64decode(r["audio_base64"]), chars_to_words(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"])

def plain_then_align(text):
    body = json.dumps({"text": text, "model_id": MODEL}).encode()
    audio = req(f"{API}/text-to-speech/{VOICE}?output_format=mp3_44100_128", body, "application/json")
    bd = uuid.uuid4().hex
    parts = [f"--{bd}\r\nContent-Disposition: form-data; name=\"text\"\r\n\r\n{text}\r\n".encode(),
             f"--{bd}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.mp3\"\r\nContent-Type: audio/mpeg\r\n\r\n".encode() + audio + b"\r\n",
             f"--{bd}--\r\n".encode()]
    r = json.loads(req(f"{API}/forced-alignment", b"".join(parts), f"multipart/form-data; boundary={bd}"))
    words = [{"text": w["text"].strip(), "start": round(w["start"], 3), "end": round(w["end"], 3), "type": "word"} for w in r["words"] if w["text"].strip()]
    return audio, words

new = []
for path in sys.argv[1:]:
    job = json.load(open(path, encoding="utf-8")); name = job["name"]
    if os.path.exists(f"aud/{name}.json"): print("var:", name); continue
    text = job["text"].strip()
    try:
        audio, words = with_ts(text); how = "with-timestamps"
    except Exception as e:
        print("with-timestamps olmadi:", e); audio, words = plain_then_align(text); how = "forced-alignment"
    os.makedirs("aud", exist_ok=True); os.makedirs("render", exist_ok=True)
    open(f"aud/{name}.mp3", "wb").write(audio)
    json.dump({"name": name, "text": text, "model": MODEL, "timing": how, "words": words}, open(f"aud/{name}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(f"ok {name}: {len(words)} kelime, {words[-1]['end']:.1f} sn ({how})")
    if job.get("auto_render"):  # sahne kodu hazırsa render'ı hemen başlat
        json.dump({"name": name, "script": job["script"]}, open(f"render/{name}.json", "w", encoding="utf-8"), ensure_ascii=False); new.append(name)
open("/tmp/tts_new.txt", "w").write("\n".join(new))
