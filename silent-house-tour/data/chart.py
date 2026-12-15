#!/usr/bin/env python3
"""Carta: aktiviti kamera asal vs kelajuan dicadangkan -> renders/fasa1/carta-speed-ramp.png"""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from scipy.ndimage import uniform_filter1d as uf
from plan import SEGS, SRC_DUR, frame_map
d = np.load('work/motion_src.npz'); t = d['t']; act = uf(d['diff'], 25)
uo, To, so = frame_map()
TXT, T2, GRID, S1 = '#191919', '#666666', '#e6e6e6', '#257de0'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': T2,
                     'xtick.color': T2, 'ytick.color': T2})
fig, (a1, a2) = plt.subplots(2, 1, figsize=(16, 6.4), sharex=True, gridspec_kw={'height_ratios': [1, 1.3], 'hspace': 0.12})
shade = {'GER': '#efefef', 'MATI': '#d9d9d9'}
for ax in (a1, a2):
    for i, (t0, sp, z, _) in enumerate(SEGS):
        t1 = SEGS[i + 1][0] if i + 1 < len(SEGS) else SRC_DUR
        if z in shade: ax.axvspan(t0, t1, color=shade[z], lw=0, zorder=0)
    ax.grid(axis='y', color=GRID, lw=0.8); ax.set_axisbelow(True)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
a1.plot(t, act, color=S1, lw=1.6); a1.set_ylabel('Perubahan imej\n(purata 1 s)')
a1.set_title('Silent House Tour: aktiviti kamera asal vs kelajuan main balik dicadangkan', loc='left', color=TXT, fontsize=13, pad=10)
a2.plot(To, so, color=S1, lw=2)
a2.set_ylim(0.8, 3.45); a2.set_yticks([1, 2, 3]); a2.set_yticklabels(['1.0x', '2.0x', '3.0x'])
a2.set_ylabel('Kelajuan dicadangkan'); a2.set_xlabel('Masa rakaman asal (s)')
a2.set_xlim(0, SRC_DUR); a2.set_xticks(range(0, 300, 20))
lab = [(0, 'Eksterior'), (35, 'Pintu'), (46, 'R. tamu'), (74, 'Bilik 1'), (91, 'B.air 1'), (127.8, 'Bilik 2'), (147, 'B.air 2'),
       (192.6, 'Bilik 3'), (208.6, 'Bilik 4'), (223.2, 'B.air 3'), (239.7, 'Dapur'), (269.3, 'Stor'), (284.5, 'Penutup')]
for x, l in lab: a2.text(x + 0.6, 3.3, l, fontsize=8.5, color=TXT, va='center')
a1.legend(handles=[Patch(color='white', ec=GRID, label='Pameran ruang / detail (1.0x)'),
                   Patch(color=shade['GER'], label='Bergerak antara ruang (2.0-3.0x)'),
                   Patch(color=shade['MATI'], label='Dinding kosong / tiada maklumat')], loc='upper left', ncol=3, frameon=False, fontsize=9)
fig.text(0.99, 0.0, f'Asal {SRC_DUR:.1f} s  ->  anggaran akhir {len(uo)/25:.1f} s', ha='right', color=T2, fontsize=10)
fig.savefig('renders/fasa1/carta-speed-ramp.png', dpi=130, bbox_inches='tight', facecolor='white')
