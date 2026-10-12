"""Sesi 04 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

Run: python _gen_vo.py   (resumable: existing takes and scored beats are skipped)
Outputs: vo-takes/<beat>.tN.wav, vo-takes/ranking.json, vo/<beat>.wav, vo/words-en.json, vo/script-en.json
"""
import base64
import concurrent.futures as cf
import difflib
import glob
import json
import os
import re
import shutil
import subprocess
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
VO, TAKES = os.path.join(HERE, "vo"), os.path.join(HERE, "vo-takes")
os.makedirs(VO, exist_ok=True)
os.makedirs(TAKES, exist_ok=True)
KEY = open("D:/SYSTEM-UNDER-PRESSURE/mimo-api-key.txt").read().strip()
STYLE = ("Warm, confident female tech narrator. BRISK, energetic pace — move quickly between sentences with "
         "minimal gaps, like a sharp explainer channel. Casual and friendly, like talking to a friend. "
         "Still clear, never mumbled. Hit the numbers crisply. Speak the text ONCE, never repeat it.")

# Translation of the approved Sesi 04 VO-ID script.
T = {
    "b0_mystery": "Imagine you're running a load test. You raise the virtual users from five hundred to one thousand. "
                  "You expect the transactions finished per second to double. "
                  "But the TPS on screen... doesn't move at all. "
                  "How? More users, but finished transactions stay flat?",
    "b1_triangle": "That's because three numbers are tied together. "
                   "Throughput, how many transactions finish per second. "
                   "Concurrency, how many users are inside the system right now. "
                   "And response time, how long one transaction takes. "
                   "The formula: concurrency equals throughput, times response time plus think time. "
                   "Change one number, and the other two shift.",
    "b2_phases": "That's why every load test goes through three phases. "
                 "First, the linear phase. Add users, and TPS rises with them. "
                 "Second, the knee. TPS hits its ceiling and the graph goes flat. "
                 "Extra users just make the queue longer. "
                 "Third, the buckle. The system is overwhelmed, TPS actually drops, and response time skyrockets.",
    "b3_myth": "The most common trap: thinking one virtual user equals one TPS. "
               "Say your app's response time is two seconds. "
               "Five hundred virtual users with no pause only produce two hundred fifty TPS. "
               "Five hundred divided by two. "
               "If you ignore response time and think time, your load test numbers are lying.",
    "b4_claim": "And don't just trust the line, our app can handle ten thousand users. "
                "That sentence is totally ambiguous. "
                "Ten thousand users casually reading articles, with a thirty second pause, "
                "need only about three hundred thirty TPS. "
                "But if those ten thousand users hit checkout in the same second... "
                "they need ten thousand TPS. Thirty times more. "
                "So always ask for all three numbers.",
    "b5_buckle": "That's why a stress test deliberately pushes the system past the knee point, until it finds the "
                 "breaking point. That's called the buckle point. "
                 "From that number, the ops team knows when the rate limiter has to switch on. "
                 "Better to reject new users fast, than let the whole system crash together.",
    "b6_cliff": "But when the system breaks at the buckle point... what actually runs out inside the server? "
                "The CPU? The memory? "
                "Or is there a secret drawer inside the OS that's empty without you noticing? "
                "The answer is in session five. What Actually Runs Out.",
}
json.dump(T, open(os.path.join(VO, "script-en.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout
    return float(out)


def gen(n, k):
    out = os.path.join(TAKES, f"{n}.t{k}.wav")
    if os.path.exists(out):
        return n, k, dur(out)
    limit = len(T[n].split()) * 0.70          # Mimo sometimes reads the text twice: reject those takes
    for _ in range(4):
        body = json.dumps({"model": "mimo-v2.5-tts",
                           "messages": [{"role": "user", "content": STYLE}, {"role": "assistant", "content": T[n]}],
                           "audio": {"format": "wav", "voice": "Chloe"}}).encode()
        req = urllib.request.Request("https://api.xiaomimimo.com/v1/chat/completions", data=body,
                                     headers={"api-key": KEY, "Content-Type": "application/json"})
        d = json.loads(urllib.request.urlopen(req, timeout=180).read())
        tmp = out + ".tmp"
        open(tmp, "wb").write(base64.b64decode(d["choices"][0]["message"]["audio"]["data"]))
        dd = dur(tmp)
        if dd <= limit:
            os.replace(tmp, out)
            return n, k, dd
        os.remove(tmp)
    raise RuntimeError(f"{n} take {k}: repeat hallucination on every retry")


with cf.ThreadPoolExecutor(7) as ex:
    for f in cf.as_completed([ex.submit(gen, n, k) for n in T for k in range(3)]):
        try:
            n, k, d = f.result()
            print(f"take {n}.t{k} {d:.2f}s", flush=True)
        except Exception as e:  # keep going; a beat only needs one good take
            print("ERR", e, flush=True)

import whisper  # noqa: E402  (slow import, only after generation)

m = whisper.load_model("small")
RANK_P, WORDS_P = os.path.join(TAKES, "ranking.json"), os.path.join(VO, "words-en.json")
rank = json.load(open(RANK_P, encoding="utf-8")) if os.path.exists(RANK_P) else {}
W = json.load(open(WORDS_P, encoding="utf-8")) if os.path.exists(WORDS_P) else {}


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower()).split()


for n, text in T.items():
    if n in W and n in rank:
        continue
    ref, cands = norm(text), []
    for p in sorted(glob.glob(os.path.join(TAKES, f"{n}.t*.wav"))):
        tx = m.transcribe(p, language="en", fp16=False)["text"].strip()
        cands.append((round(difflib.SequenceMatcher(None, ref, norm(tx)).ratio(), 3), round(dur(p), 2), p, tx))
    cands.sort(key=lambda x: (-x[0], x[1]))
    rank[n] = cands
    dst = os.path.join(VO, f"{n}.wav")
    shutil.copy(cands[0][2], dst)
    r = m.transcribe(dst, language="en", fp16=False, word_timestamps=True)
    W[n] = {"dur": round(dur(dst), 2),
            "words": [(round(w["start"], 2), w["word"].strip()) for s in r["segments"] for w in s["words"]]}
    json.dump(rank, open(RANK_P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(W, open(WORDS_P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(n, [(c[0], c[1]) for c in cands], "->", os.path.basename(cands[0][2]), flush=True)
    for c in cands:
        print("   ", c[0], os.path.basename(c[2]), "|", c[3], flush=True)

print("TOTAL with pads", round(sum(W[n]["dur"] + 1 for n in W), 1))
