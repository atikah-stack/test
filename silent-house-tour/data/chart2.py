#!/usr/bin/env python3
"""Carta v2: speed ramp adaptif 1.0-5.0x (plan2) + perbandingan durasi -> renders/fasa1b/carta-speed-ramp-v2.png"""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import plan, plan2
uo, To, so = plan2.frame_map()
d1 = len(plan.frame_map()[0]) / 25; d2 = len(uo) / 25; d0 = plan2.SRC_DUR
TXT, T2, GRID, S1, S0 = '#191919', '#666666', '#e6e6e6', '#257de0', '#9aa3ad'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': T2,
                     'xtick.color': T2, 'ytick.color': T2})
fig = plt.figure(figsize=(16, 8.2))
gs = fig.add_gridspec(2, 1, height_ratios=[2.3, 1], hspace=0.55)
a1, a2 = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
shade = {'GER': '#efefef', 'MATI': '#d9d9d9'}
S = plan2.SEGS
for i, (t0, sp, z, _, lab) in enumerate(S):
    t1 = S[i + 1][0] if i + 1 < len(S) else d0
    zz = 'MATI' if sp >= 4 else ('GER' if sp >= 2 else None)
    if zz: a1.axvspan(t0, t1, color=shade[zz], lw=0, zorder=0)
    if lab:
        short = (lab.replace('BILIK TIDUR UTAMA', 'B.UTAMA').replace('BILIK TIDUR ', 'BT').replace('BILIK AIR ', 'BA')
                 .replace('RUANG ', 'R.').replace('?', '*'))
        a1.text(t0 + 0.4, 5.55, short, fontsize=8, color=TXT, rotation=90, va='bottom', ha='left')
a1.plot(To, so, color=S1, lw=2, zorder=3)
a1.set_ylim(0.6, 5.3); a1.set_yticks([1, 2, 3, 4, 5]); a1.set_yticklabels(['1.0x', '2.0x', '3.0x', '4.0x', '5.0x'])
a1.set_xlim(0, d0); a1.set_xticks(range(0, 300, 20))
a1.set_ylabel('Kelajuan main balik'); a1.set_xlabel('Masa rakaman asal (s)')
a1.grid(axis='y', color=GRID, lw=0.8); a1.set_axisbelow(True)
for s in ('top', 'right'): a1.spines[s].set_visible(False)
a1.set_title('Speed ramp adaptif v2 (maks 5.0x) mengikut masa rakaman asal', loc='left', color=TXT, fontsize=13, pad=74)
a1.legend(handles=[Patch(color='white', ec=GRID, label='Segmen 1.0x (ruang, detail, pintu sempit)'),
                   Patch(color=shade['GER'], label='Segmen 2.0-3.0x (pan, laluan, keluar bilik)'),
                   Patch(color=shade['MATI'], label='Segmen 4.0-5.0x (koridor, dinding kosong, jalan berulang)')],
          loc='lower left', bbox_to_anchor=(0, -0.30), ncol=3, frameon=False, fontsize=9)
fig.text(0.82, 0.355, '* label perlu pengesahan klien', color=T2, fontsize=8.5)

names = ['Rakaman asal', 'Fasa 1 (maks 3.0x)', 'v2 adaptif (maks 5.0x)']
vals = [d0, d1, d2]
y = np.arange(3)[::-1]
a2.barh(y, vals, color=[S0, S0, S1], height=0.56)
fmt = lambda v: f'{int(v // 60)}:{v % 60:04.1f}'
for yy, v in zip(y, vals):
    a2.text(v + 3, yy, f'{fmt(v)}  ({v:.1f} s, {v / d0 * 100:.0f}%)', va='center', color=TXT, fontsize=10)
a2.axvspan(150, 180, color='#eef5fd', lw=0, zorder=0)
a2.text(165, 2.62, 'Sasaran 2:30-3:00 (tidak dipaksa)', ha='center', color=T2, fontsize=8.5)
a2.set_yticks(y); a2.set_yticklabels(names, color=TXT)
a2.set_xlim(0, 340); a2.set_xticks(range(0, 330, 30)); a2.set_xticklabels([fmt(v)[:-2] for v in range(0, 330, 30)])
a2.set_xlabel('Durasi (min:s)'); a2.set_ylim(-0.6, 2.9)
a2.grid(axis='x', color=GRID, lw=0.8); a2.set_axisbelow(True)
for s in ('top', 'right'): a2.spines[s].set_visible(False)
a2.set_title('Perbandingan durasi', loc='left', color=TXT, fontsize=13)
fig.savefig('renders/fasa1b/carta-speed-ramp-v2.png', dpi=130, bbox_inches='tight', facecolor='white')
print(d0, d1, d2)
