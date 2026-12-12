"""Sesi 21 VO-ID (CQRS, materialized view, projection lag): Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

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
    'b0_hook': 'Nyatat satu transaksi baru cuma butuh satu milidetik. Tapi waktu John buka halaman riwayat transaksinya, database harus nge-join delapan tabel, dan halamannya baru muncul setelah empat ratus lima puluh milidetik. Bentuk data yang paling cepat buat nulis ternyata paling lambat buat dibaca.',
    'b1_cqrs': 'Solusinya si-kyu-ar-es, Komen Query Responsibility Segregation. Komen itu perintah yang ngubah data, misalnya transfer uang. Query cuma baca, nggak ngubah apa-apa. Komen disimpan di write model yang dinormalisasi, supaya datanya nggak dobel. Query baca dari read model, dokumen datar yang udah siap tampil tanpa join.',
    'b2_proj': 'Dua model ini disambung lewat projection. Tiap kali write model nyimpen transaksi, dia ngirim event ke message bus. Projector ngambil event itu, nyusun satu dokumen jei-son buat halaman riwayat, lalu nyimpen ke read model, misalnya Elasticsearch. Halamannya cukup baca satu dokumen. Empat ratus lima puluh milidetik jadi tiga milidetik.',
    'b3_matview': 'Bentuk paling sederhananya nggak butuh database kedua. Postgres punya materialized view. Hasil query yang berat disimpan jadi tabel beneran, lalu di-refresh berkala. Pakai refresh concurrently, yang lagi baca nggak ikut keblok. Tapi kalau refresh-nya tiap lima menit, data yang tampil bisa telat sampai lima menit.',
    'b4_lag': 'Harga yang dibayar namanya eventual consistency. Read model selalu sedikit ketinggalan dari write model, ini projection lag. Kalau lag-nya lima ratus milidetik, John yang barusan bayar buka riwayat, dan pembayarannya belum ada. Dia bisa ngira gagal, terus bayar lagi. Akalinnya, sesaat setelah nulis, tampilin data dari write model. Ini read your own writes.',
    'b5_when': 'Makanya si-kyu-ar-es jangan dipakai buat aplikasi simpan-ubah-hapus biasa. Timnya harus ngurus dua database, plus projector yang harus tahan crash dan event dobel. Cara ngetesnya, matiin projector lima menit pas ada tiga ribu tulisan per detik. Sembilan ratus ribu event numpuk. Projector yang sanggup empat ribu per detik, sambil tulisan baru tetap masuk, butuh lima belas menit buat ngejar.',
    'b6_cliff': 'Level dua selesai. Database kita udah punya connection pool, read replica, cache, sharding, dan jalur baca yang terpisah. Tapi gimana kalau satu tim nggak bisa rilis karena harus nunggu sebelas tim lain selesai? Kita bahas di sesi dua puluh dua, ketika layanan dipecah.',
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
