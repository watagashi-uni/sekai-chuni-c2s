"""いますぐ輪廻 MASTER"""
from song import *
from draft import trail
e = start()

# 1, 5, 16, 19, 23-29, 32, 36, 39, 52, 63, 71: each headless
# figure already has its gold strike at the same instant.
for m, key in ((1.1875, 1), (1.25, 6), (5.1875, 1), (5.25, 6),
               (16, 4), (19.5, 5), (23.5, 7), (24.25, 2), (26.25, 10),
               (28.25, 13), (29.25, 4), (32.1875, 1), (32.25, 6),
               (36.1875, 1), (36.25, 6), (39.5, 10), (52.5, 7),
               (63.5625, 6), (71.375, 6)):
    e.cut(m, key)
    e.long(m, key).ex = True

# 4 and 35: a second pair of ups on the same keys after both hands
# have lifted. Preserve both pulses, without rubbing sideways.
for m in (4.75, 35.75):
    for key in (5, 9):
        e.kind(m, key, 'CHR')
        e.air(m, key)

# 6, 37: short guided motions, with a real tap or lift on the other
# side. Let the tap slide to the last trace, no back-and-forth flick.
for m, x, y, z, w in ((6.625, 8, 11, 13, 3), (37.625, 3, 1, 0, 4)):
    e.cut(m, x)
    e.clear(m, m + .1875, ('FLK',))
    # At 6.625 start one key clear of the previous arm on the left.
    e.slide((m, 9, 3) if m < 7 else (m, x, 4), (m + .0625, y, 4), (m + .125, z, w))

# 8, 12, 44, 48: two stationary echoes within 18 ms of a full key
# are a single press. At 20 the much longer guide stays down instead.
for m in (8, 12, 44.5, 48.5):
    e.drop(m, 0)
    e.add('CHR', m, 0, 16)
e.drop(20.4375, 0)
e.clear(20.5, 20.875)
e.slide((20.4375, 0, 16), (20.5, 0, 16), (20.625, 0, 16), (20.75, 0, 16))

# 24, 26, 29: carry the little flat section to each up trace. The
# narrow unjudged inserts are artwork, not new heads or tail flicks.
for m, x, y in ((24, 2, 8), (26, 10, 5), (29, 4, 9)):
    e.long(m + .375, x).kind = 'SLD'
    e.clear(m + .4375, m + .5, ('FLK',))
    e.long(m + .375, x).air = 'AIR'
    e.long(m + .3125, y).air = 'AIR'
    for g in e.source.longs:
        if g.tick == e.t(m + .375) and g.kind == 'SLD' and not g.head:
            e.c.crushes.extend(trail(g, color='BLK'))

# 30, 69: split a shared head between both opening arms. At 30.75
# they return towards the centre, while at 70.75 both sweep right.
for l in e.c.longs:
    if l.tick in (e.t(30.5), e.t(69.75)):
        l.points[:1] = [(l.tick, 5 if l.points[-1][1] == 0 else 8, 3, True),
                        (l.tick + 2, 5, 6, False)]
for n in e.c.notes:
    if e.t(30.75) < n.tick < e.t(30.8):
        n.flick = 'R' if n.cell < 8 else 'L'
    if e.t(70.75) < n.tick < e.t(70.8):
        n.flick = 'R'

# 31: the panels open from the middle of one full hit. Move the
# extra head back one tick and partition the shared initial key.
for l in e.c.longs:
    if e.t(31.5) <= l.tick <= e.t(31.5) + 1:
        l.points[0] = (e.t(31.5), 0 if l.air else 8, 8, True)

# 44: one isolated centre up following the scroll jump.
e.kind(44.25, 7, 'CHR')
e.air(44.25, 7)

# 53: the incoming arm splits in two on one shared trace. Keep the
# held finger just right of centre so the left hand can join it.
l = e.long(53, 7)
l.points[1:2] = [(e.t(53.5) - 2, 7, 2, False), (e.t(53.5), 8, 2, True)]
e.long(53.5, 7).points[0] = (e.t(53.5), 6, 2, True)

# 55.5: a fresh right-hand attack between the alternating bows.
# Clear the adjacent left tip, then recover the full curve.
l = e.long(55.5, 9)
l.points[:1] = [(l.tick, 9, 2, True), (l.tick + 2, 8.1, 3, False)]

# 56, 57, 61: the guides end on ups but do not begin with them.
# Keep the first turn attached to the existing left arm, then give
# the new right stroke and long diagonal their own ground attacks.
e.c.lines.clear()
e.clear(56.125, 56.375, ('FLK',))
e.hold(56.125, 56.25, 7, 2, ex=True, air='AIR')
e.cut(56.5, 3)
e.cut(56.875, 3)
l = e.long(56, 5)
l.points.extend((e.t(56 + dt), x, w, True) for dt, x, w in (
    (.5625, 4, 3), (.625, 5, 3), (.6875, 4, 3), (.75, 3, 2), (.875, 3, 2)))
l.air = 'AIR'
e.cut(57.5, 11)
e.cut(57.875, 11)
e.glide(3, (57.5, 11), (57.5625, 9), (57.625, 8), (57.6875, 9),
        (57.75, 11), (57.875, 11), air='AIR')
e.cut(61.125, 0)
e.cut(61.5, 12)
e.glide(5, (61.125, 0), (61.25, 5), (61.375, 11), (61.5, 11), ex=True, air='AIR')

# 60: only the left arm of the short diamond has a real head.
# Draw the mirror against it without asking for a second contact.
g = next(g for g in e.source.longs if g.tick == e.t(60.5) and not g.head)
e.c.longs = [l for l in e.c.longs if l.tick != g.tick or l.points[1][1] < 4]
e.c.crushes.extend(trail(g))

# 65 and 72: follow the two slower outgoing traces off the tips
# without re-striking them. Keep the adjacent real taps.
e.clear(65.1875, 65.375)
for x, mid, out in ((4, 3, 0), (10, 8, 11)):
    e.long(64.9375, x).points.extend([(e.t(65.1875), mid, 5, True), (e.t(65.25), out, 5, True)])
e.cut(72.1875, 4)
e.cut(72.25, 0)
e.long(71.375, 6).points.extend([(e.t(72.1875), 3, 5, True), (e.t(72.25), 0, 5, True)])

# 71: the returning centre slide can brush the next gold left head.
e.long(71.625, 1).ex = True

# 2 and 6: carry the right-hand slide releases to the next hits while
# the left hand takes the long notes.
for m, x, y in ((2.375, 12, 8), (6.375, 12, 9)):
    e.line(m, x, m+0.25, y)
# 4, 35 and 63: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((4.75, 4, None), (4.75, 8, 11), (35.75, 4, None), (35.75, 8, 11), (63.25, 1, 0),
                (63.25, 9, None)):
    e.line(m, x, m+0.25, y)
# 19: hold both slide releases up to the next chord.
e.line(19.75, 5, 20, 4)
e.line(19.75, 12, 20, 12)
# 22: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((22.4375, 4, 3), (22.875, 11, 9)):
    e.line(m, x, m+0.1875, y)
# 43, 67 and 70: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x in ((43, 11), (67.875, 0), (70.25, 3)):
    e.line(m, x, m+0.25, x)
# 56 and 68: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((56.875, 3, 4), (68.125, 11, 11)):
    e.line(m, x, m+0.25, y)
save(e, 733, 30)
