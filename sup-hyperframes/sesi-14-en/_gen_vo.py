"""Sesi 14 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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
    "b0_hook": "Last session, we built a backup server that takes over on its own. Safe, right? "
               "But what if the power station for the whole city blows up? "
               "The main server, the backup server, the load balancer, they're all in the same building. "
               "They all go dark together. Your backup dies too.",
    "b1_gtm": "Every load balancer we've covered so far is called an L T M, a local traffic manager. "
              "It only has power inside one building. "
              "To split traffic between cities, or even countries, we need one more layer on top. "
              "It's called a G T M, a global traffic manager.",
    "b2_dns": "It works differently. The G T M doesn't pass your request along. It answers a D N S question. "
              "When you open the app, your phone asks, where is this address? "
              "A user in Jakarta gets the address of the Jakarta data center, with five milliseconds of latency. "
              "A user in Tokyo gets the Tokyo address. "
              "If Jakarta goes down, the G T M just answers with the Singapore address instead.",
    "b3_ttl": "But this has one big weakness, and it's caching. "
              "D N S answers get stored for a while by internet providers. "
              "Even if you set the T T L to sixty seconds, a lot of providers keep the old answer for hours. "
              "So traffic keeps getting sent to a building that's already dead.",
    "b4_anycast": "The modern fix is called anycast. Every data center around the world announces the exact same I P address. "
                  "Routers on the internet pick the nearest path, automatically, using a protocol called B G P. "
                  "If one building goes down, its announcement gets pulled. "
                  "Within seconds, traffic moves to the next building, with no waiting on a D N S cache.",
    "b5_repl": "Moving traffic is easy. Moving data is the hard part. "
               "Jakarta to Tokyo is thousands of kilometers, and no signal can travel faster than light. "
               "So there's always a replication delay for the database between buildings. "
               "If the failover is sudden, the last few seconds of data can be lost. Your R P O isn't zero anymore.",
    "b6_cliff": "So don't feel safe just because you have two data centers. "
                "Check again. Maybe both of them use the same internet path, or the replication has never been tested in a disaster. "
                "Now, global traffic is sorted. But inside the building, who replaces a server that dies at three in the morning, before anyone wakes up? "
                "That's next, in session fifteen. The robot that keeps pods alive.",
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
