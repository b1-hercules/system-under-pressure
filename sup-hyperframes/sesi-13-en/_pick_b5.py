
import json, os, shutil, subprocess, whisper
D=r"D:/SYSTEM-UNDER-PRESSURE/sup-hyperframes/sesi-13-en"
src=D+"/vo-takes/b5_rto.t2.wav"; dst=D+"/vo/b5_rto.wav"
shutil.copy(src,dst)
m=whisper.load_model("small")
r=m.transcribe(dst,language="en",fp16=False,word_timestamps=True)
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",dst],capture_output=True,text=True).stdout)
W=json.load(open(D+"/vo/words-en.json",encoding="utf-8"))
W["b5_rto"]={"dur":round(dur,2),"words":[(round(w["start"],2),w["word"].strip()) for s in r["segments"] for w in s["words"]]}
json.dump(W,open(D+"/vo/words-en.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(W["b5_rto"]["dur"]," ".join(f"{w}@{t}" for t,w in W["b5_rto"]["words"]))
