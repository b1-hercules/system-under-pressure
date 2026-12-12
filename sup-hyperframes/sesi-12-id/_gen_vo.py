"""Sesi 12 VO-ID: Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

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
    "b0_hook": "Kamu login di server A. Sedetik kemudian kamu klik tombol bayar, dan load balancer ngirim request itu ke server B. "
               "Server B bingung, kamu siapa? Langsung dibales error empat nol satu, kamu ditendang keluar dari akunmu. "
               "Kenapa bisa gitu? Karena aplikasimu stateful. Sesi login kamu kekunci di RAM server A.",
    "b1_stateless": "Solusinya, bikin aplikasinya stateless. Server aplikasi cuma jadi otak yang ngitung logika. "
                    "Nggak ada data user yang disimpen di RAM atau disk lokal, nol. "
                    "Jadi server A, B, sama C itu kembar identik. Request ke mana aja, hasilnya sama persis. "
                    "Satu server mati? Tinggal ganti, detik itu juga.",
    "b2_redis": "Terus data sesinya disimpen di mana? Di sinilah Redis dibutuhin. "
                "Bukan cuma buat cache query, tapi jadi tempat nyimpen state bersama. "
                "Semua server baca dan nulis sesi ke satu Redis yang sama, waktunya di bawah satu milidetik. "
                "Sesi yang udah kedaluwarsa, kehapus sendiri otomatis.",
    "b3_deploy": "Karena stateless, kamu bisa matiin server A, pasang kode baru, terus nyalain lagi. "
                 "User yang lagi di tengah transaksi nggak ngerasain apa-apa. "
                 "Request berikutnya langsung dilayanin server B, pakai sesi dari Redis. "
                 "Nggak ada satu user pun yang keluar paksa. Nol downtime.",
    "b4_race": "Tapi muncul bahaya baru. User klik tombol bayar dua kali, hampir barengan. "
               "Request pertama masuk ke server A, request kedua masuk ke server B. "
               "Dua-duanya motong saldo lima puluh dolar di detik yang sama. Saldo kepotong seratus dolar. "
               "Ini namanya race condition.",
    "b5_lock": "Solusinya, distributed lock di Redis. Sebelum proses bayar, server A minta kunci dulu. "
               "Perintahnya set, tapi cuma berhasil kalau kuncinya belum ada. "
               "Server A dapet kuncinya. Server B nyoba juga, tapi ditolak, disuruh nunggu. "
               "Kuncinya juga dikasih batas sepuluh detik, jadi kalau server A crash, kuncinya lepas sendiri. "
               "Selesai bayar, kunci dihapus. Saldo cuma kepotong sekali.",
    "b6_cliff": "Jadi gini. Stateful ngiket kamu ke satu mesin. Stateless plus Redis bikin kamu bebas nambah server kapan aja. "
                "Server bisa digandain sesuka hati. "
                "Tapi gimana kalau sepuluh server kamu hijau semua, dan web kamu tetap mati total? "
                "Kita bahas di sesi tiga belas. Semua server hidup, sistem tetap mati.",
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
