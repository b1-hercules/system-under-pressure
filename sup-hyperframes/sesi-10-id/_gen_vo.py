"""Sesi 10 VO-ID: Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

Run: python _gen_vo.py          (generate missing beats + timestamps)
     python _gen_vo.py --force  (regenerate every beat)
Outputs: vo/<beat>.mp3, vo/<beat>.wav (24 kHz mono), vo/words-id.json, vo/engine.json
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
VO = os.path.join(HERE, "vo")
os.makedirs(VO, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

# Gaul script; English terms kept, short acronyms spelled the English way (CPU -> si-pi-yu).
T = {
    "b0_hook": "Bayangin ada dua satpam di pintu gedung. Satpam pertama cuma lihat nomor tiket di jaket tamu, terus langsung nyuruh masuk. "
               "Satpam kedua buka tasnya, baca surat izinnya, baru nentuin tamu itu ke ruangan mana. "
               "Dua satpam ini, itulah bedanya layer empat sama layer tujuh.",
    "b1_l4": "Di layer empat, load balancer cuma peduli dua hal: alamat ai-pi sama nomor port. "
             "Koneksinya terenkripsi? Biarin aja, nggak dibuka. Isi pesannya juga nggak dibaca sama sekali. "
             "Makanya cepet banget. Satu mesin bisa nerusin sejuta paket per detik, dengan si-pi-yu yang kecil banget. "
             "Database, Redis, game server, semuanya bisa lewat sini.",
    "b2_l7": "Beda cerita di layer tujuh. Di sini load balancer megang sertifikatnya sendiri. "
             "Enkripsi dari user dibuka di depan, namanya ti-el-es termination. "
             "Habis itu dia bisa baca semuanya: method GET atau POST, header, cookie, sampai path-nya. "
             "Bonusnya, server backend nggak perlu capek ngurusin enkripsi lagi.",
    "b3_path": "Karena ngerti isi request, layer tujuh bisa routing yang pinter. "
               "Request ke path checkout dilempar ke server payment. Request gambar ke server storage. "
               "Koneksi websocket ke server khusus websocket. "
               "Satu domain, tapi di belakangnya banyak microservice.",
    "b4_sticky": "Terus ada kasus begini. Aplikasi lama nyimpen data login user di memori server A. "
                 "Kalau request berikutnya nyasar ke server B, user-nya dianggap belum login. "
                 "Solusi cepetnya, sticky session. Load balancer nempelin cookie, "
                 "jadi user yang sama selalu dibalikin ke server yang sama.",
    "b5_trap": "Kedengerannya nyelamatin, tapi ini jebakan jangka panjang. "
               "Kalau server A crash atau di-restart, semua user yang nempel di sana langsung keluar paksa dari akunnya. "
               "Beberapa user berat numpuk di A, si-pi-yu-nya seratus persen, sementara B cuma lima persen. "
               "Dan server A nggak bisa dimatiin dengan aman, karena masih ada user yang lengket. "
               "Solusi aslinya, bikin aplikasinya stateless. Kita bahas di sesi dua belas.",
    "b6_cliff": "Jadi gini. Layer empat buat kecepatan murni: database, game, jutaan koneksi. "
                "Layer tujuh buat web dan microservice: path routing sama ti-el-es offload. "
                "Di dunia nyata, dua-duanya biasanya dipakai bareng. "
                "Tapi gimana kalau ada user dengan koneksi lemot yang nyedot worker backend kamu? "
                "Jawabannya di sesi sebelas, satu pintu untuk semua.",
}

ENGINE = {"engine": "Sonna Labs", "ttsModel": "eleven-multilingual-v2", "voice": "RWiGLY9uXI70QL540WNd",
          "voice_name": "Putra", "stability": 0.5, "similarity_boost": 0.75, "style_exaggeration": 0.3,
          "speed": 1.0}


def load_key():
    cfg = {}
    for line in open("D:/SYSTEM-UNDER-PRESSURE/SONNA-LABS.txt", encoding="utf-8"):
        if "=" in line:
            k, v = line.split("=", 1)
            cfg[k.strip()] = v.strip()
    key = cfg.get("SONNA_API_KEY") or next(v for v in cfg.values() if v.startswith("sona_"))
    return key, cfg.get("VOICE_ID", ENGINE["voice"])


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout
    return float(out)


def synth(key, voice, text, mp3):
    body = json.dumps({"text": text, "voice": voice, "ttsModel": ENGINE["ttsModel"],
                       "stability": ENGINE["stability"], "similarity_boost": ENGINE["similarity_boost"],
                       "style_exaggeration": ENGINE["style_exaggeration"], "speed": ENGINE["speed"]}).encode()
    req = urllib.request.Request("https://api.sonnalabs.app/api/v1/tts/synthesize", data=body,
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                                          "User-Agent": UA})
    for attempt in range(4):
        try:
            d = json.loads(urllib.request.urlopen(req, timeout=180).read())
            break
        except urllib.error.HTTPError as e:      # 409 = concurrent request, 429 = rate limit
            if e.code in (409, 429) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    data = urllib.request.urlopen(urllib.request.Request(d["url"], headers={"User-Agent": UA}), timeout=120).read()
    open(mp3, "wb").write(data)
    return d.get("remainingCredits")


def main():
    force = "--force" in sys.argv
    json.dump(T, open(os.path.join(VO, "script-id.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(ENGINE, open(os.path.join(VO, "engine.json"), "w", encoding="utf-8"), indent=1)
    key, voice = load_key()
    for n, text in T.items():
        mp3, wav = os.path.join(VO, f"{n}.mp3"), os.path.join(VO, f"{n}.wav")
        if os.path.exists(wav) and not force:
            continue
        left = synth(key, voice, text, mp3)        # one request at a time (API rejects concurrency)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-ar", "24000", "-ac", "1", wav], check=True)
        print(f"{n}: {dur(wav):.2f}s, {len(text.split())} words, credits left {left}", flush=True)

    import whisper
    m = whisper.load_model("small")
    WP = os.path.join(VO, "words-id.json")
    W = json.load(open(WP, encoding="utf-8")) if os.path.exists(WP) else {}
    for n in T:
        if n in W and not force:      # resume: keep timestamps of beats that were not regenerated
            continue
        wav = os.path.join(VO, f"{n}.wav")
        r = m.transcribe(wav, language="id", fp16=False, word_timestamps=True)
        W[n] = {"dur": round(dur(wav), 2),
                "words": [(round(w["start"], 2), w["word"].strip()) for s in r["segments"] for w in s["words"]]}
        json.dump(W, open(WP, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{n} {W[n]['dur']}s | {r['text'].strip()}", flush=True)
    print("TOTAL with pads", round(sum(W[n]["dur"] + 1 for n in W), 1))


if __name__ == "__main__":
    main()
