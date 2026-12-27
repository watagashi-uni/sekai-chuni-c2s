"""透明なパレット MASTER"""
from song import *
from draft import edge, path
e = start()
# 2-32 and 85-92: every guide begins on a trace, and nothing
# is flicked, so no hand rises. A pair of traces 12 ms apart
# is one stroke. Play each stroke, outwards and back alike,
# in its actual direction, joining the stationary parts below.
e.c.lines.clear()
traces = sorted((n for n in e.source.notes if n.trace and not n.air), key=lambda n: n.tick)
for a in traces:
    for b in traces:
        if 0 < b.tick-a.tick <= 6 and 2 < abs(b.cell-a.cell) < 3:
            for n in (a, b):
                x, y = edge(n.cell), edge(n.cell+n.width)
                e.c.notes = [o for o in e.c.notes if (o.tick, o.cell) != (n.tick, x)]
                e.c.notes.append(Note('FLK', n.tick, x, y-x, flick='R' if b.cell > a.cell else 'L'))

# 2-8, 17-23 and 27-31: on sixteen guides the finger can
# stay at the wall between the two strokes. Keep the FLKs
# outside both ends. Follow the two extra turns in the longer
# phrases at 17, 19, 21 and 23. Single quick pairs stay intact.
returns = [g for g in e.source.longs if g.kind == 'GUIDE' and g.tick < e.t(32)
           and g.last-g.tick > 4]
assert len(returns) == 16
for g in returns:
    row = path(g)[1:-1]
    assert len(row) in (2, 4)
    for t, x, w, _ in row:
        f = e.note(t/384, x, ('FLK',), slack=0)
        assert (f.cell, f.width) == (x, w)
        e.c.notes.remove(f)
    if len(row) == 2:
        assert row[0][1:3] == row[1][1:3]
        e.hold(row[0][0]/384, row[1][0]/384, *row[0][1:3], ex=True)
    else:
        e.slide(*[(t/384, x, w) for t, x, w, _ in row], ex=True)

# 28-30: the broad side accents lift by turns and come down
# together with the partner on each full-width beat.
for m, x in ((29.25, 0), (29.75, 7), (30.25, 0)):
    e.line(m, x, m+.25, x)

# 33-35: one hand follows the long wave alone. The other
# waits above it until its next accent. At 34.75 the wave
# itself ends under the wide strike, and its hand goes up.
e.line(33, 8, 33.75, 8)
arm = e.long(34.75, 0, end=True)
arm.air = ''
e.kind(35.5, 0, 'CHR')
e.c.lines.append(Line('SLD', [(arm.last, 0, 5, 5.0, False), (e.t(35.5), 0, 5, 5.0, True)]))

# 42: three flicked strokes out of the curve, right, left and
# right. Their outer traces lie past the struck cells.
e.place(42.2604, 11, 12, 3)
e.add('FLK', 42.3854, 1, 3, flick='L')
e.add('FLK', 42.5104, 12, 4, flick='R')

# 45 and 47: each resting tip bounces back the way it came.
# Only the part beside the tail needs the stroke.
for m, x, y, way in ((45.2604, 3, 4, 'R'), (45.5104, 11, 10, 'L'),
                     (47.2604, 3, 3, 'L'), (47.5104, 9, 11, 'R')):
    e.place(m, x, y, 2)
    e.note(m, y).flick = way

# 46 and 53: hands leave the end of a curve and rest over
# the pause before the next strike. The two curves of 46
# meet on the same cells and have the one lift between them.
for arm in e.c.longs:
    if arm.last == e.t(46.25):
        arm.air = ''
e.line(46.25, 7, 46.75, 7)
e.line(53.25, 11, 53.75, 5)

# 74: the gold guide swells out of the strike and shrinks to
# a flicked trace. Stay down along it and lift at its end.
# The lattice inside the guide is only a picture.
e.cut(74.5, 4)
e.cut(74.75, 5)
e.slide((74.5, 4, 8), (74.5625, 0, 16, False), (74.6875, 0, 16, False),
        (74.75, 5, 6), ex=True, air='AIR')

# 78: after four alternating turns the right hand stays up
# for the whole wide return and lands with its tail.
e.line(78.75, 8, 79.625, 8)

# 81: the last of the full-width lifts is followed by a rest.
# Both hands go up and drop on the next full-width beat.
e.split(81, 0)
for x in (0, 8):
    e.line(81, x, 81.75, x)
# 47 and 53: these curves begin where the partner has just
# been moving. Their heads take any touch.
e.long(47.75, 5).ex = True
e.long(53.75, 5).ex = True

# 58 and 82: two arms open from one strike. Each hand has its
# half of it, and the strips spread out from there.
for m, a, b, w in ((58.75, 5, 8, 3), (82.75, 0, 8, 8)):
    for arm in e.c.longs:
        if arm.tick == e.t(m):
            x = a if arm.points[-1][1] < 5 else b
            arm.points[:1] = [(arm.tick, x, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
            arm.ex = True

# 32 and 58: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((32.5, 3, 0), (32.5, 8, 9), (58.5, 0, 5), (58.5, 11, 8)):
    e.line(m, x, m+0.25, y)
# 49-52: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x in ((49.75, 12), (50.75, 0), (51.75, 11), (52.75, 0)):
    e.line(m, x, m+0.25, x)
# 57: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(57, 0, 57.25, 0)
# 65 and 66: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((65.75, 12), (66.75, 0)):
    e.line(m, x, m+0.25, x)
# 67: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(67.75, 11, 68, 11)
# 73: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(73.75, 0, 74, 0)
# 75: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(75.75, 11, 76, 11)

# 39: the first gold hit starts the narrow arm on its left.
# Let it follow the curve. The other accents still cross the arm.
e.taper(39, 5)
save(e, 646, 29)
