"""Sesi 20 VO-ID (merged: other-session script + 80% resharding fact): Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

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
    'b0_hook': 'Data transaksinya udah puluhan terabyte, dan semua tulisan antre di satu server. Read replica nggak nolong, karena tiap replica nyimpen salinan lengkap dan semua tulisan tetap lewat primary. Kalau server paling gede pun udah mentok, datanya harus dibagi ke beberapa server. Ini namanya sharding.',
    'b1_key': 'Kalau tabel dipotong-potong tapi tetap di satu server, itu partitioning. Kalau potongannya disebar ke banyak server, itu sharding. Yang nentuin satu baris masuk shard mana namanya shard key. Misalnya user ai-di di-hash, dibagi empat, diambil sisanya, jadi nomor shard nol sampai tiga. Masalahnya, kalau server ditambah dan rumusnya jadi dibagi lima, delapan puluh persen data harus pindah shard.',
    'b2_hot': 'Tapi kalau shard key-nya salah, misalnya negara, dan delapan puluh lima persen pengguna dari Amerika, shard Amerika nanggung delapan puluh lima persen beban. Tiga shard lain masing-masing cuma lima persen. Ini hot shard. Shard key tanggal sama bahayanya, semua tulisan hari ini numpuk di satu shard.',
    'b3_scatter': 'Query yang bawa shard key langsung ke satu shard. Query tanpa shard key, misalnya semua pesanan pending, dikirim ke semua shard lalu digabung. Ini scatter gather. Query-nya nunggu shard paling lambat. Tiga shard jawab lima milidetik, yang keempat sibuk, seratus dua puluh. Totalnya jadi seratus dua puluh milidetik.',
    'b4_saga': 'Transfer uang lebih ribet. Saldo John di shard satu, Mike di shard tiga. Two phase commit bikin dua shard commit barengan, tapi gemboknya ditahan selama nunggu jaringan, dan kalau koordinatornya mati di tengah, datanya kekunci sampai dia pulih. Pola saga beda. Kurangi saldo John, lalu tambah saldo Mike. Kalau langkah kedua gagal, transaksi kompensasi balikin saldo John.',
    'b5_dsql': 'Ada juga database yang ngurus sharding sendiri, misalnya Cockroach di-bi dan Ti-di-bi. Datanya dipotong kecil, tiap potongan disalin ke tiga node pakai Raft, lalu dipecah dan dipindah otomatis. Buat kamu yang ngetes performa, lihat beban tiap shard, jangan cuma rata-rata cluster. Kalau satu shard jauh lebih sibuk, itu hot shard.',
    'b6_cliff': 'Jadi datanya udah kebagi ke banyak server. Tapi gimana kalau bentuk data yang paling enak buat nyimpen transaksi, ternyata paling nggak enak buat nampilin riwayatnya? Kita bahas di sesi dua puluh satu, memisahkan jalur baca dan jalur tulis.',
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
