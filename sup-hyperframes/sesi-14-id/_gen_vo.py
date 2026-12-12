"""Sesi 14 VO-ID: Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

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
    "b0_hook": "Di sesi lalu, kita udah punya server cadangan yang otomatis ngambil alih. Aman, kan? "
               "Tapi gimana kalau gardu listrik satu kota meledak? "
               "Server utama, server cadangan, load balancer, semuanya ada di gedung yang sama. "
               "Semuanya padam barengan. Cadangan kamu ikut mati.",
    "b1_gtm": "Semua load balancer yang kita bahas sejauh ini namanya LTM, local traffic manager. "
              "Dia cuma berkuasa di dalam satu gedung. "
              "Buat ngebagi trafik antar kota, bahkan antar negara, kita butuh satu lapisan lagi di atasnya. "
              "Namanya GTM, global traffic manager.",
    "b2_dns": "Cara kerjanya beda. GTM nggak ngoper request kamu, dia jawab pertanyaan DNS. "
              "Waktu kamu buka aplikasi, HP kamu nanya, alamatnya di mana? "
              "User di Jakarta dikasih alamat data center Jakarta, latensinya lima milidetik. "
              "User di Tokyo dikasih alamat Tokyo. "
              "Kalau Jakarta mati, GTM tinggal jawab pakai alamat Singapura.",
    "b3_ttl": "Tapi cara ini punya satu kelemahan besar, namanya cache. "
              "Jawaban DNS itu disimpen sementara sama provider internet. "
              "Walaupun kamu set TTL enam puluh detik, banyak provider yang nyimpen jawaban lama sampai berjam-jam. "
              "Akibatnya, trafik masih terus dikirim ke gedung yang udah mati.",
    "b4_anycast": "Solusi modernnya namanya anycast. Semua data center di seluruh dunia ngumumin satu alamat IP yang persis sama. "
                  "Router di internet yang milih jalur terdekat, otomatis, lewat protokol BGP. "
                  "Kalau satu gedung mati, pengumumannya ditarik. "
                  "Dalam hitungan detik, trafik pindah ke gedung berikutnya, tanpa nunggu cache DNS.",
    "b5_repl": "Mindahin trafik itu gampang. Yang susah itu mindahin data. "
               "Jakarta ke Tokyo itu ribuan kilometer, dan sinyal nggak bisa lebih cepet dari cahaya. "
               "Jadi selalu ada jeda replikasi database antar gedung. "
               "Kalau failover-nya mendadak, data beberapa detik terakhir bisa hilang. Er-pe-o kamu nggak lagi nol.",
    "b6_cliff": "Jadi, jangan ngerasa aman cuma karena punya dua data center. "
                "Cek lagi, jangan-jangan dua-duanya pakai jalur internet yang sama, atau replikasinya belum pernah diuji pas bencana. "
                "Sekarang, trafik global udah kebagi rapi. Tapi di dalam gedung, siapa yang ngegantiin server yang mati jam tiga pagi, sebelum ada yang sempet bangun? "
                "Kita bahas di sesi lima belas, robot yang menjaga pod tetap hidup.",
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
