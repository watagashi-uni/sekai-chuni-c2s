"""Supernova APPEND"""
from song import *
e = start()
# 13.5-15.5: the long curves converge as each short hold ends.
# One hand can cover both strips for the lift, then hand one back
# before they diverge. Keep the three original upward releases.
for m, key in ((13.5, 4), (14.5, 10), (15.5, 4)):
    e.long(m, key, end=True).air = 'AIR'
# 17-18, 25.75 and 40.75: wide taps over the outer strips are
# intentional. Keep their full widths and the effect on each edge.
# 21, 27, 43: both curves meet and fan out again over four traces
# per hand, 0.024 s apart. Run through them in one motion and put
# each outward flick on its own edge, keeping the turn visible.
for m in (21, 27, 43):
    assert e.clear(m + .21, m + .26, ('FLK',)) == 6
    for key, a, way in ((0, (4, 3, 1, 0), 'AUL'), (11, (8, 9, 11, 12), 'AUR')):
        l = e.long(m, key)
        t = l.last
        l.points.extend((t + i*4, x, 4, i == 4) for i, x in enumerate(a, 1))
        l.air = way
# 21.5 and 43.5: the short branch leaves the same keys as the main
# slide. Give it a yellow head so one press starts both curves.
for m in (21.5, 43.5):
    e.long(m + .25, 9 if m < 30 else 6, end=True).ex = True
# 37: the swipe arrives at the right edge in 0.048 s. Protect the
# slide head so the last FLK can run into it.
e.long(37 + 1/48, 13).ex = True
# 55: both hands flick out into guides that span the final rest.
# Carry them into the air along the two original paths, replacing
# the grey trails. There is no landing note.
assert len(e.c.crushes) == 2 and all(z.tick == e.t(55) for z in e.c.crushes)
e.c.crushes.clear()
e.kind(55, 9, 'CHR')
for key, edge in ((6, 0), (9, 14)):
    e.line(55, key, 55.75)
    e.c.lines[-1].points[-1] = (e.t(55.75), edge, 2, 5., True)

# 23 and 45: open out from the paired flicks to the next chord.
for m, x, y in ((23.75, 5, 0), (23.75, 9, 12), (45.75, 4, 0), (45.75, 8, 12)):
    e.line(m, x, m+0.125, y)
# 29: carry the right slide release straight up to the next tap.
e.line(29.25, 12, 29.5, 12)
# 41: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((41.5, 0, 5), (41.75, 8, 8)):
    e.line(m, x, m+0.125, y)
save(e, 457, 27)
