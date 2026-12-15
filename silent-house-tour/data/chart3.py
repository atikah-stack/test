#!/usr/bin/env python3
"""Carta Fasa 2C: kelajuan plan2 (2B) vs plan3 (2C) + perbandingan durasi -> renders/fasa2c/carta-speed-ramp-2C.png"""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import plan, plan2, plan3
u2, T2_, s2 = plan2.frame_map(); u3, T3, s3 = plan3.frame_map()
d0 = plan3.SRC_DUR; d1 = len(plan.frame_map()[0]) / 25; d2 = len(u2) / 25; d3 = len(u3) / 25
TXT, T2, GRID, S1, S0 = '#191919', '#666666', '#e6e6e6', '#257de0', '#9aa3ad'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.edgecolor': GRID, 'axes.labelcolor': T2,
                     'xtick.color': T2, 'ytick.color': T2})
fig = plt.figure(figsize=(16, 8.6))
gs = fig.add_gridspec(2, 1, height_ratios=[2.3, 1], hspace=0.62)
a1, a2 = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
# kawasan dipercepat (plan3 > plan2) dilorek
g = np.linspace(0, d0, 6000)
sp2 = np.interp(g, T2_, s2); sp3 = np.interp(g, T3, s3)
a1.fill_between(g, sp2, sp3, where=sp3 > sp2 + 0.05, color='#d6e8fb', lw=0, zorder=1, label='Dipercepat dalam 2C')
a1.plot(T2_, s2, color=S0, lw=1.4, zorder=2, label=f'Fasa 2B (plan2) - {d2:.2f} s')
a1.plot(T3, s3, color=S1, lw=2, zorder=3, label=f'Fasa 2C (plan3) - {d3:.2f} s')
for t0, sp, z, d, lab in plan3.SEGS:
    if lab:
        short = (lab.replace('BILIK TIDUR UTAMA', 'B.UTAMA').replace('BILIK TIDUR ', 'BT').replace('BILIK AIR ', 'BA')
                 .replace('RUANG ', 'R.'))
        a1.text(t0 + 0.4, 5.45, short, fontsize=8, color=TXT, rotation=90, va='bottom', ha='left')
a1.axvspan(0, 14.0, color='#fff3d6', lw=0, zorder=0)
a1.text(0.6, 4.6, 'Rizab hook &\nmaklumat\nhartanah', fontsize=8, color=T2)
a1.axvspan(290, d0, color='#fff3d6', lw=0, zorder=0)
a1.text(290.4, 4.6, 'Rizab\npenutup', fontsize=8, color=T2)
a1.set_ylim(0.6, 5.3); a1.set_yticks([1, 2, 3, 4, 5]); a1.set_yticklabels(['1.0x', '2.0x', '3.0x', '4.0x', '5.0x'])
a1.set_xlim(0, d0); a1.set_xticks(range(0, 300, 20))
a1.set_ylabel('Kelajuan main balik'); a1.set_xlabel('Masa rakaman asal (s)')
a1.grid(axis='y', color=GRID, lw=0.8); a1.set_axisbelow(True)
for s in ('top', 'right'): a1.spines[s].set_visible(False)
a1.set_title('Speed ramp Fasa 2C vs Fasa 2B (maks 5.0x) mengikut masa rakaman asal', loc='left', color=TXT, fontsize=13, pad=70)
a1.legend(loc='lower left', bbox_to_anchor=(0, -0.30), ncol=3, frameon=False, fontsize=9)

names = ['Rakaman asal', 'Fasa 1 (maks 3x)', 'Fasa 2B (maks 5x)', 'Fasa 2C (maks 5x)']
vals = [d0, d1, d2, d3]; y = np.arange(4)[::-1]
a2.barh(y, vals, color=[S0, S0, S0, S1], height=0.58)
fmt = lambda v: f'{int(v // 60)}:{v % 60:05.2f}'
for yy, v in zip(y, vals):
    a2.text(v + 3, yy, f'{fmt(v)}  ({v / d0 * 100:.0f}%)', va='center', color=TXT, fontsize=10)
a2.axvspan(165, 180, color='#eef5fd', lw=0, zorder=0)
a2.text(172.5, 3.62, 'Sasaran 2:45-3:00', ha='center', color=T2, fontsize=8.5)
a2.set_yticks(y); a2.set_yticklabels(names, color=TXT)
a2.set_xlim(0, 340); a2.set_xticks(range(0, 330, 30)); a2.set_xticklabels([f'{v // 60}:{v % 60:02d}' for v in range(0, 330, 30)])
a2.set_xlabel('Durasi (min:s)'); a2.set_ylim(-0.6, 3.9)
a2.grid(axis='x', color=GRID, lw=0.8); a2.set_axisbelow(True)
for s in ('top', 'right'): a2.spines[s].set_visible(False)
a2.set_title('Perbandingan durasi', loc='left', color=TXT, fontsize=13)
os.makedirs('renders/fasa2c', exist_ok=True)
fig.savefig('renders/fasa2c/carta-speed-ramp-2C.png', dpi=130, bbox_inches='tight', facecolor='white')
print(d0, d1, d2, d3)
