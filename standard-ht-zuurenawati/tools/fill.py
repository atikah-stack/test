import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from rooms import ROOMS; from plan import HERO, RAMP; from src import PTS, idx_of_E
import subprocess
NOTE={1:"Zon A. Porch beratap luas, kipas siling. Dilawati semula E 67.5–74.5 (keluar dari bilik kucing)",
2:"Zon B. Pintu sisi dari porch; tingkap besar bergril; presenter tunjuk ruang. Keluar ke porch E 68–70",
3:"Bilik kecil kosong di belakang pintu coklat, tingkap kecil tinggi. Saiz kecil padan 6’×5’, tiada rak/stor jelas",
4:"Lobi kecil dengan pintu kaca & suis. Tiada mesin basuh/paip dobi kelihatan, jadi padanan lemah",
5:"Tandas duduk, rain shower, jubin herringbone. Jelas",
6:"Ruang terbuka berbumbung jaring/gril di belakang pintu gelangsar hitam. Padan 'courtyard', ukuran tidak dapat disahkan visual",
7:"Chandelier bulat, wall washer, siling berlapis. Pandangan panjang lagi pada E 104.5–108.5",
8:"Lantai rupa kayu (berbeza dengan jubin lain), 2 tingkap. Ada binaan putih rendah E 94.5–95.5 (mungkin tempat wuduk, belum disahkan)",
9:"Bilik air kecil: tandas, singki, cermin melengkung, rain shower",
10:"Bilik tidur, pintu hitam, tingkap kanan. Dibezakan dengan BT2 hanya melalui turutan",
11:"Ruang besar dengan pintu kaca/tingkap besar & pintu coklat ke BT2. Boleh jadi ruang keluarga atau lorong lebar",
12:"Bilik tidur dengan tingkap besar; ada pergerakan kasar E 124–126",
13:"Bilik air en-suite BT2: rain shower, jubin corak, tandas",
14:"Chandelier kedua, ruang terbuka besar. Ukuran 12’×21’ munasabah",
15:"Kabinet tinggi putih, ketuhar & microwave terbina, kaunter hitam. Jelas",
16:"Hood, singki bawah tingkap, pintu belakang hitam berkunci digital, jubin herringbone E 153–155.5",
17:"Lantai kelabu, beberapa soket dinding. Tiada mesin basuh kelihatan, jadi padanan lemah",
18:"Bilik kecil di belakang pintu coklat; whip pan teruk selepasnya (E 162.5–164). Padanan lemah",
19:"Bilik besar, 2 tingkap, alkov dengan kipas dinding E 172–176.5 (tidak tersenarai)",
20:"Tab mandi bebas, dinding herringbone hitam, pancuran kaca. Goyang pada E 192–196",
21:"Bilik terakhir, tingkap besar, kipas. Padan 'mini office' ikut turutan; tiada perabot pejabat"}
rows=[]
for no,name,dim,e0,e1,c in ROOMS:
    Rh,Lh=HERO[no]; i=int(round(Rh*25)); j=int(round((Rh+Lh)*25))
    rows.append(f"| {no} | {name.title()} | {dim} | {e0:.1f}–{e1:.1f} | {idx_of_E(e0)/25:.1f}–{idx_of_E(e1)/25:.1f} | {PTS[i]:.1f}–{PTS[j]:.1f} | **{c}** | {NOTE[no]} |")
edl=open("../edl.md").read()
main=edl.split("\nDUR")[0]; dur=float(edl.split("\nDUR ")[1].split("\n")[0])
rem=edl.split("REMOVED:\n")[1].split("\n\nSUBS:")[0]; subs=edl.split("SUBS:\n")[1].strip()
def mmss(t): return f"{int(t//60)}:{t%60:04.1f}"
t=open("../phase2_tpl.md").read()
t=t.replace("{MAP}","\n".join(rows)).replace("{EDL}",main.strip()).replace("{REMOVED}",rem.strip()).replace("{SUBS}",subs)
t=t.replace("{DUR}",f"{mmss(dur)} ({dur:.1f} s)").replace("{TOUR}",f"{dur-27.73:.1f} s").replace("{RAMP}",str(RAMP)).replace("{OFFA}","124.49")
open("/home/user/test/standard-ht-zuurenawati/PHASE2-PELAN-EDITING.md","w").write(t); print(len(t), mmss(dur))
