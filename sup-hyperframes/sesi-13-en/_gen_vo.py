"""Sesi 13 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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

# Translation of the approved Sesi 12 VO-ID script (acronyms rephrased for Chloe; still on screen).
T = {
    "b0_hook": "You have ten really fast web servers. They're all green, and the CPU is at just five percent. "
               "But millions of users are complaining that your site is completely down. How? "
               "Because in front of those ten servers, there's one device that has no twin. "
               "It dies, and everything gets cut off. That's called a single point of failure.",
    "b1_ha": "The rule of high availability is simple. No important part is ever allowed to stand alone. "
             "Cables, switches, load balancers, all the way to the database, every one needs a pair. "
             "Two paths in, two load balancers, and everything is cross connected. "
             "If one breaks, the other path takes over right away.",
    "b2_mode": "There are two ways to set it up. The first is active passive. One server does all the work, and the other just waits, checking its partner's heartbeat. "
               "It's simple, but half your capacity sits idle. "
               "The second is active active. Both work together, at fifty percent each. "
               "It's more efficient, but if one goes down, the survivor has to carry one hundred percent.",
    "b3_split": "But there's an even more dangerous enemy, called split brain. "
                "The link between two servers gets cut. Each one thinks the other is dead. "
                "So both of them claim to be the master, and both write different data to the database. "
                "The result? Your data is broken, and really hard to repair.",
    "b4_quorum": "That's why you never build a cluster with two nodes. Use an odd number, three, five, or seven. "
                 "A decision only counts if the majority agrees. That's called a quorum. "
                 "If the network splits, the side with two nodes wins and keeps running. "
                 "The side with just one node steps down on its own, and stops writing data.",
    "b5_rto": "So how do you measure it? There are two numbers. How long the system is allowed to be down, that's the R T O. "
              "How much data you're allowed to lose, that's the R P O. "
              "A truly resilient system aims for an R T O of a few seconds, and an R P O of zero, with no lost transactions.",
    "b6_cliff": "But remember, architecture on paper is just a promise. A failover that's never been tested will almost certainly fail when a real disaster hits. "
                "Kill the main server on purpose, and measure how many seconds the backup takes to step in. "
                "Now, one building is safe. But what if the whole data center goes down? "
                "That's next, in session fourteen. When one building isn't enough.",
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
