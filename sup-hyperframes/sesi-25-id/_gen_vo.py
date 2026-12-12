"""Sesi 25 ID voiceover generator via Sonna Labs (ElevenLabs Multilingual v2, voice Putra)
and Whisper word-timestamp extraction.
Run:
    python _gen_vo.py
Outputs:
    vo/b0_hook.mp3 .. b6_cliff.mp3
    vo/b0_hook.wav .. b6_cliff.wav
    vo/words-id.json
    timing.json
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
VO = os.path.join(HERE, "vo")
os.makedirs(VO, exist_ok=True)

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

T = {
    'b0_hook': (
        'Di sesi lalu kita pasang Envoy sebagai pengawal jalur. Tapi bayangkan jika satu layanan pembayaran melambat '
        'sepuluh detik, lalu meruntuhkan dua puluh server di atasnya dalam dua menit. Ini bukan kebetulan. '
        'Ini efek domino mematikan bernama cascading failure.'
    ),
    'b1_starve': (
        'Anatominya dimulai dari thread starvation. Saat Order Service memanggil Payment tanpa batas waktu ketat, '
        'worker thread tertahan menunggu blocking ai-o. Dua ratus request masuk, dua ratus thread terkunci. '
        'Order membeku, antrean geit-wei meluap, dan error lima nol empat menyebar ke seluruh platform.'
    ),
    'b2_timeout': (
        'Pertahanan pertama adalah batas waktu es-el-ei ketat dan prinsip feil-fast. Daripada membiarkan thread '
        'menggantung puluhan detik, putus koneksi di lima ratus milidetik. Tapi batas waktu saja tidak cukup. '
        'Jika ribuan request baru terus menghujani service yang sekarat, downstream tetap tenggelam dan tidak bisa pulih.'
    ),
    'b3_breaker': (
        'Senjata utamanya adalah Circuit Breaker. Seperti sekring listrik di rumah, ia punya tiga status. '
        'Status Closed mengalirkan request normal sambil memantau error. Jika ambang batas terlampaui, '
        'sirkuit jeglek ke status Open. Semua request langsung ditolak dalam nol milidetik dengan fol-bek. '
        'Setelah istirahat, status Half-Open mengirim beberapa probe uji coba sebelum sirkuit menutup kembali.'
    ),
    'b4_bulkhead': (
        'Lapis kedua adalah Bulkhead pattern, terinspirasi dari kompartemen kapal kedap air. '
        'Kolam thread disekat per layanan: lima puluh thread untuk Catalog, sepuluh thread untuk Notifikasi. '
        'Jika layanan notifikasi macet total, hanya sepuluh thread yang terisolasi. '
        'Empat puluh thread Catalog tetap melayani pelanggan tanpa gangguan.'
    ),
    'b5_test': (
        'Bagi performance tester, ada empat checklist validasi ketahanan sistem. Satu, verifikasi sirkuit '
        'jeglek ke Open dalam tempo kurang dari tiga detik saat downstream diinjeksi latensi. '
        'Dua, pastikan latensi penolakan saat Open di bawah dua milidetik. Tiga, uji pemulihan otomatis via Half-Open. '
        'Dan empat, pastikan saturasi satu bulkhead tidak merembet ke kompartemen lain.'
    ),
    'b6_cliff': (
        'Circuit breaker dan bulkhead berhasil mengurung radius kehancuran. Tapi apa jadinya jika sepuluh ribu aplikasi '
        'serentak menekan tombol coba lagi tepat saat sirkuit baru saja menutup? '
        'Kita bedah badai retry storm dan jitter di Sesi dua puluh enam.'
    ),
}

ENGINE = {
    "engine": "Sonna Labs",
    "ttsModel": "eleven-multilingual-v2",
    "voice": "RWiGLY9uXI70QL540WgP",
    "voiceName": "Putra",
    "stability": 0.5,
    "similarity_boost": 0.75,
    "style_exaggeration": 0.0,
    "speed": 1.05,
}

ORDER = [
    ("b0", "b0-hook.html", "b0_hook"),
    ("b1", "b1-starve.html", "b1_starve"),
    ("b2", "b2-timeout.html", "b2_timeout"),
    ("b3", "b3-breaker.html", "b3_breaker"),
    ("b4", "b4-bulkhead.html", "b4_bulkhead"),
    ("b5", "b5-test.html", "b5_test"),
    ("b6", "b6-cliff.html", "b6_cliff"),
]


def load_key():
    cfg = {}
    for line in open("D:/SYSTEM-UNDER-PRESSURE/SONNA-LABS.txt", encoding="utf-8"):
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            cfg[k.strip()] = v.strip()
    key = cfg.get("SONNA_API_KEY") or next(v for v in cfg.values() if v.startswith("sona_"))
    return key, cfg.get("VOICE_ID", ENGINE["voice"])


def synth(key, voice, text, mp3):
    body = json.dumps({
        "text": text,
        "voice": voice,
        "ttsModel": ENGINE["ttsModel"],
        "stability": ENGINE["stability"],
        "similarity_boost": ENGINE["similarity_boost"],
        "style_exaggeration": ENGINE["style_exaggeration"],
        "speed": ENGINE["speed"],
    }).encode()
    req = urllib.request.Request(
        "https://api.sonnalabs.app/api/v1/tts/synthesize",
        data=body,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": UA,
        },
    )
    for attempt in range(4):
        try:
            d = json.loads(urllib.request.urlopen(req, timeout=180).read())
            break
        except urllib.error.HTTPError as e:
            if e.code in (409, 429) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    data = urllib.request.urlopen(urllib.request.Request(d["url"], headers={"User-Agent": UA}), timeout=120).read()
    open(mp3, "wb").write(data)
    return d.get("remainingCredits")


def to_wav(mp3, wav):
    subprocess.run(
        ["ffmpeg", "-y", "-i", mp3, "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", wav],
        check=True,
        capture_output=True,
    )


def transcribe(wav):
    import whisper
    model = whisper.load_model("small")
    res = model.transcribe(wav, language="id", word_timestamps=True)
    words = []
    for s in res.get("segments", []):
        for w in s.get("words", []):
            clean = re.sub(r"[^\w\s]", "", w["word"]).strip().lower()
            if clean:
                words.append({
                    "word": clean,
                    "raw": w["word"],
                    "start": round(w["start"], 3),
                    "end": round(w["end"], 3),
                })
    return words


def get_dur(p):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    return float(out)


def build_timing(words_data):
    timing = []
    cur_start = 0.0
    for i, (bid, src, wav_name) in enumerate(ORDER):
        wav_path = os.path.join(VO, f"{wav_name}.wav")
        vdur = round(get_dur(wav_path), 2)
        pad = 0.8 if i == len(ORDER) - 1 else 0.5
        bdur = round(vdur + pad, 2)
        beat_words = words_data.get(wav_name, [])
        last_cue = beat_words[-1]["start"] if beat_words else round(vdur - 0.5, 2)
        timing.append({
            "id": bid,
            "src": src,
            "wav": wav_name,
            "start": round(cur_start, 2),
            "dur": bdur,
            "vo": vdur,
            "last_cue": last_cue,
        })
        cur_start += bdur

    timing_file = os.path.join(HERE, "timing.json")
    json.dump(timing, open(timing_file, "w", encoding="utf-8"), indent=2)
    print(f"Generated {timing_file} with total {round(cur_start, 2)}s")
    for t in timing:
        print(f"  {t['id']}: start={t['start']:6.2f}s, dur={t['dur']:5.2f}s, vo={t['vo']:5.2f}s, last_cue={t['last_cue']:5.2f}s")


def main():
    force = "--force" in sys.argv
    key, voice = load_key()
    open(os.path.join(VO, "engine.json"), "w", encoding="utf-8").write(json.dumps(ENGINE, indent=2))

    for beat, text in T.items():
        mp3 = os.path.join(VO, f"{beat}.mp3")
        wav = os.path.join(VO, f"{beat}.wav")
        if force or not os.path.exists(mp3):
            print(f"[{beat}] Synthesizing ({len(text)} chars)...")
            left = synth(key, voice, text, mp3)
            print(f"[{beat}] Done. Remaining credits: {left}")
            time.sleep(1.0)
        if force or not os.path.exists(wav):
            to_wav(mp3, wav)
            print(f"[{beat}] Converted to WAV.")

    # Transcribe words
    words_file = os.path.join(VO, "words-id.json")
    if force or not os.path.exists(words_file):
        print("Transcribing with Whisper small...")
        data = {}
        for beat in T.keys():
            wav = os.path.join(VO, f"{beat}.wav")
            print(f"Transcribing {beat}...")
            data[beat] = transcribe(wav)
        open(words_file, "w", encoding="utf-8").write(json.dumps(data, indent=2))
        print("Wrote words-id.json")
    else:
        data = json.load(open(words_file, encoding="utf-8"))

    # Build timing
    build_timing(data)
    print("VO generation and timing finished successfully.")


if __name__ == "__main__":
    main()
