"""Re-use a checked transcript for audio that did not change: words from OLD (mapped through source time) everywhere
except near the re-cut spots, where the fresh transcript of the new edit is used. Usage: old_tr old_part new_tr new_part out sig src_ranges"""
import json, sys
old_tr, old_part, new_tr, new_part, out, sig, ranges = sys.argv[1:8]
OS = json.load(open(old_part))['SEGS']; NS = json.load(open(new_part))['SEGS']
R = [tuple(map(float, r.split('-'))) for r in ranges.split(',')]
def n2s(t, S):
    for s, e, o in S:
        if o <= t < o + (e - s): return s + t - o
def s2n(x, S):
    for s, e, o in S:
        if s <= x < e: return o + x - s
fresh = lambda src: src is not None and any(a <= src <= b for a, b in R)
words = []
for w in json.load(open(old_tr))['words']:
    src = n2s(w['start'], OS)
    if src is None or fresh(src) or w['start'] < 2.9: continue
    ns = s2n(src, NS)
    if ns is None: continue
    words.append(dict(w, start=round(ns, 3), end=round(ns + w['end'] - w['start'], 3)))
for w in json.load(open(new_tr))['words']:
    if fresh(n2s(w['start'], NS)): words.append(w)
words.sort(key=lambda w: w['start'])
json.dump({"sig": sig, "words": words, "note": "old checked transcript re-timed + fresh words in " + ranges}, open(out, 'w'))
print(len(words), 'words')
