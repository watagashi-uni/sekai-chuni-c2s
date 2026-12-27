"""1000年生きてる MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 5.08-6: a key, a still guide and a trace on each of the last three 24ths
# of it. The finger stays down: one HOLD from the key.
for m, x, w in ((5 + 1/12, 13, 3), (5 + 4/12, 11, 2), (5 + 7/12, 8, 3), (5 + 10/12, 11, 2)):
    e.clear(m + 1/24, m + 1/6, kinds=('FLK', 'CHR'), keys=(x, x + w))
    for l in [l for l in e.c.longs if e.t(m) <= l.tick < e.t(m + 1/6) and l.points[0][1] == x]: e.c.longs.remove(l)
    e.cut(m, x + 1) if any(n.tick == e.t(m) and n.cell == x for n in e.c.notes) else None
    e.hold(m, m + 1/6, x, w)

# 25.75-26.5: each gold key has a trace 0.025 s later, half a key on, as
# those at 28.8-29.8 have two. A FLK next to the key for the sweep.
for n in [n for n in e.source.notes if n.trace and e.t(25.7) < n.tick < e.t(26.6)]:
    m = n.tick / 384
    if n.cell > 6.7: e.add('FLK', m, 11, 2, flick='R')
    else: e.add('FLK', m, 4, 3, flick='L')

# 8.6, 9.6, 13.6 and 36.75: a double lift and no key for half a second or
# more. Both hands stay up until their next ones.
e.line(8.625, 3, 8 + 10/12, 4); e.line(8.625, 12, 8 + 10/12, 11)
e.line(9.625, 6, 9.875, 2); e.line(9.625, 13, 9 + 23/24, 10)
e.line(13.625, 1, 13 + 23/24, 6); e.line(13.625, 8, 13.875, 13)
e.line(36.75, 3, 37, 2); e.line(36.75, 12, 37, 12)

# 35: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(35.25, 11, 35.5, 9)
# 37: keep the left hand up from the flick to the next tap while the
# right plays the run.
e.line(37.25, 0, 37.5, 0)
# 38: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(38.75, 0, 38.875, 0)
save(e, 434, 28)
