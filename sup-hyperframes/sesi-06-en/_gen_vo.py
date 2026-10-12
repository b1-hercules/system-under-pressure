"""Sesi 06 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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

# Translation of the approved Sesi 06 VO-ID script.
T = {
    "b0_paradox": "Imagine your company adds servers, going from one to ten. "
                  "Capacity jumps eight times. Nice. "
                  "Then they double it again to twenty. Capacity only goes up forty percent. "
                  "And when they push it to forty servers... the system actually gets thirty percent slower. "
                  "How can adding machines make it slower?",
    "b1_amdahl": "The first enemy is called Amdahl's Law. "
                 "Every app has a part that has to run in order, one step at a time. "
                 "Say five percent of your code has to wait in line on a single database row. "
                 "Even if you rent a thousand servers, the system can never get more than twenty times faster. "
                 "One divided by zero point zero five.",
    "b2_coherency": "But there's a second enemy that's even worse. It's called the coherency penalty. "
                    "The cost of keeping every server in agreement. "
                    "The more servers you add, the more time gets wasted telling each other what changed, "
                    "syncing caches, and waiting for locks to open. "
                    "Four servers, six links. Forty servers, seven hundred eighty links. "
                    "The communication explodes.",
    "b3_usl": "Doctor Neil Gunther combined these two enemies into one formula. "
              "It's called the Universal Scalability Law. "
              "There's contention, the queue at a shared resource. "
              "And there's coherency, the delay from keeping everything in sync. "
              "With contention alone, the curve flattens out. "
              "Once coherency kicks in, the curve actually dives down.",
    "b4_peak": "This is called retrograde scalability. Scaling backwards. "
               "Every architecture has a maximum number of servers, its peak. "
               "Adding servers past that point isn't just wasting money. "
               "It actually makes response time worse, and jams the whole system.",
    "b5_tester": "That's why a performance tester's job is to measure this curve, before the company rents dozens of servers. "
                 "Run the load test in steps. Two, four, eight servers. "
                 "From there, find the contention and coherency values. "
                 "Removing one percent of serial work is way cheaper than renting twenty new servers.",
    "b6_level": "Congrats, you've finished Level Zero. Reading Pressure. "
                "Now we're ready for Level One. Doubling Machines. "
                "But before we double it... what actually is one server? "
                "The answer is in session seven. The Server You Ordered, Not the One You Got.",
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
