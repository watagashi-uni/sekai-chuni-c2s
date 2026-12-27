"""T氏の話を信じるな MASTER"""
from song import *
e = start()
# 5.5: a real full-width attack lands while the right arm ends.
# Leave its four keys free, then recover the source width immediately.
l = e.long(5.5, 0)
l.points[:1] = [(l.tick, 0, 12, True), (l.tick + 2, 0, 16, False)]
l.ex = True

# 19: each half-width gold key begins the headless pulse on its side.
for x in (0, 8):
    e.cut(19.625, x)
    l = e.long(19.625, x + 3)
    l.ex = True
    l.points[:1] = [(l.tick, x, 8, True), (l.tick + 2, x + 3, 2, False)]

# 28-30: both arms stay down across the full-width flash in the
# 10000x jump. Continue each on its own side, with separate hidden
# controls while they coincide so neither swaps in the reader.
left = e.long(28, 3)
right = e.long(28, 11)
tail = e.long(29.625, 5)
right.points.extend(p for p in left.points if p[0] >= e.t(29.625))
right.points = [(t, .001, 15.999, False) if x == 0 and w == 16 else (t, x, w, v)
                for t, x, w, v in right.points]
right.air = left.air
left.points = [p for p in left.points if p[0] < e.t(29.625)] + tail.points
left.air = tail.air
e.c.longs.remove(tail)

# 35-37: each dense burst stays centred on its gold tap and flashes
# full-width on the last three traces. Hold once through that change.
for m in (35.75, 36.75, 37.25, 37.75):
    e.clear(m, m + .1875)
    e.drop(m + 36/384, 0)
    e.slide((m, 5, 6), (m + 18/384, 5, 6), (m + 34/384, 5, 6, False),
            (m + 36/384, 0, 16), (m + .125, 0, 16), ex=True)

# 39 and 41: neither stationary guide begins with an up. Keep one
# hand on it through the eight traces, leaving the melody to the other.
e.c.lines.clear()
for m, x in ((39, 1), (41, 12)):
    e.clear(m, m + 2, keys=(x, x+3))
    e.slide(*[(m + i/4, x, 3) for i in range(8)], ex=True)

# 53, 57: the free hand can repeat its up 210 ms before the downbeat.
e.air(53.625, 8)
e.air(57.625, 6)

# 21 and 25: hold both flicks up to the next chord.
for m in (21.75, 25.75):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 8, m+0.25, 11)
# 22 and 26: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((22.8125, 0, 0), (26.8125, 8, 11)):
    e.line(m, x, m+0.1875, y)
# 60 and 64: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((60.75, 0, None), (60.75, 8, 8), (64.75, 0, 4), (64.75, 8, None)):
    e.line(m, x, m+0.25, y)
save(e, 727, 30)
