"""嬢王 APPEND"""
from song import *
e = start()
# 1.875: two taps, each with a trace on the same keys every 1/32 after it: short HOLDs (draft).
# 24-26: the right hand holds the middle for two bars and switches between short holds on either
# side of it; PJSK puts a trace flick over the middle and the side just let go (1 tick after that
# hold's end) on each switch. As a FLK it is a rub on held keys and on a tail, at the same instant
# as the next hold's head: the switch is that motion. The last one is a flick up as the holds end
# at 26: those two ends lift instead.
assert e.clear(24.2, 25.9, ('FLK',)) == 11
e.cut(26, 13)
for key in (12, 15): e.long(25.9974, key, end=True).air = 'AIR'
# 27.5: one tap whose slides fan out over the right side, shaking a key back and forth every 1/32: an
# effect, kept as PJSK draws it.
# 43: the edges are held by short holds 1/16 long every 1/8, each struck on a trace, while the middle is
# struck every 1/16: short HOLDs as PJSK has them, ExTAP heads (yellow), not one long one.
assert e.clear(43, 43.95, ('FLK',), keys=(0, 4)) + e.clear(43, 43.95, ('FLK',), keys=(12, 16)) >= 0
e.c.longs = [l for l in e.c.longs if not (e.t(43) <= l.tick < e.t(44) and (l.points[0][1] < 4 or l.points[0][1] >= 12))]
for k in range(8):
    for cell in (0, 12): e.hold(43 + k / 8, 43 + k / 8 + 1 / 16, cell, 4, ex=True)
# 53.75-56.5: holds under the two keys struck right after them: kept as wide as PJSK has them.
# 56.75-59.7: a full-width hold with the keys and shorter holds on top stays: whichever hand is not
# striking holds it on keys left free (check.py lists these keys on it).
# 66.83-67.75: two narrow traces 4 keys apart walking left and back, a key and a third every 0.1 s
# (a short hold under each step): two narrow SLIDEs, smooth, lifted where the full-width trace flicks up
# (the draft's go step by step, one onto the full-width trace).
e.c.longs = [l for l in e.c.longs if not (e.t(66.83) <= l.tick <= e.t(66.88) and l.kind == 'SLD')]
e.slide((66 + 10/12, 8, 3), (67 + 4/12, 0, 3, False), (67 + 8/12, 5.333, 3, False), (67.75, 5, 3), air='AIR')
e.slide((66.875, 12, 3), (67.375, 4, 3, False), (67.7083, 9.333, 3, False), (67.75, 9, 3), air='AIR')
# 77: three taps, each with a guide and traces creeping right together a key and a third every
# 1/16, then flicked up. Not AIR lines (they start on plain taps): three narrow SLIDEs (the left
# hand two of them, as it held two at 76.75), each lifted at the end.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(77)]
for key in (1, 5, 9): e.cut(77, key)
for key in (14, 6, 10): e.cut(77.25, key)
for cell in (0, 4, 8): e.slide((77, cell, 3), (77.25, cell + 5, 3), air='AIR')
# 80-80.75: the right hand's trace zigzags 1/32 apart from the tap at 12-16, left to 3 and back: dense
# flicks are hard to hit, so it is one SLIDE along the traces (nodes unseen), from the tap.
from draft import span
run = [n for n in load_pjsk(sys.argv[1]).notes if n.trace and e.t(80) < n.tick <= e.t(80.75) and n.cell + n.width > 2]
e.c.longs = [l for l in e.c.longs if not (e.t(80) <= l.tick < e.t(80.75) and l.kind == 'SLD')]   # the draft's two, cut at 80.5
e.slide((80, 12, 4), *((n.tick / 384, *span(n.cell, n.width), n.tick == run[-1].tick) for n in run))
# 88-89: a tap swept along into a hold: the rub reaches the hold's keys before its head.
for m, key in ((88.0625, 1), (88.3125, 13), (88.5625, 1), (88.8125, 13)): e.long(m, key).ex = True
# 104.75-105.5: guides that carry the last holds on after their ends: a line behind a note.
e.c.crushes = [z for z in e.c.crushes if not e.t(104.7) <= z.tick < e.t(105.6)]

# 61: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(61.75, 0, 61+11/12, 4)
save(e, 465, 36)
