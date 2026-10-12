"""Sesi 07 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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

# Translation of the approved Sesi 07 VO-ID script.
T = {
    "b0_mystery": "On Monday, you test an eight core cloud server. "
                  "It's fast. Response time is one hundred eighty milliseconds. "
                  "On Thursday, you run the exact same script again. "
                  "Response time is wrecked. Three seconds. "
                  "But the CPU inside your server is calm, just thirty five percent. "
                  "How can the same server give a different result?",
    "b1_forms": "The server you rent on a cloud dashboard isn't a physical computer of your own. "
                "There are three forms of server. "
                "First, bare metal. A whole physical machine, shared with no one. "
                "Second, a virtual machine. One physical machine sliced up by a hypervisor, each slice with its own operating system. "
                "Third, a container. A light process that shares one kernel with everyone else.",
    "b2_overcommit": "Why is renting a cloud server so cheap? "
                     "Because providers use a trick called overcommit. "
                     "One physical server with sixty four real cores "
                     "can be sold as two hundred fifty six virtual CPUs, to dozens of customers. "
                     "They're betting that not every customer will use the processor at the same second.",
    "b3_neighbor": "The problem explodes when another tenant on the same physical machine suddenly runs a heavy job. "
                   "It's called a noisy neighbor. "
                   "Your app's threads get held back, waiting in line for a physical core. "
                   "The network and disk lanes get clogged too. "
                   "Your code isn't wrong, and your app is healthy. "
                   "But the physical processor under you is being taken by someone else.",
    "b4_steal": "How do you prove it? "
                "Open a terminal on your server, and check the CPU steal time. "
                "Steal time shows how long your processor sits idle, just waiting for its turn from the hypervisor. "
                "Once steal time goes above five percent, "
                "any app will hit latency spikes, and its transaction queue will pile up.",
    "b5_tester": "Here's the performance tester's lens. "
                 "Never trust a cloud load test result, if you're not watching steal time. "
                 "Benchmark the disk and network first, before the load test starts. "
                 "And make sure the test environment runs on dedicated servers, safe from the neighbors.",
    "b6_cliff": "Now we know what one server really is. "
                "Next question. When one machine starts getting crowded, "
                "should you buy one giant server, or rent ten small ones? "
                "The answer is in session eight. Scale Up, or Scale Out.",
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
