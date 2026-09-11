"""Renumber SESI 23-31 -> 25-34 (naik 2) supaya slot 23, 24, 31 bebas utk sesi baru.

Urutan: folder digeser MUNDUR dari nomor terbesar supaya tidak tabrakan.
Isi file ikut ditulis ulang (placeholder supaya tidak chain-replace).
"""
import os, re, subprocess

ROOT = "D:/SYSTEM-UNDER-PRESSURE"
os.chdir(ROOT)

MAP = {23: 25, 24: 26, 25: 27, 26: 28, 27: 29, 28: 30, 29: 32, 30: 33, 31: 34}
OLD = sorted(MAP, reverse=True)  # 31 ... 23

# --- Tahap A: pindahkan folder ---
for o in OLD:
    n = MAP[o]
    src, dst = f"Claude outputs/SESI {o:02d}", f"Claude outputs/SESI {n:02d}"
    assert os.path.isdir(src), f"missing {src}"
    subprocess.run(["git", "mv", src, dst], check=True)
    print(f"folder  SESI {o:02d} -> SESI {n:02d}")

# --- Tahap B: rename file di dalam folder ---
for o in OLD:
    n = MAP[o]
    d = f"Claude outputs/SESI {n:02d}"
    for fn in sorted(os.listdir(d)):
        nf = fn.replace(f"SESI {o:02d}", f"SESI {n:02d}")
        if nf != fn:
            subprocess.run(["git", "mv", os.path.join(d, fn), os.path.join(d, nf)], check=True)
            print(f"   file  {fn} -> {nf}")

# --- Tahap C: tulis ulang isi ---
RANGE_FIX = [("Sesi 22\u201328", "Sesi 22\u201331"), ("SESI 22 - 28", "SESI 22 - 31"),
             ("Sesi 22-28", "Sesi 22-31")]

def fix(text):
    for a, b in RANGE_FIX:
        text = text.replace(a, b)
    for o in OLD:
        text = text.replace(f"SESI {o:02d}", f"@@SESI{MAP[o]}@@")
        text = text.replace(f"Sesi {o:02d}", f"@@Sesi{MAP[o]}@@")
    text = re.sub(r"@@SESI(\d+)@@", lambda m: f"SESI {m.group(1)}", text)
    text = re.sub(r"@@Sesi(\d+)@@", lambda m: f"Sesi {m.group(1)}", text)
    return text

for o in OLD:
    n = MAP[o]
    d = f"Claude outputs/SESI {n:02d}"
    for fn in sorted(os.listdir(d)):
        p = os.path.join(d, fn)
        if not os.path.isfile(p) or not fn.endswith((".md", ".html")):
            continue
        raw = open(p, "rb").read()
        try:
            t = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        nt = fix(t)
        if nt != t:
            open(p, "wb").write(nt.encode("utf-8"))
            print(f"   isi   {os.path.basename(p)} ({t.count('SESI')+t.count('Sesi')} ref)")

print("\nSELESAI. Folder hasil:")
for f in sorted(os.listdir("Claude outputs")):
    if f.startswith("SESI"):
        print("  ", f)
