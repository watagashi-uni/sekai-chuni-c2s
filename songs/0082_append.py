"""alive APPEND"""
from song import *
from draft import span
e = start()
pjsk = load_pjsk(sys.argv[1])
# 4.5, 10.59-10.72, 19-23, 26.75, 28.75, 34-36 and 42: critical
# traces on unjudged ends take the exact keys of the strip. Let the
# release cover them. Keep the zero-length heads between the holds.
tails = {l.points[-1][:3] for l in pjsk.longs if l.kind != 'GUIDE'
         and not l.end and l.last > l.tick}
ends = [n for n in pjsk.notes if n.trace and n.crit and not n.flick
        and (n.tick, n.cell, n.width) in tails]
assert len(ends) == 20
for n in ends:
    e.cut(n.tick / 384, span(n.cell, n.width)[0])
# 8.5, 8.75: two rightward sweeps of four traces without a lift.
# 12.5: one key pulses under a stationary finger. Follow all three
# guides on the ground so the intervening traces are playable.
assert len(e.c.lines) == 3
e.c.lines.clear()
for m in (8.5, 8.75):
    e.cut(m, 0)
    e.cut(m + .1875, 12)
    e.slide((m, 0, 4), (m + .1875, 12, 4), ex=True)
# 10, 10.875, 12.5: traces alternate in width around a critical
# tap. Retain the changes in width with no repeated in-place rub.
for m, a, step, count in ((10, 12, 12, 3), (10.875, 12, 16, 2), (12.5, 9, 16, 5)):
    e.clear(m, m + (count * step + 1)/384, keys=(a - 1, 16))
    e.slide(*((m + k*step/384, a - k%2, 5 if k%2 else 3, k in (0, count))
              for k in range(count + 1)), ex=True)
# 16.75, 26.5, 28.5, 60.5: the critical taps start the headless
# strips, including the two swipes across the shaking pair.
for m, keys in ((16.75, (0, 9)), (26.5, (11,)), (28.5, (0,)), (60.5, (4, 8))):
    for key in keys:
        e.cut(m, key)
        e.long(m, key).ex = True
# 40.75: the upward trace covers the whole middle tap between two
# releases. Lift off that tap instead of hitting a one-key fragment
# and rubbing the same space at the same time.
assert e.clear(40.75, 40.76) == 2
e.add('CHR', 40.75, 4, 8, air='AIR')
# 41.875: three holds and a fourth head are in reach with two
# fingers per side. Keep the separate starts and releases.

# 13, 15, 45 and 55: hold both flicks through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((13.75, 1, None), (13.75, 8, 12), (15.75, 0, None), (15.75, 8, 12), (45.75, 0, None),
                (45.75, 8, 13), (55.75, 0, None), (55.75, 8, 13)):
    e.line(m, x, m+0.25, y)
# 24: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((24, 0, 4), (24.25, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 39, 51 and 52: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((39.25, 4, 1), (51, 0, 0), (52, 9, 9)):
    e.line(m, x, m+0.25, y)
# 51, 52 and 53: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((51.5, 0), (52.5, 9), (53, 0), (53.5, 9)):
    e.line(m, x, m+0.25, x)
# 54: carry the left-hand flicks to the next taps while the right hand
# takes the long notes.
for m in (54, 54.5):
    e.line(m, 0, m+0.25, 0)
save(e, 82, 27)
