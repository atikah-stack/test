"""QC on the delivered files (not on the plan)."""
import sys, json, subprocess, re, glob
sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/pylib")
import numpy as np
files=sys.argv[1:]; R={}
def run(c): return subprocess.run(c,capture_output=True,text=True)
for f in files:
    r={}
    j=json.loads(run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",f]).stdout)
    v=[s for s in j["streams"] if s["codec_type"]=="video"][0]; a=[s for s in j["streams"] if s["codec_type"]=="audio"][0]
    r["video"]=dict(codec=v["codec_name"],profile=v.get("profile"),level=v.get("level"),size=f'{v["width"]}x{v["height"]}',fps=v["r_frame_rate"],frames=v.get("nb_frames"),
                    pix=v["pix_fmt"],matrix=v.get("color_space"),trc=v.get("color_transfer"),prim=v.get("color_primaries"),range=v.get("color_range"),kbps=round(int(v["bit_rate"])/1000),dar=v.get("display_aspect_ratio"),sar=v.get("sample_aspect_ratio"))
    r["audio"]=dict(codec=a["codec_name"],sr=a["sample_rate"],ch=a["channels"],kbps=round(int(a["bit_rate"])/1000))
    r["duration"]=float(j["format"]["duration"]); r["size_MB"]=round(int(j["format"]["size"])/1e6,1)
    head=open(f,"rb").read(4096); r["faststart"]=head.find(b"moov")>=0 and (head.find(b"mdat")<0 or head.find(b"moov")<head.find(b"mdat"))
    e=run(["ffmpeg","-hide_banner","-i",f,"-af","ebur128=peak=true","-f","null","-"]).stderr
    r["LUFS"]=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1]); r["TP_dBFS"]=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",e)[-1])
    vd=run(["ffmpeg","-hide_banner","-i",f,"-af","volumedetect","-f","null","-"]).stderr
    r["max_volume"]=re.findall(r"max_volume: (-?[\d.]+)",vd)[0]
    bd=run(["ffmpeg","-hide_banner","-i",f,"-vf","blackdetect=d=0.02:pix_th=0.10","-an","-f","null","-"]).stderr
    r["black"]=re.findall(r"black_start:\S+ black_end:\S+",bd)
    fz=run(["ffmpeg","-hide_banner","-i",f,"-vf","freezedetect=n=0.0008:d=0.6","-an","-f","null","-"]).stderr
    r["freeze"]=re.findall(r"freeze_start: \S+|freeze_end: \S+",fz)
    R[f.split("/")[-1]]=r
# frame-difference spikes (glitch hunt) on the first file
p=subprocess.Popen(["ffmpeg","-v","error","-i",files[0],"-vf","scale=108:192,format=gray","-f","rawvideo","-"],stdout=subprocess.PIPE)
fr=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,192,108).astype(np.float32)
d=np.abs(np.diff(fr,axis=0)).mean((1,2)); top=np.argsort(d)[::-1][:12]
R["diff_spikes"]=[(round((int(i)+1)/30,3),round(float(d[i]),1)) for i in sorted(top)]
R["diff_median"]=round(float(np.median(d)),2); R["frames_decoded"]=len(fr)
print(json.dumps(R,indent=1))
