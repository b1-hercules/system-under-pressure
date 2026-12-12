"""Sesi 10 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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

# Translation of the approved Sesi 10 VO-ID script (acronyms rephrased for Chloe; still on screen).
T = {
    "b0_hook": "Picture two security guards at a building entrance. The first one only checks the ticket number on your jacket, and waves you in. "
               "The second one opens your bag, reads your permit, and then decides which room you go to. "
               "Those two guards are the difference between layer four and layer seven.",
    "b1_l4": "At layer four, the load balancer only cares about two things: the address and the port number. "
             "Is the connection encrypted? Doesn't matter, it never opens it. It never reads the message at all. "
             "That's why it's so fast. One machine can forward a million packets per second, using almost no processor power. "
             "Databases, Redis, game servers, they can all go through here.",
    "b2_l7": "Layer seven is a different story. Here, the load balancer holds its own certificate. "
             "The user's encryption gets unlocked right at the front door. That's called termination. "
             "After that, it can read everything: the method, get or post, the headers, the cookies, even the path. "
             "And the bonus? Your backend servers don't have to waste effort on encryption anymore.",
    "b3_path": "Because it understands the request, layer seven can route smartly. "
               "Requests to the checkout path go to the payment servers. Image requests go to storage. "
               "Websocket connections go to dedicated websocket servers. "
               "One domain, but lots of microservices behind it.",
    "b4_sticky": "Now here's a common case. An older app keeps the user's login in the memory of server A. "
                 "If the next request lands on server B, the user looks logged out. "
                 "The quick fix is a sticky session. The load balancer sets a cookie, "
                 "so the same user always goes back to the same server.",
    "b5_trap": "It sounds like a lifesaver, but it's a long term trap. "
               "If server A crashes or restarts, every user stuck to it gets kicked out of their account. "
               "A few heavy users pile up on A, at a hundred percent, while B sits at five percent. "
               "And you can't safely shut server A down, because users are still stuck to it. "
               "The real fix is making the app stateless. We'll cover that in session twelve.",
    "b6_cliff": "So here's the deal. Layer four is for raw speed: databases, games, millions of connections. "
                "Layer seven is for the web and microservices: path routing, and taking the encryption load off. "
                "In the real world, you usually run both together. "
                "But what about users on slow connections, hogging your backend workers? "
                "That's next, in session eleven. One door for everything.",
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
