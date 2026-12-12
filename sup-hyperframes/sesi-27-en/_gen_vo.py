"""Sesi 27 VO-EN: Mimo v2.5-TTS (voice Chloe), 3 takes per beat, best take picked by Whisper match.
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

STYLE = (
    "Warm, confident female tech narrator. BRISK, energetic pace — move quickly between "
    "sentences with minimal gaps, like a sharp explainer channel. Still clear, never mumbled. "
    "Hit the numbers crisply. Speak the text ONCE, never repeat it."
)

T = {
    'b0_hook': 'A user hits the pay button. Do not make them wait fifteen seconds while the server builds a PDF, cuts stock across four warehouses, and sends three emails. Separate the synchronous path from asynchronous work. Respond in twenty milliseconds.',
    'b1_broker': 'Two broker kings exist. RabbitMQ: messages enter a queue, a worker takes one, and it is deleted after acknowledgment. Perfect for task distribution. Kafka: events live as a permanent append-only log on disk. Many consumer groups can replay from any offset.',
    'b2_lag': 'The most honest metric in async systems is consumer lag. The gap between messages arriving and messages processed. The producer pushes five thousand per second, the consumer handles one thousand. Lag piles up to forty thousand. Your system is being buried.',
    'b3_backpressure': 'Apply backpressure. When the downstream consumer starts gasping, it sends a brake signal upstream to the producer. The data flow rate slows automatically. A producer must never flood an overwhelmed consumer.',
    'b4_dlq': 'Beware the poison pill. One malformed payload can crash a worker in an infinite loop. After three failed retries, the message moves to the Dead Letter Queue. The main queue stays healthy while engineers inspect the poisoned message manually.',
    'b5_rules': 'Three rules of safe async. First, consumers must be idempotent: the same message processed twice yields one result. Second, monitor consumer lag in real time. Third, the DLQ gets its own alert channel for engineer inspection.',
    'b6_teaser': 'The message queue is the best shock absorber in distributed systems. It absorbs traffic spikes without ever freezing the user\'s screen. But how do you fend off millions of malicious bot scraper requests at the front gate? Session twenty-eight: rate limiting and the token bucket.',
}

ORDER = [
    ("b0", "b0-hook.html", "b0_hook"),
    ("b1", "b1-broker.html", "b1_broker"),
    ("b2", "b2-lag.html", "b2_lag"),
    ("b3", "b3-bp.html", "b3_backpressure"),
    ("b4", "b4-dlq.html", "b4_dlq"),
    ("b5", "b5-rules.html", "b5_rules"),
    ("b6", "b6-teaser.html", "b6_teaser"),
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