"""Gimme more! APPEND"""
from song import *
e = start()
from draft import drawing

# 3-4, 39-42, 51, 55: leave the lettering on the long notes. At 4.375
# the trace covers the released part of the hold as the other hand starts
# its neighbour. At 34.75 and 36.75 one trace spans both unjudged ends.
# All three releases are already covered by the held fingers.
for m, key in ((4.375, 10), (34.75, 2), (36.75, 12)):
    e.cut(m, key)
# 13-18, 46, 47.625 and 53.25: a critical tap is the entire head of
# each headless strip. Start once with an ExTAP, keeping the short holds,
# shaking sides and curves separate.
for m, keys in ((13.25, [3]), (13.75, [3]), (14.25, [8]), (14.75, [3]),
                (15.25, [8]), (15.75, [8]), (16.25, [5]), (16.75, [5]),
                (17, [9]), (17.25, [5]), (17.75, [4]), (18, [3]), (18.25, [5]),
                (46, [0, 13]), (47.625, [0, 12]), (53.25, [3, 8])):
    for key in keys:
        n = e.note(m, key, ('CHR',))
        l = e.long(m, key)
        assert l.points[0][1:3] == (n.cell, n.width) and not n.air
        e.c.notes.remove(n)
        l.ex = True
# 17.5, 18.5: both holds flick inwards across one wide trace into the
# shaking slide six ticks later. Stay on the ground and catch its yellow
# head on the trace instead of lifting both hands for 0.030 s.
for m in (17.5, 18.5):
    for key in (1, 12):
        e.long(m, key, end=True).air = ''
    l = e.long(m + 6/384, 6)
    l.points.insert(0, (e.t(m) + 3, 3, 10, True))
    l.ex = True
# 21.375: the two palms cover the middle slide and both sides of the
# full-width trace. Keep all three branches through the simultaneous lift.
# 42.25: traces on the unjudged tails are the release. The next inward
# trace starts both branches, as on the two repeats half a bar apart.
e.cut(42.25, 1)
e.cut(42.25, 12)
for l in e.c.longs:
    if l.tick == e.t(42.25) + 3:
        l.ex = True
# 43.625 and 43.75: each pair of edge traces converges on a critical
# upward trace in six ticks. Catch the first return on the ground and
# lift on the last one (only 0.244 s apart). Keep both edge swipes.
e.add('CHR', 43.640625, 3, 10)
e.note(43.75, 1, ("FLK",)).flick = "R"
e.note(43.75, 12, ("FLK",)).flick = "L"
e.cut(43.7578125, 6)
e.add('CHR', 43.765625, 3, 10, air='AIR')
# 53.25: three unjudged strokes form a small figure on the two holds.
# Draw the strokes as trails instead of requiring two extra presses.
e.drop(53.28125, 7)
e.drop(53.3046875, 9)
ink = [l for l in load_pjsk(sys.argv[1]).longs if e.t(53.25) < l.tick < e.t(53.375)
       and l.kind != 'GUIDE' and not l.head and not l.end]
assert len(ink) == 3
e.c.crushes.extend(drawing(ink))
# 53.375: both critical traces are the ends of those holds. 53.75:
# the full-width up trace lifts the two outside holds together.
for key in (4, 9):
    e.cut(53.375, key)
e.cut(53.75, 6)
for key in (1, 14):
    e.long(53.75, key, end=True).air = 'AIR'
# 55.375 and 55.5: each middle tap feeds two unjudged arcs. Strike both
# yellow heads together and keep the separate short holds at the edges.
for m in (55.375, 55.5):
    e.cut(m, 8)
    for l in e.c.longs:
        if l.tick == e.t(m) and l.kind == 'SLD':
            l.ex = True
# 55.75: three upward traces at the widening slide's end and two more a
# tick later are one full-width lift. Keep the JUMP drawing under it.
e.clear(55.75, 55.76, ('FLK',))
e.long(55.75, 8, end=True).air = 'AIR'

# m19: two slides meet at the right edge. The right hand
# stays there through a trace-headed hold while the left
# releases its branch to play the three separate taps.
# End the unjudged left tip two ticks early so the reader
# cannot attach the continuation to the wrong branch.
left = e.long(19.375, 8)
left.points[-1] = (e.t(19.5)-2, 9, 6, True)
right = e.long(19.4375, 13)
tail = e.long(19.5, 10)
right.points.append(tail.points[-1])
e.c.longs.remove(tail)

# 26, 28 and 45: bring both hands in from the outer lifts to the
# narrower chord.
for m, x, y in ((26.25, 0, 4), (26.25, 12, 8), (28.25, 0, 4), (28.25, 12, 8), (45.25, 0, 4),
                (45.25, 11, 8)):
    e.line(m, x, m+0.125, y)
# 49: sustain the central flick over the rest and land on the tap.
e.line(49.75, 5, 49.875, 4)
save(e, 756, 29)
