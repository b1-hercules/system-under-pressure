"""Score Mimo takes with Whisper, copy best take per beat to vo/, write word timestamps.

Run: python _pick_vo.py   (writes vo/*.wav, vo/words-en.json, vo-takes/ranking.json)
"""
import difflib
import glob
import json
import os
import re
import shutil
import subprocess

import whisper

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "vo", "script-en.json"), encoding="utf-8"))
m = whisper.load_model("small")


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout
    return float(out)


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower().replace("[pause]", "")).split()


RANK_P = os.path.join(HERE, "vo-takes", "ranking.json")
WORDS_P = os.path.join(HERE, "vo", "words-en.json")
rank = json.load(open(RANK_P, encoding="utf-8")) if os.path.exists(RANK_P) else {}
W = json.load(open(WORDS_P, encoding="utf-8")) if os.path.exists(WORDS_P) else {}
for n, text in T.items():
    if n in W and n in rank:          # resume: beat already scored and timestamped
        continue
    ref = norm(text)
    cands = []
    for p in sorted(glob.glob(os.path.join(HERE, "vo-takes", f"{n}.t*.wav"))):
        tx = m.transcribe(p, language="en", fp16=False)["text"].strip()
        score = difflib.SequenceMatcher(None, ref, norm(tx)).ratio()
        cands.append((round(score, 3), round(dur(p), 2), p, tx))
    cands.sort(key=lambda x: (-x[0], x[1]))
    rank[n] = cands
    best = cands[0][2]
    dst = os.path.join(HERE, "vo", f"{n}.wav")
    shutil.copy(best, dst)
    r = m.transcribe(dst, language="en", fp16=False, word_timestamps=True)
    W[n] = {"dur": round(dur(dst), 2),
            "words": [(round(w["start"], 2), w["word"].strip()) for s in r["segments"] for w in s["words"]]}
    print(n, [(c[0], c[1]) for c in cands], "->", os.path.basename(best), flush=True)
    print("   ", cands[0][3], flush=True)
    json.dump(rank, open(RANK_P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(W, open(WORDS_P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("TOTAL with pads", round(sum(W[n]["dur"] + 1 for n in W), 1))
