"""ラヴィ MASTER"""
from song import *
from draft import drawing
e = start()

# 3, 14, 92: the critical tap supplies the missing head of each arm.
for m, key in ((3.5, 9), (14.875, 4), (14.875, 10), (92.5, 2)):
    e.cut(m, key)
    e.long(m, key).ex = True

# 9 and 13: the right hand stays on the gold centre key until it
# starts drifting right. Light the dwell and the middle of each glide.
for m in (9, 13):
    e.cut(m + .75, 7)
    e.drop(m + .875, 7)
    e.slide((m + .75, 5, 6), (m + .875, 5, 6), (m + .9375, 8, 5),
            (m + 1, 11, 5), ex=True)

# 16, 38, 81: thin silent lines inside the letter panels were given
# separate slide heads. Draw the original strokes over the real holds.
# At 64 the unjudged inserts belong on the widening staircase too.
for a, b in ((16.625, 17), (38, 39), (64, 64.75), (81, 82)):
    e.c.longs = [l for l in e.c.longs if not
                 (e.t(a) <= l.tick < e.t(b) and l.points[0][2] == 2)]
    e.c.crushes = [c for c in e.c.crushes if not e.t(a) <= c.tick < e.t(b)]
    shapes = [g for g in e.source.longs if e.t(a) <= g.tick < e.t(b)
              and g.kind != 'GUIDE' and not g.head and not g.end]
    e.c.crushes.extend(drawing(shapes, seconds=e.c.seconds(48)/48))
for m, x in ((81.5, 3), (81.75, 4)):
    e.cut(m, x)
    # Enter on the uncovered side of the panel, then restore its full
    # eight keys. A centre-to-centre hit can reuse the other contact.
    e.slide((m, x, 3), (m + 4/384, x, 8, False), (m + .125, x, 8), ex=True)

# 24, 26, 28: the two hands sweep in parallel, left, right, then left.
# At 28 the middle trace is already covered by the other hold tip.
for m in (24, 26, 28):
    for i, way in enumerate(('L', 'R', 'L')):
        t = e.t(m + .125 + i * .375)
        for n in e.c.notes:
            if t < n.tick <= t + 6:
                n.flick = way

# The first rightward trace on the two inner tips still overlaps
# the held keys. One outward flick per tip takes the whole stroke.
for m in (26.5, 28.5):
    e.cut(m + 3/384, 10)

# 43: the real left tap grows into a taper, then releases before
# the two independent taps on 8-11. Keep both intermediate beats.
e.cut(43, 1)
e.drop(43.125, 1)
e.slide((43, 0, 4), (43.125, 0, 7), (43 + 1/6, 3, 5),
        (43 + 5/24, 5, 4), (43.25, 8, 3))

# 48, 52, 56, 60: start on the actual tap. The nearby slide heads
# are traces, including the ones hidden in the 10000x flashes. Keep
# the shake unchanged after the quick inward stroke.
for m, key, other, ticks in ((48, 0, 6, 6), (52, 12, 9, 6),
                              (56, 0, 6, 3), (60, 12, 9, 3)):
    n = e.note(m, key)
    l = e.long(m + ticks/384, other)
    e.cut(m, key)
    l.ex = n.kind == 'CHR'
    if ticks == 3:
        # This edge arrives ten milliseconds after the attack. A visible
        # step here would be checked before a slightly late head.
        l.points[0] = (*l.points[0][:3], False)
    l.points.insert(0, (n.tick, n.cell, n.width, True))

# 48, 52: one hand can carry the lifted end over the opposite tap.
e.line(48.75, 14, 49.25, 9)
e.line(52.75, 1, 53.25, 6)

# 78: keep holding through the two centred traces on the straight
# guide following the shaking bar, without two new attacks.
e.clear(78, 78.625)
e.long(77.75, 7).points.extend([(e.t(m), 5, 6, True) for m in (78.25, 78.5)])

# 19: the paired releases lead to a single wide hit. Keep both hands up
# to that beat.
e.line(19.25, 0, 19.5)
e.line(19.25, 8, 19.5, 8)
# 25: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(25.5, 12, 25.75, 11)
# 41 and 45: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((41.75, 0, 0), (45.75, 11, 12)):
    e.line(m, x, m+0.25, y)
# 42-46 and 84-88: sustain the slide releases over the ground notes on
# the other side. Land on the next tap for that hand.
for m, x, y in ((42.25, 12, 12), (46.25, 0, 0), (84.25, 0, 0), (88.25, 12, 8)):
    e.line(m, x, m+0.25, y)
# 49 and 53: alternate the hold releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((49.75, 11, 12), (53.75, 3, 1)):
    e.line(m, x, m+0.5, y)
# 51: carry the right flick straight up to the next slide.
e.line(51.75, 13, 52, 12)
# 83 and 87: alternate the hold releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((83.25, 0, 0), (87.25, 12, 8)):
    e.line(m, x, m+0.25, y)
save(e, 723, 30)
