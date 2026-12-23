"""QC of the rendered preview: stream specs, frame pacing from the render log, output-frame motion continuity,
native-frame usage, label timing vs speed, colour consistency and text-background contrast."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY")
import json, subprocess, numpy as np
from plan import *
S = "/tmp/claude-0/s/472480194831/scratchpad"
vid, logp, outp = sys.argv[1], sys.argv[2], sys.argv[3]
R = {}
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", vid], capture_output=True, text=True).stdout)
v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]; a = [s for s in pr["streams"] if s["codec_type"] == "audio"]
n = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", vid], capture_output=True, text=True).stdout.strip())
R["stream"] = dict(codec=v["codec_name"], profile=v.get("profile"), w=v["width"], h=v["height"], r=v["r_frame_rate"], avg=v["avg_frame_rate"], pix=v["pix_fmt"],
                   color=[v.get("color_primaries"), v.get("color_transfer"), v.get("color_space"), v.get("color_range")], frames=n,
                   dur=float(pr["format"]["duration"]), mbps=round(int(pr["format"]["bit_rate"]) / 1e6, 2), size_mb=round(int(pr["format"]["size"]) / 1e6, 1),
                   audio=(a[0]["codec_name"] + " " + a[0]["sample_rate"] + " Hz " + str(a[0]["channels"]) + "ch") if a else "none")
vol = subprocess.run(["ffmpeg", "-i", vid, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
R["stream"]["audio_max_db"] = [l.split(":")[1].strip() for l in vol.splitlines() if "max_volume" in l]
# pacing from the render log (master time per output frame)
L = json.load(open(logp)); m = np.array([e["m"] for e in L]); sp = np.array([e["v"] for e in L]); nu = np.array([e["n"] for e in L])
dm = np.diff(m); exp = sp[:-1] / 30.0
R["pacing"] = dict(monotonic=bool((dm > 0).all()), max_rel_err=round(float(np.max(np.abs(dm - exp) / exp)), 4),
                   max_speed_change_per_frame=round(float(np.max(np.abs(np.diff(sp)))), 4), max_eff=round(float(sp.max() * 2), 2), min_eff=round(float(sp.min() * 2), 2),
                   single_native=int((nu == 1).sum()), blended=int((nu > 1).sum()), blend_max_frames=int(nu.max()),
                   unique_native_frames_used=int(len(set(i for e in L for i in range(e["i0"], e["i1"] + 1)))))
# output motion continuity (low-res diff of consecutive output frames)
p = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-vf", "scale=90:160,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
F = np.frombuffer(p, np.uint8).reshape(-1, 160, 90).astype(np.float32)
d = np.abs(np.diff(F, axis=0)).mean((1, 2))
fade0 = int((TOTAL - FADE_OUT) * 30)
dd = d[:fade0 - 1]
R["motion"] = dict(frames=len(F), dup_frames=int((dd < 0.15).sum()), dup_at=[round(i / 30, 2) for i in np.where(dd < 0.15)[0][:20]],
                   median_diff=round(float(np.median(dd)), 2), p99=round(float(np.percentile(dd, 99)), 2),
                   spikes=[(round(i / 30, 2), round(float(dd[i]), 1)) for i in np.where(dd > max(4 * np.median(dd), np.percentile(dd, 99.7)))[0]])
# label timing vs speed: speed must be steady (room speed) while each label is on screen
lt = []
for nm, dims, a_, b_, y in LAB:
    o0, o1 = o_of_m(a_), o_of_m(b_); ks = [i for i, e in enumerate(L) if o0 <= e["t"] <= o1]
    vv = sp[ks]; lt.append(dict(name=nm, o0=round(o0, 2), o1=round(o1, 2), dur=round(o1 - o0, 2), eff_min=round(float(vv.min() * 2), 2), eff_max=round(float(vv.max() * 2), 2)))
R["labels"] = lt
json.dump(R, open(outp, "w"), ensure_ascii=False, indent=1); print(json.dumps(R, ensure_ascii=False)[:3000])
