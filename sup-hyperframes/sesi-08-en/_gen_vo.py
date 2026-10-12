"""Sesi 08 VO-EN: Mimo v2.5-TTS (Chloe), 3 takes per beat, best take picked by Whisper match.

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

# Translation of the approved Sesi 08 VO-ID script.
T = {
    "b0_scaleup": "When your app starts slowing down because it's flooded with users, almost everyone has the same first reflex. "
                  "Buy a bigger server. "
                  "Double the processor, to thirty two cores. Double the memory, to sixty four gigabytes. "
                  "This is called vertical scaling, or scale up. "
                  "It's the easiest way, because the app doesn't need to change at all.",
    "b1_wall": "But this trick has a hard limit. You can't keep growing one physical machine forever. "
               "At the top end, heat and the physics of silicon get in the way. "
               "You can't buy a single processor that runs at fifty gigahertz. "
               "At some point, even the biggest server in the world still isn't strong enough to handle your traffic.",
    "b2_cost": "The second problem is price. "
               "A machine with double the specs doesn't cost double. "
               "In the monster class, the price can jump ten to twenty times, "
               "because of very complex multi socket motherboards. "
               "At that point, growing a single machine is the most wasteful way to burn your infrastructure budget.",
    "b3_spof": "Even scarier is the risk of it dying. "
               "If your whole system lives on one giant server, "
               "and one night its motherboard or memory fails... "
               "your entire business goes down, one hundred percent. No backup. "
               "This is called a single point of failure.",
    "b4_scaleout": "The real answer is horizontal scaling, or scale out. "
                   "Instead of hunting for one monster supercomputer, we use four, or ten ordinary, mass produced servers. "
                   "They're much cheaper. "
                   "And in theory, you can keep adding capacity, with no ceiling.",
    "b5_survive": "The biggest win is surviving disasters. "
                  "If one of the four servers suddenly burns out, "
                  "the other three keep standing, and keep serving users. "
                  "Your system doesn't go fully down. Capacity just drops for a while, until a new server boots up.",
    "b6_cliff": "But horizontal scaling creates a new problem, one we've never faced before. "
                "If there are now four identical server doors... "
                "who stands at the front, deciding which visitor goes to which server? "
                "We'll answer that in session nine.",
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
