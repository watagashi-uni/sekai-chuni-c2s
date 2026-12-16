"""ULTIM@TE☆BE∀M!! APPEND"""
from song import *
e = start()


def calm(l, a, b):
    """A long note's path goes straight from measure a to b: the shaking between is an effect.
    The nodes shown in between stay, moved onto the straight path."""
    ta, tb = e.t(a), e.t(b)
    def at(t): return next((p for p in l.points if p[0] == t), None) or (t, *(round(v, 3) for v in l.at(t)), False)
    pa, pb = at(ta), at(tb)
    def on(p):
        f = (p[0] - ta) / (tb - ta)
        return (p[0], round(pa[1] + (pb[1] - pa[1]) * f), round(pa[2] + (pb[2] - pa[2]) * f), True)
    l.points = [p for p in l.points if p[0] < ta] + [pa] + [on(p) for p in l.points if ta < p[0] < tb and p[3]] + [pb] + [p for p in l.points if p[0] > tb]


def straight(l, cell, w):
    """A long note that only wobbles in place as one HOLD there."""
    l.kind, l.points = 'HLD', [(l.tick, cell, w, True), (l.last, cell, w, True)]


def heads(m):
    return [l for l in e.c.longs if l.tick == e.t(m)]


# 0, 88.125, 106.625: four flicks over the field (left, up, up, right) with three trace flicks up laid
# over them. Two hands, a half each, all four lifted; the traces are the same movement and go, and the
# keys they squeezed get their width back.
for m in (0, 88.125, 106.625):
    e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(m) and n.kind == 'FLK')]
    for key, cell in ((0, 0), (6, 4), (9, 8), (15, 12)): e.place(m, key, cell, 4)
# 86.25: the same, two flicks and a trace up over the whole field: the trace goes.
e.cut(86.25, 8)
# 3: two slides from the edges run into the middle and then shake over the whole field until they
# end at the edges flicking out: the shake is an effect, they go straight out. The trace flicks up
# over the ends are the same flick: no FLK on long-note tails.
for l in heads(3): calm(l, 3.5, 3.875)
e.cut(3.875, 4); e.cut(3.875, 12)
# 5-10.5: two slides shake every 1/16 on the critical slide in the middle and then, from 9, lie on
# the two side slides that start at 8.5. Under the others the whole way: they go.
for l in [l for l in heads(5) if len(l.points) > 100]: e.c.longs.remove(l)
# 9: the critical slide ends with a flick up, but both hands are on the side slides that pass over
# it there and sweep out to the edges: no AIR.
e.long(9, 8, end=True).air = ''
# 12.5-14.5, 28.96, 29.38, 70.25, 83.25: side slides whose edges saw or that jump to and fro every
# tick: straightened. 83.25: four slides over the field that swap places every 1/8 are a hand on
# each half, each its two keys held, still lifting the way they did.
# 12.78-14.5: they shake between two places a key apart; they stay in the inner one, where the keys
# between lie against them, and step out at the end.
for key, cell, end in ((1, 1, 0), (11, 12, 13)):
    l = e.long(12.5, key)
    l.points = [p for p in l.points if p[0] <= e.t(12.75)] + [(e.t(12.7812), cell, 3, False), (e.t(14.4375), cell, 3, False), (e.t(14.5), end, 3, True)]
straight(e.long(28.9583, 12), 11, 5)
straight(e.long(29.375, 1), 0, 5)
for cell in (8, 12): straight(e.long(70.25, cell), cell, 4)
for cell in (0, 4, 8, 12): straight(e.long(83.25, cell), cell, 4)
# 51.25-52: two slides a side that shake a key against each other (the zigzag outline of the shape):
# straight, each pair in one hand.
for l in heads(51.25): calm(l, 51.4375, 52)
# A critical trace that only marks the end of a slide: the hand is there already, and an ExTAP would
# have to be struck on the keys still held.
for m, *keys in ((12.5, 6, 9), (14.5, 1, 14), (29.25, 13), (29.625, 1), (60.75, 1), (64.75, 1, 14), (92.5, 14)):
    for key in keys: e.cut(m, key)
# 75.81-76: a stair of short holds, each ending under a narrower trace: tails, not FLKs.
for m, key in ((75.8125, 14), (75.875, 12), (75.9375, 8), (76, 5)): e.cut(m, key)
# 48: a trill between two slides that close in, 1/16 for a bar and a half: each hand holds its slide
# and the inner fingers trill against it (check.py's "narrow TAPs creep" is this; they alternate).
# 69.75: a trill of one-key notes in the middle, 0.1 s apart: as in PJSK.
# 49: the slides end flicking up and guides run from there down the stairs that follow. The stairs
# sweep the field three times, 0.04 s a step: both hands. No AIR lines; the guides only lead the hands.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(49)]
for key in (1, 14): e.long(49, key, end=True).air = 'AIR'
# 42.25: a guide with five traces on it, 0.06 s apart, after the critical slide sweeps left: the
# AIR SLIDE draft.py makes of it stands for the traces (compare.py lists three of them).
# 102.75: the two slides end at the edges as the wide critical slide starts between them; the trace
# flicks up on their ends cannot be lifted while the hands lie on that head: no FLK, no AIR.
e.cut(102.7526, 1); e.cut(102.7526, 14)
# 103.25-106.25: that slide widens to the whole field under full-width sweeps of TAPs, 0.04 s a step:
# both hands are in the sweeps, none is left to hold it. It lets go before they start (MarbleBlue.
# 93), and its flick up at the end (106.25) goes with it.
l = e.long(102.75, 8)
l.points = [p for p in l.points if p[0] < e.t(103.125)] + [(e.t(103.125), *(round(v) for v in l.at(e.t(103.125))), True)]
l.air = ''
# The short guides drawn on it (102.9-103.3) would stand alone among the sweeps: not drawn.
e.c.crushes = [z for z in e.c.crushes if not e.t(102.75) <= z.tick < e.t(104)]
# 110.875, the end: four flicks up, a critical trace in the gap between them, and guides that rise
# to the last beat. The trace is the same movement as the flicks: it goes, the keys beside it close
# the gap. The scroll leaps (10000x) right after, so the guides are never seen: no AIR lines, nothing drawn.
e.cut(110.875, 8)
e.place(110.875, 5, 4, 4); e.place(110.875, 10, 8, 4)
e.c.crushes = [z for z in e.c.crushes if not e.t(110.875) <= z.tick < e.t(111.3)]
save(e, 783, 38)
