"""Sesi 25 VO-EN: Mimo v2.5-TTS (voice Chloe), 3 takes per beat, best take picked by Whisper match.
Run: python _gen_vo.py   (resumable: existing takes and scored beats are skipped)
Outputs: vo-takes/<beat>.tN.wav, vo-takes/ranking.json, vo/<beat>.wav, vo/words-en.json, timing.json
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
        "In the last session, we installed Envoy as our traffic guard. But imagine if a single payment service slows down by "
        "ten seconds, dragging down twenty upstream servers within two minutes. This is no accident. "
        "It is a deadly domino effect called cascading failure."
    ),
    'b1_starve': (
        "The anatomy begins with thread starvation. When Order Service calls Payment without strict timeouts, "
        "worker threads get locked waiting on blocking I/O. Two hundred incoming requests lock two hundred threads. "
        "Order freezes, gateway queues overflow, and five-zero-four gateway timeouts cascade across the entire platform."
    ),
    'b2_timeout': (
        "Your first line of defense is strict SLA timeouts and fail-fast discipline. Instead of letting threads hang for "
        "tens of seconds, drop the connection at five hundred milliseconds. But timeouts alone are not enough. "
        "If thousands of new requests continue slamming a dying service, downstream stays underwater and cannot recover."
    ),
    'b3_breaker': (
        "The primary weapon is the Circuit Breaker. Like a household electrical breaker, it operates in three states. "
        "Closed state routes traffic normally while monitoring errors. If failures cross the threshold, "
        "the circuit trips to Open. Every request is instantly rejected in zero milliseconds with a fallback. "
        "After a cooldown, Half-Open sends a few trial probes before closing again."
    ),
    'b4_bulkhead': (
        "The second layer is the Bulkhead pattern, inspired by watertight ship compartments. "
        "Thread pools are isolated per dependency: fifty threads for Catalog, ten threads for Notification. "
        "If the notification service freezes completely, only those ten threads lock up. "
        "Forty Catalog threads keep serving customers without interruption."
    ),
    'b5_test': (
        "For performance testers, audit four resilience checklist items. One, verify the circuit trips to Open within "
        "three seconds when latency is injected downstream. Two, confirm rejection latency in Open state stays under two milliseconds. "
        "Three, test automatic recovery through Half-Open probes. And four, ensure thread saturation in one bulkhead never spills into another."
    ),
    'b6_cliff': (
        "The circuit breaker and bulkhead successfully contain the blast radius. But what happens when ten thousand client apps "
        "simultaneously hit retry the exact second the circuit closes? "
        "We break down retry storms and jitter in Session twenty-six."
    ),
}

ORDER = [
    ("b0", "b0-hook.html", "b0_hook"),
    ("b1", "b1-starve.html", "b1_starve"),
    ("b2", "b2-timeout.html", "b2_timeout"),
    ("b3", "b3-breaker.html", "b3_breaker"),
    ("b4", "b4-bulkhead.html", "b4_bulkhead"),
    ("b5", "b5-test.html", "b5_test"),
    ("b6", "b6-cliff.html", "b6_cliff"),
]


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


if __name__ == "__main__":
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
        # Also save mp3 copy for compatibility
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", dst, os.path.join(VO, f"{n}.mp3")], check=True)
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

    # Build timing.json
    timing = []
    curr = 0.0
    for bid, src, wav in ORDER:
        vdur = W[wav]["dur"]
        pad = 0.5
        bdur = round(vdur + pad, 2)
        last_cue = round(W[wav]["words"][-1][0], 2) if W[wav]["words"] else round(vdur - 0.5, 2)
        timing.append({
            "id": bid,
            "src": src,
            "wav": wav,
            "start": round(curr, 2),
            "dur": bdur,
            "vo": vdur,
            "last_cue": last_cue
        })
        curr += bdur

    timing_path = os.path.join(HERE, "timing.json")
    with open(timing_path, "w", encoding="utf-8") as f:
        json.dump(timing, f, indent=2)

    total_dur = round(curr, 2)
    print(f"Generated timing.json (total: {total_dur}s)")
    for t in timing:
        print(f"  {t['id']}: start={t['start']}s dur={t['dur']}s vo={t['vo']}s wav={t['wav']}")
