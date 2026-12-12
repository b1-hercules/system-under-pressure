"""Sesi 28 EN mux script.
Muxes VO beats onto renders/sesi-28-en.mp4
Output: renders/WIP/sesi-28-en.mp4 + renders/WIP/sesi-28-en-audio.mp3
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

VIDEO = os.path.join(ROOT, "renders", "WIP", "sesi-28-en.mp4")
OUT_TMP = os.path.join(ROOT, "renders", "WIP", "_tmp-mux.mp4")
OUT_MP4 = os.path.join(ROOT, "renders", "WIP", "sesi-28-en.mp4")
OUT_MP3 = os.path.join(ROOT, "renders", "WIP", "sesi-28-en-audio.mp3")

TIMING = json.load(open(os.path.join(HERE, "timing.json"), encoding="utf-8"))

# Get video duration from ffprobe
r = subprocess.run(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration",
     "-of", "default=noprint_wrappers=1:nokey=1", VIDEO],
    capture_output=True, text=True
)
vdur = float(r.stdout.strip())
print(f"Video duration: {vdur}s")

# Build ffmpeg command
inputs = ["-i", VIDEO]
for b in TIMING:
    wav = os.path.join(HERE, "vo", f"{b['wav']}.wav")
    inputs += ["-i", wav]

filters = []
for i, b in enumerate(TIMING):
    delay_ms = int(b["start"] * 1000)
    filters.append(f"[{i+1}:a]adelay={delay_ms}|{delay_ms}[a{i}]")

mix_inputs = "".join(f"[a{i}]" for i in range(len(TIMING)))
filters.append(
    f"{mix_inputs}amix=inputs={len(TIMING)}:duration=longest:normalize=0,"
    f"apad=whole_dur={vdur}[aout]"
)

# Check no beat overlaps
for i in range(len(TIMING) - 1):
    end_i = TIMING[i]["start"] + TIMING[i]["vo"]
    start_next = TIMING[i + 1]["start"]
    assert end_i <= start_next + 0.01, f"Beat {i} ends at {end_i} but beat {i+1} starts at {start_next}"
    print(f"  b{i}: {TIMING[i]['start']}+{TIMING[i]['vo']}={round(end_i,2)} -> b{i+1}: {start_next} (gap {round(start_next-end_i,2)}s)")

os.makedirs(os.path.join(ROOT, "renders", "WIP"), exist_ok=True)

cmd = (
    ["ffmpeg", "-y"] + inputs +
    ["-filter_complex", ";".join(filters),
     "-map", "0:v:0", "-map", "[aout]",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
     "-movflags", "+faststart", OUT_TMP]
)

print(f"\nMuxing to {OUT_MP4}...")
subprocess.run(cmd, check=True)

os.replace(OUT_TMP, OUT_MP4)

# Extract audio-only mp3
print(f"Extracting {OUT_MP3}...")
subprocess.run(
    ["ffmpeg", "-y", "-i", OUT_MP4, "-vn", "-c:a", "libmp3lame", "-b:a", "192k", OUT_MP3],
    check=True
)

# Verify
print("\n=== VERIFY ===")
subprocess.run(
    ["ffprobe", "-v", "error", "-show_entries",
     "format=duration,size",
     "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
     "-of", "default=noprint_wrappers=1", OUT_MP4]
)

print("\n=== VOLUME DETECT ===")
subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", OUT_MP4, "-af", "volumedetect", "-f", "null", "-"],
    capture_output=False
)

print("\nDone!")