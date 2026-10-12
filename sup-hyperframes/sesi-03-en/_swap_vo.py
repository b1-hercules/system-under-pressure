"""Swap in cleaner takes for b0 (no extra 'And') and b2 ('points' not 'coins'), re-timestamp them."""
import json
import os
import shutil
import subprocess

import whisper

HERE = os.path.dirname(os.path.abspath(__file__))
SWAP = {"b0_clinic": "b0_clinic.t2.wav", "b2_curve": "b2_curve.t1.wav"}
WORDS_P = os.path.join(HERE, "vo", "words-en.json")
W = json.load(open(WORDS_P, encoding="utf-8"))
m = whisper.load_model("small")


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout
    return float(out)


for n, take in SWAP.items():
    dst = os.path.join(HERE, "vo", f"{n}.wav")
    shutil.copy(os.path.join(HERE, "vo-takes", take), dst)
    r = m.transcribe(dst, language="en", fp16=False, word_timestamps=True)
    W[n] = {"dur": round(dur(dst), 2),
            "words": [(round(w["start"], 2), w["word"].strip()) for s in r["segments"] for w in s["words"]]}
    json.dump(W, open(WORDS_P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(n, W[n]["dur"], r["text"].strip(), flush=True)

for n in W:
    print(n, W[n]["dur"], " ".join(f"{w}@{t}" for t, w in W[n]["words"]), flush=True)
print("TOTAL with pads", round(sum(W[n]["dur"] + 1 for n in W), 1))
