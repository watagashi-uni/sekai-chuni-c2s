"""シルバーコレクター MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m29-30 and 81-82: all four short swipes go in from the right
# edge. m39.5: the hit on the moving middle strip really starts
# the second slide. m44: keep the mirrored shake, with its extra
# unjudged branch sharing the original head as a gold start.
for m in (29.25, 30.25, 81.25, 82.25):
    for d, x in ((6, 8), (12, 6)):
        e.note(m + d/384, x).flick = 'L'
for l in e.c.longs:
    if l.tick == e.t(44) and l.points[1][1] < 5:
        l.ex = True

# m49, 53, 56 and 58: a run of traces sweeps onto a headless
# strip. Recover its actual start, follow the swipe from the tap
# or first trace, then hold for the original interval. A trace
# start gets a gold head. Keep each separate short hold.
def lead(m, x, first, count, step, tap=False):
    l = e.long(m, x)
    a = e.t(first)
    pts = [(a + i*step, *span(n.cell, n.width), i == 0)
           for i in range(count) for n in source.notes if n.tick == a + i*step]
    assert len(pts) == count
    e.clear(first, (pts[-1][0] + 1)/384)
    l.kind = 'SLD'
    l.ex = not tap or l.ex
    l.points[:1] = pts[:-1] + [(*pts[-1][:3], True)]
    return l

lead(49 + 65/128, 1, 49.5, 3, 3, tap=True)
lead(49 + 73/128, 5, 49.5625, 3, 3)
lead(49 + 89/128, 12, 49 + 89/128, 2, 3)
lead(49 + 97/128, 6, 49 + 97/128, 2, 3)
lead(53 + 65/128, 1, 53.5, 3, 3)
lead(56 + 3/128, 1, 56 + 1/128, 4, 3)
lead(58 + 9/32, 13, 58.25, 3, 6, tap=True)
lead(58 + 13/32, 9, 58.375, 3, 6, tap=True)
for t, x in ((58 + 41/64, 10), (58 + 42/64, 8)):
    e.note(t, x).flick = 'L'

# m53.625: take the trace on the shaking tail with that hand,
# sweeping left into the little stationary part before the ups.
e.clear(53.625, 53.75)
e.drop(53 + 81/128, 5)
right = e.long(53, 3)
right.points.extend([(e.t(53) + 243, 7, 5, False), (e.t(53) + 246, 4, 5, True),
                     (e.t(53) + 282, 4, 5, False), (e.t(53.75), 5, 8, True)])

# m53.75: sixteen right ups drift outwards while left holds.
# Stop placing plates 250 ms before the full-width slide at 54.75.
# The penultimate up at 54.625 is covered by the held AIR (listed
# by compare), the last is the ACTION. m56.5: left keeps lifting
# from the slide end through all four ups before the speed change.
e.clear(53.75, 54.75, ('FLK',))
e.c.lines.append(Line('SLD', [(e.t(53.75), 5, 8, 5, False),
                              (e.t(53.8125), 7, 8, 5, False),
                              (e.t(53.9375), 8, 8, 5, False),
                              (e.t(54.1875), 9, 7, 5, False),
                              (e.t(54.6875), 9, 7, 5, True)]))
e.plates(*[(n.tick/384, *span(n.cell, n.width), 5) for n in source.notes
           if e.t(53.75) <= n.tick <= e.t(54.5625) and n.flick == 'U'])
e.bounce(56.5, 3, 56.75)

# m65-68: the overlapping critical trace 21 ms after each tap
# is on the same outward stroke, so swipe onto it.
for m, x, way in ((65, 4, 'L'), (66, 10, 'R'), (67, 10, 'R'), (68, 4, 'L')):
    n = e.note(m + 33/64, x)
    n.kind, n.flick = 'FLK', way

# 25 and 26: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((25.25, 11, 7), (26.25, 0, 4)):
    e.line(m, x, m+0.25, y)
# 28: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(28, 11, 28.25, 11)
# 28: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(28.25, 0, 28.5, 0)
# 35, 37 and 38: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((35, 9, 8), (35.5, 11, 11), (37.5, 0, 0), (38.25, 12, 12)):
    e.line(m, x, m+0.25, y)
# 37 and 87: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m in (37, 87.5):
    e.line(m, 0, m+0.25, 0)
# 55 and 65: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((55.5, 12), (65, 0)):
    e.line(m, x, m+0.25, x)
# 79: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(79.25, 0, 79.5, 0)
save(e, 496, 31)
