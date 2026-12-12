"""Sesi 18 VO-ID: Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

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
    'b0_hook': 'Coba intip isi query di database toko online. Sembilan puluh lima persen cuma orang yang ngecek saldo, lihat katalog, atau ngecek status pesanan. Yang beneran ngubah data cuma lima persen. Tapi semuanya antre di satu server yang sama. Kenapa yang cuma baca harus nunggu di belakang yang nulis?',
    'b1_replica': 'Solusinya, pisahin jalur baca dan tulis. Satu database primary khusus nerima semua tulisan: insert, update, delete. Tiap perubahan dicatat di log, dan log itu terus dikirim ke beberapa read replica. Replica cuma ngelayanin query baca. Jadi beban baca dibagi ke tiga server, dan primary tinggal ngurus yang nulis.',
    'b2_lag': 'Tapi ada harganya. Pengirimannya asinkron. Primary nggak nunggu replica, makanya tulisan tetap cepat. Akibatnya, replica selalu sedikit ketinggalan. Biasanya cuma puluhan milidetik. Tapi kalau primary lagi dihajar tulisan berat, misalnya import data besar atau migrasi tabel, ketinggalannya bisa jadi belasan detik. Ini namanya replication lag.',
    'b3_ryow': 'Di sini jebakannya. User ganti foto profil. Tulisannya masuk ke primary, sukses. Halaman refresh, tapi request bacanya dilempar ke replica yang masih ketinggalan dua detik. Yang muncul foto lama. User ngira gagal, terus upload lagi sampai lima kali. Ini masalah read your own write. Datanya nggak hilang, cuma belum nyampe.',
    'b4_sticky': 'Cara paling umum, sticky primary. Habis user nulis, semua bacaan dari user itu diarahin ke primary dulu selama beberapa detik. Rails misalnya, default-nya dua detik. Cara yang lebih presisi, simpan posisi log tulisan terakhir, terus baru baca dari replica kalau replica-nya udah nyampe posisi itu. Replica yang lag-nya kelewatan, keluarin dari pool.',
    'b5_sync': 'Terus kenapa nggak bikin replikasinya sinkron aja? Karena di mode sinkron, tiap commit di primary harus nunggu replica bilang udah terima. Begitu replica yang ditunggu lambat, semua tulisan ikut lambat. Buat kamu yang ngetes performa, pantau replay lag waktu beban tulis lagi puncak. Kalau angkanya terus naik, replica-nya nggak bisa ngejar.',
    'b6_cliff': 'Jadi beban baca udah dibagi. Tapi gimana kalau sepuluh ribu orang nanyain hal yang sama persis dalam satu detik? Masa kita tanya database sepuluh ribu kali? Kita bahas di sesi sembilan belas, menunda pertanyaan ke database.',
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
