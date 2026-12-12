"""Sesi 11 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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

# Translation of the approved Sesi 11 VO-ID script (acronyms rephrased for Chloe; still on screen).
T = {
    "b0_hook": "A load balancer's only job is to spread the load. But there's another role, called a reverse proxy. "
               "It's the one door that every bit of traffic comes through. "
               "It unlocks the encryption, reads the request, holds slow clients, serves static files, limits requests, and keeps the logs. "
               "All of it, at one door.",
    "b1_slow": "Picture a user on a phone with a terrible signal. They send their request at just one byte per second. "
               "Without a proxy, one worker on your backend waits for them until they finish. "
               "A few hundred users like that, and every worker is gone. Your server is completely dead. "
               "This kind of attack even has a name, slowloris.",
    "b2_reqbuf": "This is where the reverse proxy saves you. It holds that entire slow request in a buffer, in memory or on disk. "
                 "Once the request is complete, it sends it to the backend all at once, really fast. "
                 "The backend only needs five milliseconds, and the worker is free again. "
                 "The backend never even knows the client was slow.",
    "b3_static": "It works for the reply too. The backend sends its response to the proxy as fast as it can, and it's free right away. "
                 "The proxy feeds it slowly to the slow client. "
                 "And static files, like images and javascript? Don't let your app handle them. "
                 "The proxy grabs them straight from disk, compresses them, and caches them. "
                 "On a typical site, more than ninety percent of requests never touch the app.",
    "b4_rate": "Then, before a request reaches your expensive business logic, like a database query, limit it at the door. "
               "You do it with a token bucket. Every address gets ten tokens per second. "
               "One request, one token. Out of tokens? The proxy answers right away with error four twenty nine, too many requests. "
               "Your backend never gets touched.",
    "b5_circuit": "The proxy also protects your backend. If a server fails three times, "
                  "the circuit breaker opens. Traffic to that server stops right away. "
                  "After thirty seconds, the proxy sends a single test request. That's the half open state. "
                  "If it works, the circuit closes again, and traffic goes back to normal. If it fails, it opens again.",
    "b6_cliff": "So here's the rule. Everything about networking, protocols, and protection goes in the proxy. It's cheap, and easy to scale. "
                "Your app just handles the business logic. "
                "But there's still one problem. A user logs in on server A, and their next request lands on B. B has no idea who they are. "
                "The fix is shared state. That's next, in session twelve. Stateless is a must.",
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
