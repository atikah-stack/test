import json
J = json.load(open('parts/part2v3.json'))
PT = J['PT']; ts = [0.8, 1.5, 2.6]
for c, s, d in J['scenes']:
    if c.startswith('p3lbl') and s > 3: ts.append(round(s + 1.3, 2))
    if c == 'p3spec': ts.append(round(s + 2.2, 2))
for st, d, f, ms, note in J['shots']:
    if st >= 3: ts.append(round(st + d * 0.55, 2))
    if f.endswith('.png') and st >= 3: ts.append(round(st + d - 0.4, 2))
caps = J['captions']
cap = lambda w: [s for s, t in caps if w in t][0]
ts += [round(cap('Tak perlu tambah') + 0.8, 2), round(cap('Apa-apa simpan') + 0.5, 2), round(cap('Min nak') + 0.6, 2),
       round(cap('tapi belum siap lagi dalaman') + 0.6, 2), round(cap('Kita pun ada') + 0.8, 2), round(cap('gosok baju') + 0.8, 2),
       round(cap('Masih tak siap lagi') + 0.4, 2), round(cap('Sebab saya suka aesthetic') + 0.8, 2), round(cap('sangat berpuas hati') + 1.0, 2),
       round(cap('boleh pilih Mahligai') + 0.8, 2), round(PT - 1.6, 2)]
out = []
for t in sorted(set(ts)):
    if not out or t - out[-1] > 0.6: out.append(t)
print(','.join(map(str, out)))
