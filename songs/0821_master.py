"""デイバイデイズ MASTER"""
from song import *
e = start()
e.ground()
e.flow()


def sweep_in(m, x, ticks, y, tail=False):
    """A short sweep into a trace head, as one strip. The traces on its way
    are on the strip; a flick of the other hand at the same time stays."""
    t = e.t(m)
    on = [n for n in e.c.notes if t < n.tick <= t + ticks]
    e.c.notes = [n for n in e.c.notes if n not in on]
    e.lead_in(m, x, ticks, y, tail=tail)
    if m == 62.75: e.c.notes += [n for n in on if n.cell < 8]


# m16.75, 40.75, 48.75. Two sweeps across the field, one after the other, from
# either side: a hand each. The draft joins them into one strip that turns.
for m in (16.75, 40.75):
    l = e.long(m, 14)
    l.points = [(l.tick, 13, 3, True), (l.tick + 48, 5, 3, True)]
    e.cut(m + .125, 1)
l = e.long(17, 9)       # goes on as the strip that starts here
l.points[:0] = [(l.tick - 48, 0, 3, True)]
e.slide((40.875, 0, 3), (41, 8, 3), ex=True)
l = e.long(48.75, 1)
l.points = [(l.tick, 0, 3, True), (l.tick + 48, 8, 3, True)]
e.cut(48.875, 14)
e.drop(48.9792, 7)
right = max((l for l in e.c.longs if l.tick == e.t(49) and l.points[0][1:3] == (7, 2)), key=lambda l: l.points[-1][1])
left = min((l for l in e.c.longs if l.tick == e.t(49) and l.points[0][1:3] == (7, 2)), key=lambda l: l.points[-1][1])
right.points[:1] = [(e.t(48.875), 13, 3, True), (e.t(49) - 8, 7, 2, True)]
right.ex = left.ex = True

# m21-22, 25, 53-54, 57, 69.5-70.5, 73.5. A tap at one edge is swept into the
# middle in 46 ms and turns into a strip; the strip spreads out from there and
# the other hand comes back for its half. Later the same out of a held tip.
for m, x in ((21, 11), (22, 11), (25, 11), (53, 0), (54, 0), (57, 0), (69.5, 11), (70.5, 11), (73.5, 11)): sweep_in(m, x, 12, 5)
for m, x in ((21.5, 0), (25.5, 0), (53.5, 11), (57.5, 11), (70, 0), (74, 0)): sweep_in(m, x, 12, 5, tail=True)

# m33.5, 35.5. The last trace of the sweep ends over the strip's own tail.
e.cut(33.5, 5)
e.cut(35.5, 10)

# m42.75. The hand that crossed over goes on along the guide, to the middle and
# back, 92 ms a trace.
e.follow(42.75, 13)

# m62.25-62.75, 66-66.5. Slanting flicks with a guide and traces 31 ms behind
# them: the hands are brushed along the field, not lifted.
for m, keys in ((62.25, (6, 9)), (62.5, (5, 10)), (62.75, (4, 10)), (66, (6, 13)), (66.25, (1, 8)), (66.5, (6, 13))):
    for key in keys: e.air(m, key, '')
sweep_in(62.75, 8, 8, 11)

# m68-68.75. Slow. Each hand stays on its guide and lifts where it ends: the
# right one from m68, then both, the right one from a new tap at the edge.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(68.5)]
e.cut(68.75, 6)
e.follow(68, 8)
e.long(68.75, 2, end=True).air = 'AIR'
e.add('TAP', 68.5, 11, 5)
e.follow(68.5, 13)

# AIR lines, always from PJSK's own flicks to that hand's next key.
# m21-25.5, 53-57.5, 69.5-74: one hand waits in the air while the other opens the strip.
# m27.75, 59.75, 76.25, 77.25, 82.25: both. m9, 13: beside the short strips.
for m, x, m2, y in ((9, 13, 9.25, 13), (9.25, 13, 9.5, 13), (13, 1, 13.25, 1), (13.25, 1, 13.5, 1),
                    (21, 5, 21.25, 5), (22, 5, 22.25, 5), (25, 5, 25.25, 5), (25.5, 13, 25.75, 10),
                    (27.75, 2, 28.0625, 5), (27.75, 8, 28, 10),
                    (53, 11, 53.25, 10), (54, 11, 54.25, 10), (57, 11, 57.25, 10), (57.5, 2, 57.75, 5),
                    (59.75, 8, 60, 5), (59.75, 13, 60.0625, 10),
                    (69.5, 5, 69.75, 5), (70.5, 5, 70.75, 5), (73.5, 5, 73.75, 5), (74, 13, 74.25, 10),
                    (76.25, 2, 76.5, 5), (76.25, 8, 76.5625, 10),
                    (77.25, 3, 77.5, 4), (77.25, 12, 77.5, 13), (77.5, 4, 77.75, 6), (78, 12, 78.25, 13),
                    (78.5, 10, 78.75, 9), (79, 3, 79.25, 2),
                    (82.25, 2, 82.5, 2), (82.25, 13, 82.5, 13)):
    e.line(m, x, m2, y)
save(e, 821, 30)
