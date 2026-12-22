"""GitHub Actions'ta bir render işini çalıştırır.
render/<ad>.json: {"name": "s43_nusret", "script": "ep_nusret.py", "audio_url": "...", "words": [...], "sheet": [1, 5.5, ...] (opsiyonel), "res": "1440x2560" (opsiyonel)}
sheet varsa: yalnız previews/<ad>_sheet.jpg (kontak sayfası) üretir.
yoksa: sessiz+fon sesli video -> narr_s/<ad>.mp4, seslendirme indirilir ve karıştırılır -> final/<ad>.mp4 (+ otomatik previews/<ad>_sheet.jpg ve ffprobe/volumedetect)."""
import json, os, subprocess, sys
job_path = sys.argv[1]; job = json.load(open(job_path))
name, script = job["name"], job["script"]
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
wj = f"/tmp/{name}_words.json"; json.dump(job.get("words", []), open(wj, "w"), ensure_ascii=False)
def run(*a): print("+", " ".join(a), flush=True); subprocess.run(a, check=True)
if job.get("sheet"):
    out = os.path.join(root, "previews", f"{name}_sheet.jpg")
    run("python3", os.path.join(here, script), wj, out, "--still", ",".join(str(x) for x in job["sheet"]))
    sys.exit()
silent = f"/tmp/{name}.mp4"
run("python3", os.path.join(here, script), wj, silent)
os.makedirs(os.path.join(root, "narr_s"), exist_ok=True); os.makedirs(os.path.join(root, "final"), exist_ok=True)
run("cp", silent, os.path.join(root, "narr_s", f"{name}.mp4"))
loc = os.path.join(root, "aud", f"{name}.mp3")
if os.path.exists(loc): run("cp", loc, "/tmp/a.mp3")
else: run("curl", "-sfL", "-o", "/tmp/a.mp3", job["audio_url"])
def alinti_sesi(yol, words, kat):
    """Tırnak içindeki sözleri farklı bir karakter sesine çevirir (perde kaydırma, süre aynı)."""
    import numpy as np
    ff = lambda arg, veri=None: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *arg, "-f", "s16le", "-ac", "1", "-ar", "44100", "-"], input=veri, capture_output=True, check=True).stdout, np.int16).astype(np.float32)
    x = ff(["-i", yol]).copy(); ac = None; n = 0
    for w in words:
        c = sum(w["text"].count(q) for q in '"“”')
        if ac is None and c: ac = w["start"]; c -= 1
        if ac is not None and c:
            i, j = max(0, int((ac - .04) * 44100)), min(len(x), int((w["end"] + .08) * 44100)); q = x[i:j]
            y = ff(["-f", "s16le", "-ac", "1", "-ar", "44100", "-i", "-", "-af", f"asetrate={int(44100 * kat)},aresample=44100,atempo={1 / kat:.5f},highpass=f=140"], q.astype(np.int16).tobytes()); y = np.pad(y, (0, max(0, len(q) - len(y))))[:len(q)]
            k = np.clip(np.minimum(np.arange(len(q)), len(q) - np.arange(len(q))) / 900, 0, 1); x[i:j] = q * (1 - k) + y * k; ac = None; n += 1
    assert ac is None, "kapanmayan tırnak"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ac", "1", "-ar", "44100", "-i", "-", "-b:a", "192k", yol], input=np.clip(x, -32000, 32000).astype(np.int16).tobytes(), check=True); print("alinti:", n, flush=True)
if job.get("alinti"): alinti_sesi("/tmp/a.mp3", json.load(open(os.path.join(root, "aud", f"{name}.json")))["words"], job["alinti"])
res = job.get("res")
vcodec = ["-vf", f"scale={res.replace('x', ':')}:flags=lanczos", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p"] if res else ["-c:v", "copy"]
final_mp4 = os.path.join(root, "final", f"{name}.mp4")
# fon x0,10 + anlatım konuşurken fon kısılır (sidechain), sonra loudnorm
run("ffmpeg", "-y", "-v", "error", "-i", silent, "-i", "/tmp/a.mp3", "-filter_complex",
    "[1:a]adelay=150:all=1,asplit=2[v][sc];[0:a]volume=0.10[b0];[b0][sc]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[b];[v][b]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[a]",
    "-map", "0:v", "-map", "[a]", *vcodec, "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-shortest", "-movflags", "+faststart",
    final_mp4)

# Otomatik kontak sayfası (10 eşit örnek kare)
aj = os.path.join(root, "aud", f"{name}.json")
dur = float(json.load(open(aj))["words"][-1]["end"] + 0.8) if os.path.exists(aj) else 40.0
ts = [round(0.6 + (dur - 1.2) * i / 9, 2) for i in range(10)]
sheet = os.path.join(root, "previews", f"{name}_sheet.jpg")
run("python3", os.path.join(here, script), wj, sheet, "--still", ",".join(str(x) for x in ts))

# ffprobe ve volumedetect doğrulama çıktısı
print("=== CHECK", name, flush=True)
run("ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,codec_name,r_frame_rate", "-show_entries", "format=duration", "-of", "compact", final_mp4)
r = subprocess.run(["ffmpeg", "-v", "info", "-i", final_mp4, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
for ln in r.stderr.splitlines():
    if "mean_volume" in ln or "max_volume" in ln: print(ln.strip(), flush=True)
