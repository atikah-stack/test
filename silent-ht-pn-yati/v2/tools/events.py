"""Overlay events (output seconds) for Pn. Yati."""
from plan import *
HOOK_Y = 300
INFO_Y = 1190
def events(safe=False):
    ev = [dict(type="hook", t0=HOOK_O[0], t1=HOOK_O[1], y=HOOK_Y, fo=0.45, l1="POV: TUAN RUMAH DAH", l2="TAK SABAR NAK RAYA!")]
    i0, i1 = o_of_m(INFO_M[0]), o_of_m(INFO_M[1])
    ev.append(dict(type="info", t0=round(i0, 3), t1=round(i1, 3), y=INFO_Y, fo=0.45, name="Pn. Yati", loc="Pasir Puteh, Kelantan",
                   items=[dict(icon="scan", v="1,794", l="KPS"), dict(icon="bed-double", v="4", l="Bilik Tidur"), dict(icon="bath", v="3", l="Bilik Air")]))
    for n, d, a, b, y in LAB:
        ev.append(dict(type="room", t0=round(o_of_m(a), 3), t1=round(o_of_m(b), 3), y=y, fo=0.4, name=n, dims=d))
    if safe: ev.append(dict(type="safe", t0=0, t1=TOTAL))
    return ev
