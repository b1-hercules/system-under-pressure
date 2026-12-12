"""Sesi 25 VO-EN mux: silent master + vo/*.wav at timing.json starts -> renders/WIP/sesi-25-en.mp4 (+ audio-only mp3)."""
import json
import os
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "renders")
LOCAL_VIDEO = os.path.join(HERE, "renders", "master", "sesi-25-en-silent.mp4")
ROOT_VIDEO = os.path.join(R, "master", "sesi-25-en-silent.mp4")

if os.path.exists(LOCAL_VIDEO) and not os.path.exists(ROOT_VIDEO):
    os.makedirs(os.path.dirname(ROOT_VIDEO), exist_ok=True)
    shutil.copy2(LOCAL_VIDEO, ROOT_VIDEO)

VIDEO = ROOT_VIDEO if os.path.exists(ROOT_VIDEO) else LOCAL_VIDEO
OUT = os.path.join(R, "WIP", "sesi-25-en.mp4")
MP3 = os.path.join(R, "WIP", "sesi-25-en-audio.mp3")


def dur(p):
    return float(
        subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
            capture_output=True,
            text=True,
        ).stdout.strip()
    )


beats = json.load(open(os.path.join(HERE, "timing.json"), encoding="utf-8"))
vdur = dur(VIDEO)

# guard: no VO may run into the next beat
for a, b in zip(beats, beats[1:]):
    assert a["start"] + a["vo"] < b["start"], (a["id"], a["start"] + a["vo"], b["start"])

wavs = [os.path.join(HERE, "vo", f"{b['wav']}.wav") for b in beats]
inputs = ["-i", VIDEO] + [x for w in wavs for x in ("-i", w)]
f = [f"[{i + 1}:a]adelay={int(b['start'] * 1000)}|{int(b['start'] * 1000)}[a{i}]" for i, b in enumerate(beats)]
f.append(
    "".join(f"[a{i}]" for i in range(len(beats)))
    + f"amix=inputs={len(beats)}:duration=longest:normalize=0,apad=whole_dur={vdur}[aout]"
)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
subprocess.run(
    ["ffmpeg", "-y", "-v", "error"]
    + inputs
    + [
        "-filter_complex",
        ";".join(f),
        "-map",
        "0:v:0",
        "-map",
        "[aout]",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-ar",
        "48000",
        "-ac",
        "2",
        "-movflags",
        "+faststart",
        OUT,
    ],
    check=True,
)

subprocess.run(
    ["ffmpeg", "-y", "-v", "error", "-i", OUT, "-vn", "-c:a", "libmp3lame", "-b:a", "192k", MP3],
    check=True,
)

print("video", round(vdur, 2), "out", round(dur(OUT), 2), "mp3", round(dur(MP3), 2))
