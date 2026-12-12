"""Sesi 24 VO-ID (Envoy, Service Mesh, Sidecar, Circuit Breaker, mTLS): Sonna Labs (ElevenLabs multilingual v2, voice Putra), then Whisper word timestamps.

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

# Indonesian tech explainer; technical terms kept, short acronyms spelled for TTS clarity.
T = {
    'b0_hook': (
        'Di sesi lalu kita sudah bahas protokol data. Sekarang bayangkan tiga puluh layanan saling memanggil. '
        'Tiba-tiba layanan inventory mulai timeout. Tanpa penjaga jalur, semua layanan yang memanggilnya ikut menunggu, '
        'thread pool habis, dan seluruh sistem mati bersamaan. Ini bencana cascade failure.'
    ),
    'b1_envoy': (
        'Di sinilah peran Envoy. Envoy adalah proxy el-seven yang bertugas di jalur east-west, '
        'mengawal komunikasi antar layanan. Di Kubernetes, Envoy jalan sebagai sidecar, container pendamping '
        'di pod yang sama. Aplikasi kamu cukup bicara eitch-ti-ti-pi ke localhost, Envoy yang mengurus '
        'eitch-ti-ti-pi tu, ji-ar-pi-si, dan telemetri tanpa ubah satu baris kode.'
    ),
    'b2_features': (
        'Ada empat tugas berat yang dibereskan Envoy di balik layar. Pertama, retry cerdas dengan batas kuota. '
        'Kedua, timeout hierarkis sebelum memori terkuras. Ketiga, circuit breaker untuk memutus koneksi saat upstream sakit. '
        'Dan keempat, em-ti-el-es otomatis agar seluruh paket antar pod terenkripsi tanpa celah penyusup.'
    ),
    'b3_mesh': (
        'Dalam arsitektur service mesh, Envoy bertindak sebagai data plane, mesin tangguh yang memindahkan paket. '
        'Tapi siapa komandannya? Itulah control plane seperti Istio-di. Kamu cukup pasang satu konfigurasi yamel terpusat, '
        'dan Istio-di langsung mendistribusikan kebijakan routing serta sertifikat keamanan ke ribuan sidecar secara otomatis.'
    ),
    'b4_breaker': (
        'Mari bedah circuit breaker saat insiden terjadi. Jika inventory gagal tiga kali berturut-turut, '
        'Envoy seketika membuka sirkuit dan langsung mengembalikan lima nol tiga tanpa menunggu. '
        'Layanan pemanggil tetap aman, tim menerima alert dalam sepuluh detik, dan inventory punya waktu recover dalam dua menit.'
    ),
    'b5_test': (
        'Untuk performance tester, ada empat angka wajib di konfigurasi Envoy sebelum load test jalan. '
        'Satu, timeout per panggilan wajib di bawah es-el-o. Dua, batasi retry budget maksimal dua puluh persen. '
        'Tiga, tentukan threshold error circuit breaker. Dan empat, kunci batas si-pi-yu serta rem tiap sidecar.'
    ),
    'b6_cliff': (
        'Circuit breaker berhasil menyelamatkan sistem dari kelumpuhan total. Tapi apa yang terjadi jika ratusan klien '
        'serempak melakukan retry di detik yang sama saat sirkuit baru saja menutup kembali? '
        'Kita bedah badai retry storm dan cascading failure di Sesi dua puluh lima.'
    ),
}

ENGINE = {"engine": "Sonna Labs", "ttsModel": "eleven-multilingual-v2", "voice": "RWiGLY9uXI70QL540WgP",
          "voiceName": "Putra", "stability": 0.5, "similarity_boost": 0.75, "style_exaggeration": 0.0,
          "speed": 1.05}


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
        except urllib.error.HTTPError as e:
            if e.code in (409, 429) and attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise
    data = urllib.request.urlopen(urllib.request.Request(d["url"], headers={"User-Agent": UA}), timeout=120).read()
    open(mp3, "wb").write(data)
    return d.get("remainingCredits")


def to_wav(mp3, wav):
    subprocess.run(["ffmpeg", "-y", "-i", mp3, "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", wav],
                   check=True, capture_output=True)


def transcribe(wav):
    # whisper timestamp extraction
    import whisper
    model = whisper.load_model("small")
    res = model.transcribe(wav, language="id", word_timestamps=True)
    words = []
    for s in res.get("segments", []):
        for w in s.get("words", []):
            clean = re.sub(r"[^\w\s]", "", w["word"]).strip().lower()
            if clean:
                words.append({"word": clean, "raw": w["word"],
                              "start": round(w["start"], 3), "end": round(w["end"], 3)})
    return words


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

    print("VO generation finished successfully.")


if __name__ == "__main__":
    main()
