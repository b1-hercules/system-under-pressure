"""Sesi 24 VO-EN: Mimo v2.5-TTS (voice Chloe), 3 takes per beat, best take picked by Whisper match.
Run: python _gen_vo.py   (resumable: existing takes and scored beats are skipped)
Outputs: vo-takes/<beat>.tN.wav, vo-takes/ranking.json, vo/<beat>.wav, vo/words-en.json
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

T = {
    'b0_hook': (
        "In the last session, we covered data protocols. Now imagine thirty microservices calling each other. "
        "Suddenly, the inventory service starts timing out. Without a traffic guard, every caller waits, "
        "thread pools drain, and the whole system crashes simultaneously. That is a cascading failure."
    ),
    'b1_envoy': (
        "This is where Envoy comes in. Envoy is an L7 proxy operating in east-west traffic, "
        "guarding inter-service communication. In Kubernetes, Envoy runs as a sidecar, a companion container "
        "inside the same pod. Your app simply speaks standard HTTP to localhost, while Envoy handles "
        "HTTP/2, gRPC, and telemetry without changing a single line of application code."
    ),
    'b2_features': (
        "Envoy handles four heavy duties behind the scenes. First, smart retries with strict budgets. "
        "Second, hierarchical timeouts before memory exhausts. Third, circuit breakers to cut traffic "
        "when upstream health drops. And fourth, automatic mTLS so every packet between pods is encrypted with zero trust."
    ),
    'b3_mesh': (
        "In a service mesh architecture, Envoy acts as the data plane, the muscle that moves packets. "
        "But who commands it? That is the control plane, like Istiod. You set one centralized YAML configuration, "
        "and Istiod automatically distributes routing policies and security certificates across thousands of sidecars."
    ),
    'b4_breaker': (
        "Let's examine the circuit breaker during an incident. When inventory fails three consecutive times, "
        "Envoy instantly trips open the circuit and returns 503 without waiting. Calling services remain healthy, "
        "the team receives alerts within ten seconds, and inventory recovers in two minutes."
    ),
    'b5_test': (
        "For performance testers, audit four critical Envoy settings before any load test. "
        "One, per-call timeouts strictly below downstream SLOs. Two, retry budgets capped at twenty percent. "
        "Three, error thresholds for circuit breaking. And four, explicit CPU and RAM limits on every sidecar container."
    ),
    'b6_cliff': (
        "The circuit breaker saved the cluster from total collapse. But what happens when hundreds of clients "
        "retry simultaneously the exact second the circuit closes? We break down retry storms "
        "and cascading failure in Session twenty-five."
    ),
}


def dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True).stdout
    return float(out)


def gen(n, k):
    out = os.path.join(TAKES, f"{n}.t{k}.wav")
    if os.path.exists(out):
        return n, k, dur(out)
    limit = len(T[n].split()) * 0.70  # Mimo sometimes reads the text twice: reject those takes
    for _ in range(4):
        body = json.dumps({
            "model": "mimo-v2.5-tts",
            "messages": [{"role": "user", "content": STYLE}, {"role": "assistant", "content": T[n]}],
            "audio": {"format": "wav", "voice": "Chloe"}
        }).encode()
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


print("Synthesizing takes concurrently...", flush=True)
with cf.ThreadPoolExecutor(7) as ex:
    for f in cf.as_completed([ex.submit(gen, n, k) for n in T for k in range(3)]):
        try:
            n, k, d = f.result()
            print(f"take {n}.t{k} {d:.2f}s", flush=True)
        except Exception as e:
            print("ERR", e, flush=True)

import whisper  # noqa: E402

print("Loading Whisper model...", flush=True)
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
    W[n] = {
        "dur": round(dur(dst), 2),
        "words": [(round(w["start"], 2), w["word"].strip()) for s in r["segments"] for w in s["words"]]
    }
    json.dump(rank, open(RANK_P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(W, open(WORDS_P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(n, [(c[0], c[1]) for c in cands], "->", os.path.basename(cands[0][2]), flush=True)
    for c in cands:
        print("   ", c[0], os.path.basename(c[2]), "|", c[3], flush=True)

print("TOTAL with pads", round(sum(W[n]["dur"] + 0.5 for n in W), 1))
