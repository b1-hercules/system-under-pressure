"""Sesi 04 VO-ID: Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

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

# Gaul script; English terms kept, short acronyms spelled the English way (TPS -> ti-pi-es).
T = {
    "b0_mystery": "Bayangin kamu lagi load test. Virtual user-nya kamu naikin dari lima ratus jadi seribu. "
                  "Harapannya, transaksi yang selesai per detik ikut naik dua kali lipat. "
                  "Tapi angka ti-pi-es di layar... nggak gerak sama sekali. "
                  "Kok bisa? Usernya nambah, tapi transaksi yang selesai nggak nambah?",
    "b1_triangle": "Ini karena ada tiga angka yang saling ngiket. "
                   "Throughput, jumlah transaksi yang selesai per detik. "
                   "Concurrency, berapa user yang lagi ada di dalam sistem. "
                   "Dan response time, berapa lama satu transaksi selesai. "
                   "Rumusnya, concurrency sama dengan throughput, dikali response time ditambah think time. "
                   "Satu angka berubah, dua angka lainnya ikut geser.",
    "b2_phases": "Makanya tiap load test pasti lewat tiga fase. "
                 "Pertama, fase linear. User nambah, ti-pi-es ikut naik. "
                 "Kedua, fase nii. Ti-pi-es udah mentok dan grafiknya datar. "
                 "User tambahan cuma bikin antrean makin panjang. "
                 "Ketiga, fase buckle. Sistemnya kewalahan, ti-pi-es malah anjlok, dan response time meroket.",
    "b3_myth": "Jebakan yang paling sering, nganggep satu virtual user sama dengan satu ti-pi-es. "
               "Misalnya response time aplikasimu dua detik. "
               "Lima ratus virtual user tanpa jeda, cuma ngasilin dua ratus lima puluh ti-pi-es. "
               "Lima ratus dibagi dua. "
               "Kalau response time sama think time nggak diitung, angka load test kamu bohong.",
    "b4_claim": "Terus, jangan langsung percaya kalimat, aplikasi kita kuat nahan sepuluh ribu user. "
                "Kalimat ini ambigu banget. "
                "Sepuluh ribu user yang lagi santai baca artikel, dengan jeda tiga puluh detik, "
                "cuma butuh sekitar tiga ratus tiga puluh ti-pi-es. "
                "Tapi kalau sepuluh ribu user itu klik checkout di detik yang sama... "
                "butuhnya sepuluh ribu ti-pi-es. Tiga puluh kali lipat. "
                "Jadi, selalu minta ketiga angkanya.",
    "b5_buckle": "Makanya, stress test itu sengaja dorong sistem lewat nii point, sampai ketemu titik patahnya. "
                 "Itu namanya buckle point. "
                 "Dari angka itu, tim ops tahu kapan rate limiter harus nyala. "
                 "Mending nolak user baru dengan cepat, daripada semua sistem tumbang barengan.",
    "b6_cliff": "Tapi pas sistemnya patah di buckle point... sebenarnya apa yang habis di dalam server? "
                "Si-pi-yu-nya? Memorinya? "
                "Atau ada laci rahasia di dalam o-es yang kosong tanpa kamu sadari? "
                "Jawabannya ada di sesi lima. Yang Sebenarnya Habis.",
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
    W = {}
    for n in T:
        wav = os.path.join(VO, f"{n}.wav")
        r = m.transcribe(wav, language="id", fp16=False, word_timestamps=True)
        W[n] = {"dur": round(dur(wav), 2),
                "words": [(round(w["start"], 2), w["word"].strip()) for s in r["segments"] for w in s["words"]]}
        json.dump(W, open(os.path.join(VO, "words-id.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{n} {W[n]['dur']}s | {r['text'].strip()}", flush=True)
    print("TOTAL with pads", round(sum(W[n]["dur"] + 1 for n in W), 1))


if __name__ == "__main__":
    main()
