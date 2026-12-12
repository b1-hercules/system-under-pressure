"""Sesi 12 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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
    "b0_hook": "You log in on server A. A second later you hit the pay button, and the load balancer sends that request to server B. "
               "Server B is confused. Who are you? It answers with error four oh one, and you get kicked out of your account. "
               "Why does that happen? Because your app keeps state. Your login session is locked in the memory of server A.",
    "b1_stateless": "The fix is to make the app stateless. The app server becomes just a brain that runs the logic. "
                    "No user data is kept in local memory or on local disk. None. "
                    "So servers A, B, and C are identical twins. Send a request anywhere, and the result is exactly the same. "
                    "One server dies? Just replace it, right away.",
    "b2_redis": "So where does the session data live? This is where Redis comes in. "
                "Not just as a query cache, but as a shared place to keep state. "
                "Every server reads and writes sessions to the same Redis, in under a millisecond. "
                "And sessions that expire get deleted automatically.",
    "b3_deploy": "Because the app is stateless, you can shut down server A, deploy new code, and start it again. "
                 "A user in the middle of a payment doesn't notice a thing. "
                 "Their next request goes straight to server B, using the session from Redis. "
                 "Not a single user gets kicked out. Zero downtime.",
    "b4_race": "But now there's a new danger. A user clicks the pay button twice, almost at the same time. "
               "The first request goes to server A, and the second one goes to server B. "
               "Both of them take fifty dollars from the balance in the same second. That's a hundred dollars gone. "
               "This is called a race condition.",
    "b5_lock": "The fix is a distributed lock in Redis. Before the payment runs, server A asks for a lock. "
               "The command is set, but it only works if the key doesn't exist yet. "
               "Server A gets the lock. Server B tries too, but it's refused and has to wait. "
               "The lock also expires after ten seconds, so if server A crashes, the lock releases itself. "
               "When the payment is done, the lock is deleted. The balance is charged only once.",
    "b6_cliff": "So here's the deal. Keeping state on the server ties you to one machine. Move that state into Redis, and you can add servers whenever you want. "
                "You can clone servers as much as you like. "
                "But what if all ten of your servers are green, and your site is still completely down? "
                "That's next, in session thirteen. All servers up, system still down.",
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
