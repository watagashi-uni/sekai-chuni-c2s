"""あいのうた MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 2-4: the middle hand can lift on both hits of every pair.
for i in range(6):
    e.air(2+i/2, 5, 'AUR' if i%2 == 0 else 'AUL')

# 5: keep the two quick floor reversals and both corners.
e.clear(5.25, 5.51)
e.slide(*((5.25+i/16, x, 4) for i, x in enumerate((0, 4, 0, 4, 0))))

# 9: sweep to the centre from each real strike in turn.
# Let both hands wait there, then part on the original
# beat. Give the centre arms separate outlines and nodes.
e.clear(9, 9.5, ('TAP', 'FLK'))
for m, x in ((9+1/32, 5), (9+13/32, 0), (9+13/32, 11)):
    e.drop(m, x)
for m, x, y in ((9, 11, 8), (9.1875, 0, 5)):
    e.slide((m, x, 5), (m+1/32, y, 3), (9.375, y, 3),
            (9+13/32, x, 5), (9.5, x, 5), air='AIR')

# 10: keep the parallel lifts until the paired re-entry.
for m, a, b, c, d in ((10.25, 0, 5, 0, 7), (10.75, 5, 11, 0, 11)):
    for x, y in ((a, c), (b, d)):
        e.long(m+.25, y).ex = True
        e.line(m, x, m+.25, y)
e.long(37.5, 12, end=True).air = 'AIR'

# 41: the narrow diagonals alternate hands on the floor.
# Both starts are traces. The relays follow the straight edges.
e.clear(41, 41.51)
for m, x, y, z in ((41, 0, 2, 5), (41.25, 13, 11, 8)):
    e.slide((m, x, 3), (m+.1, y, 3), (m+.25, z, 3), ex=True)

# 42-43: sweep in, pause and return on the same hand while
# its partner enters from the other side. All six hold heads
# are traces. Lift together at the ends of the two rests.
for m, x, y, a, b in ((42, 12, 8, 0, 4), (43, 0, 4, 12, 8)):
    e.clear(m, m+.37)
    for t, k in ((3, y), (15, x), (15, b)):
        e.drop(m+t/64, k)
    e.slide((m, x, 4), (m+3/64, y, 4), (m+12/64, y, 4),
            (m+15/64, x, 4), (m+.375, x, 4), air='AIR')
    e.slide((m+12/64, a, 4), (m+15/64, b, 4),
            (m+.375, b, 4), air='AIR')

# 44: each outer hit starts its own short guide. The right
# hand stops before the left reaches the middle. Protect the
# following strikes from fingers still travelling inwards.
for m in (44.25, 44.75):
    e.drop(m, 12)
    e.cut(m+.125, 0)
    e.slide((m, 12, 4), (m+.05, 10, 4), (m+.125, 7, 4))
    e.slide((m+.125, 0, 4), (m+.175, 2, 4), (m+.25, 5, 4))
e.kind(44+1/24, 0, 'CHR')
e.kind(44.5+1/24, 5, 'CHR')

# 45: one long zigzag with a second arm joining halfway.
# Both hands stay down through the crossing. The leftmost
# stationary tail alone lifts as the wide slide starts.
e.clear(45, 46.01)
e.slide((45, 11, 5), (45.25, 0, 5), (45.5, 11, 5), (45.75, 0, 5),
        (45.875, 0, 5), (46, 0, 5), air='AIR')
e.slide((45.5, 0, 5), (45.5+1/11, 4, 5), (45.75, 11, 5))

# 17, 19, 33, 49 and 51: hold both lifts through the rest. Only the
# side with a new hit needs to land.
for m, x, y in ((17.5, 0, None), (17.5, 12, 12), (19.5, 0, None), (19.5, 12, 8), (33.5, 0, 0),
                (33.5, 12, None), (49.5, 4, 0), (49.5, 8, None), (51.5, 0, 0), (51.5, 11, None)):
    e.line(m, x, m+0.25, y)
# 66 and 67: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((66.25, 12, 8), (67.25, 0, 4), (67.75, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 467, 29)
