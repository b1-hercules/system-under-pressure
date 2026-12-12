"""Sesi 18 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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

# Translation of the Sesi 18 VO-ID script (acronyms rephrased for Chloe; still on screen).
T = {
    'b0_hook': "Peek at the queries hitting an online store's database. Ninety five percent are people checking a balance, browsing the catalog, or checking an order status. Only five percent actually change any data. But they all queue on the same single server. So why should the readers wait behind the writers?",
    'b1_replica': 'The fix is to split the read path from the write path. One primary database takes every write: inserts, updates, deletes. Every change is recorded in a log, and that log streams nonstop to a few read replicas. The replicas only serve read queries. So the read load is spread across three servers, and the primary only handles writes.',
    'b2_lag': "But there's a price. Replication is asynchronous. The primary doesn't wait for the replicas, which keeps writes fast. The catch is that the replicas are always a little behind. Usually just tens of milliseconds. But when the primary gets hammered with heavy writes, like a big data import or a table migration, that gap can grow past ten seconds. That's replication lag.",
    'b3_ryow': "Here's the trap. A user changes their profile photo. The write lands on the primary. Success. The page refreshes, but the read gets sent to a replica that's still two seconds behind. The old photo shows up. The user thinks it failed and uploads again, five times. That's the read your own write problem. The data isn't lost. It just hasn't arrived yet.",
    'b4_sticky': "The most common fix is a sticky primary. After a user writes, every read from that user goes to the primary for a few seconds. Rails, for example, defaults to two seconds. A more precise fix saves the log position of the user's last write, and only reads from a replica once it has caught up to that position. Any replica that falls too far behind gets pulled out of the pool.",
    'b5_sync': "So why not make replication synchronous? Because in synchronous mode, every commit on the primary has to wait until a replica confirms it received the change. The moment that replica slows down, every write slows down with it. If you run performance tests, watch replay lag at peak write load. If it keeps climbing, the replicas can't keep up.",
    'b6_cliff': "So the read load is spread out now. But what if ten thousand people ask for the exact same thing in one second? Do we really ask the database ten thousand times? That's next in session nineteen, Holding Questions Back from the Database.",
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
