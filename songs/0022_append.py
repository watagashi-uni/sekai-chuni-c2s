"""命に嫌われている。 APPEND"""
from song import *
e = start()
# 7.90625: four critical traces run right off the middle HOLD. The
# first extends four keys past its release. Start the swipe beside
# the held keys, without striking the HOLD again. The left hand stays.
e.swipe(7 + 29/32, 6, 'R')
e.place(7 + 29/32, 9, 8, 4)
# 8.75, 33.5, 36.25-36.75: a TAP and two traces 1/64 apart running off it to one side (or both): one
# swipe, TAP + FLKs (draft).
# 17-18.25, 19-20.25, 25-26.25, 27-28.25: a hold with guides on its edges and a trace on it every 1/8:
# a SLIDE with a node on each trace (draft); the edge guides are not drawn (a line along a long note).
# 24-24.25: a TAP at 8-11 with a guide that stays on its keys and a trace on it every 1/8 (0.15 s). The
# finger stays down from the TAP on (PJSK passes the traces under it); as TAP + two FLKs on the same keys
# it is a rub in place: one HOLD from the TAP to the last trace (the 0474 way).
e.cut(24, 9)
for m in (24.125, 24.25): e.cut(m, 9)
e.hold(24, 24.25, 8, 3)
# 41-47.75: a slide on each edge from 41, and two more from the middle at 43 and 45 sweeping out over
# them, while the middle is struck: each hand holds its side and takes the new head next to it, as in
# PJSK (check.py's notes on long notes are PJSK's own). The wide guide between them is not drawn.
# 58.75: a critical trace flicking up on the S-shaped slide as it passes the middle going right: the
# draft's FLK R is passed by the holding hand on its way, as PJSK's trace is.
# 73, 75: two critical holds in the left half (one hand, spread), the right hand holds a third and
# strikes beside it with its other fingers: PJSK's own (check.py's three long notes; hands.py passes).
# 80.75: guides that carry the four last holds on after their ends: a line behind a note (the 0465 way).
assert len([z for z in e.c.crushes if z.tick >= e.t(80.7)]) == 8
e.c.crushes = [z for z in e.c.crushes if z.tick < e.t(80.7)]

# 23 and 31: the short holds leave the outer hand free. Bring
# it back just as the other hand releases, twice on each side.
for m, x, y in ((23.375, 12, 9), (23.75, 11, 8), (31.375, 0, 4), (31.75, 0, 0)):
    e.line(m, x, m+.25, y)
# 33, 35 and 37: return to the pickup of each quick swipe.
# At 37 both left fingers rise together. Only the inner one lands.
e.line(33, 11, 33.375, 7)
e.line(35, 0, 35.375, 5)
e.line(37, 0, 37.375)
e.line(37, 4, 37.375, 5)
save(e, 22, 31)
