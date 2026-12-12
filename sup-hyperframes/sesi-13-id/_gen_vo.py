"""Sesi 13 VO-ID: Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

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
    "b0_hook": "Kamu punya sepuluh web server yang kenceng banget. Semuanya hijau, si-pi-yu cuma lima persen. "
               "Tapi jutaan user ngeluh, web kamu mati total. Kok bisa? "
               "Karena di depan sepuluh server itu, ada satu perangkat yang nggak punya kembaran. "
               "Dia mati, semuanya ikut putus. Namanya single point of failure.",
    "b1_ha": "Prinsip high availability itu simpel. Nggak boleh ada satu pun komponen penting yang berdiri sendirian. "
             "Kabel, switch, load balancer, sampai database, semuanya wajib punya pasangan. "
             "Dua jalur masuk, dua load balancer, dan semuanya saling nyambung silang. "
             "Satu putus, jalur satunya langsung ambil alih.",
    "b2_mode": "Ada dua cara masangnya. Yang pertama active passive. Satu server kerja penuh, satunya cuma siaga, ngecek detak jantung temennya. "
               "Simpel, tapi setengah kapasitas kamu nganggur. "
               "Yang kedua active active. Dua-duanya kerja bareng, masing-masing lima puluh persen. "
               "Lebih efisien, tapi kalau satu tumbang, yang sisa harus kuat nanggung seratus persen.",
    "b3_split": "Tapi ada musuh yang paling berbahaya, namanya split brain. "
                "Kabel komunikasi antara dua server putus. Masing-masing ngira temennya udah mati. "
                "Akhirnya dua-duanya ngaku jadi master, dan dua-duanya nulis data yang beda ke database. "
                "Hasilnya, data kamu rusak, dan susah banget dibenerin.",
    "b4_quorum": "Makanya, jangan pernah bikin cluster isi dua node. Pakai angka ganjil, tiga, lima, atau tujuh. "
                 "Keputusan baru sah kalau disetujui suara mayoritas, namanya quorum. "
                 "Kalau jaringan kebelah, kubu yang isinya dua node menang dan tetap jalan. "
                 "Kubu yang cuma satu node otomatis mundur, berhenti nulis data.",
    "b5_rto": "Terus, gimana ngukurnya? Ada dua angka. Berapa lama sistem boleh mati, itu er-te-o. "
              "Berapa banyak data yang boleh hilang, itu er-pe-o. "
              "Sistem yang beneran tahan banting nargetin er-te-o beberapa detik, dan er-pe-o nol, nggak ada transaksi yang hilang.",
    "b6_cliff": "Tapi inget, arsitektur di atas kertas itu cuma janji. Failover yang nggak pernah diuji, hampir pasti gagal pas bencana beneran dateng. "
                "Matiin server utamanya dengan sengaja, terus ukur berapa detik cadangannya ngambil alih. "
                "Nah, satu gedung sekarang udah aman. Tapi gimana kalau gedung data center-nya yang mati total? "
                "Kita bahas di sesi empat belas, ketika satu gedung tidak cukup.",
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
