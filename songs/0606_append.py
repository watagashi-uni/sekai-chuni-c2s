"""スーサイドパレヱド APPEND"""
from song import *
e = start()
# 9-11, 13-15: a held critical note in the middle with critical traces on it every 1/16 (nodes), while
# the other hand swings slides from side to side, each flicked up: as PJSK has them.
# 41-44: keys struck on both sides of the wide slide in the middle, overlapping it by a key or two:
# PJSK's own (one hand on the slide, the other striking); check.py lists them.
# 72.625, 72.75: a critical TAP flicked right (then left) with four critical traces flicked the same
# way 3 ticks apart, spreading to the edge: one fling of the hand, 0.03 s in all. The draft makes the
# traces a slide (sweeps()) but leaves out the TAP, as it was flicked: its head comes 3 ticks after the
# TAP on the same keys, two touches no hand can part, and the flick is gone. One slide from the TAP
# (ExTAP head) through the traces, flicked at its end: AUR, then AUL. The left hand flicked at 72.5 over
# 0-8, so the right takes 72.625 and each hand has 0.34 s between two AIRs.
for m, key, air in ((72.625, 7, 'AUR'), (72.75, 5, 'AUL')):
    head = e.note(m, key); l = e.long(m + 3/384, key)
    e.c.notes.remove(head)
    l.points = [(head.tick, head.cell, head.width, True), *((*q[:3], False) for q in l.points[:1]), *l.points[1:]]
    l.ex, l.air = True, air
save(e, 606, 32)
