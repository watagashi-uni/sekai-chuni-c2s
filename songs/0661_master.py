"""卑怯戦隊うろたんだー MASTER"""
from song import *
e = start()
# m14, 18, 55 and 71: these unjudged blocks spell the title
# and draw a heart. Trace the outlines on the original holds.
# Give shallow crossbars a second edge like the broad strokes.
e.c.crushes[:] = [z for z in e.c.crushes if z.tick//384 not in (14, 18, 55, 71)]


def ink(m, t, x, *lines):
    for line in lines:
        e.draw(*[(m + (t+y)/384, x+a) for a, y in line], color='BLK')
        for (a, y), (b, v) in zip(line, line[1:]):
            if abs(a-b) >= 2.5 and abs(y-v)*1.4 < abs(a-b):
                e.draw((m+(t+y-1)/384, x+a), (m+(t+v-1)/384, x+b), color='BLK')


# 卑怯, read downwards.
ink(14, 192, 0, [(7.5, 49), (5.5, 43)],
    [(3.3, 43), (3.3, 23), (12, 24), (12, 44), (3.3, 43)],
    [(3.3, 33), (12, 34)], [(7.6, 43), (7.6, 28), (6.7, 22), (4, 16)],
    [(1, 12), (14.5, 14)], [(9.3, 23), (9.3, 0)])
ink(14, 143, 0, [(2.3, 33), (1.4, 22)], [(4, 45), (4, 1)],
    [(5.3, 36), (6.3, 30)], [(7.6, 34), (13.5, 35)],
    [(10.6, 45), (10.6, 21)], [(6.4, 20), (15, 22)],
    [(10.1, 20), (7, 3), (14.5, 6)], [(12.4, 14), (15, 1)])
for sign in (-1, 1):
    ink(18, 204, 8, [(sign*a, y) for a, y in
        [(0, 1), (3, 8), (5.4, 19), (6.4, 30), (6.1, 43), (5, 52),
         (3.3, 54), (1.8, 51), (0, 37)]],
        [(sign*5.2, 16), (sign*7.2, 21)], [(sign*4.8, 12), (sign*7.2, 10)])

# うろたんだー, staggered on the five short holds at m55,
# then two letters per row on the wide slide at m71.
u = [[(2.6, 31), (5.6, 28)], [(1, 20), (4, 23), (6, 22),
     (6.7, 18), (6.5, 11), (5, 5), (2.7, 1)]]
ro = [[(1.5, 29), (6.1, 31), (.9, 12), (3.3, 17), (5.4, 18),
       (6.8, 14), (6.9, 9), (6, 4), (4.6, 2), (2.6, 1)]]
ta = [[(.6, 23), (5.1, 25)], [(3.5, 32), (2.6, 16), (1, 1)],
      [(4, 17), (6.8, 18)], [(3.8, 9), (3.6, 5), (4.3, 2), (7.2, 2)]]
n = [[(3.9, 32), (.7, 1), (2.3, 12), (3.3, 15), (4, 13),
      (4.2, 5), (4.9, 2), (5.8, 3), (6.5, 6), (7.2, 14)]]
da = ta + [[(5.1, 32), (5.8, 28)], [(6.6, 33), (7.3, 29)]]
bar = [[(1, 14), (7, 16)]]
for i, (glyph, t) in enumerate(zip([u, ro, ta, n, da, bar], [28, 128, 200, 248, 344, 344])):
    ink(55, t, 8*(i % 2), *glyph)
    ink(71, 344-48*(i//2), 8*(i % 2), *glyph)

# m15: each short hold continues through the speed jump after
# just three ticks, without a second head. Lift both at the end.
for m, x in ((15, 6), (15, 13), (15.5, 1), (15.5, 8)):
    l = e.long(m, x)
    tail = e.long(m+3/384, x)
    l.points[-1], l.air = tail.points[-1], tail.air
    e.c.longs.remove(tail)

# m25-26: each tap starts the next headless strip while the
# previous hand lifts. Widen immediately to the original body.
# Keep the wide accents in between and those on m30 and 58-60.
for m, x in ((25, 5), (25.25, 9), (25.5, 3), (25.75, 12), (26, 4)):
    l = e.long(m, x)
    n = e.note(m, x)
    t, a, w, _ = l.points[0]
    if (a, w) != (n.cell, n.width):
        l.points[:1] = [(t, n.cell, n.width, True), (t+1, a, w, False)]
    l.ex = True
    e.cut(m, x)

# m33: the returning zigzags really have taps at the centre.
# m34: all four short guides travel right, even on the left.
for n in e.c.notes:
    if e.t(34.5) < n.tick < e.t(35) and n.kind == 'FLK':
        n.flick = 'R'

# m37 and 76: each gold head feeds two paths with distinct
# side releases. Leave the separate right flick at m76.
for m in (37, 76):
    e.cut(m, 3)
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.ex = True

# m56: thirty-three actual full-width ups from the paired
# releases. The first up belongs to those releases. Both hands
# stay up for the remaining 32 repeats.
# m65: one such up on top of two taps; lift the right hand.
e.clear(56, 57.1, ('FLK',))
for x in (3, 13):
    e.line(56, x, 57)
e.plates(*[(56+i/32, 0, 16, 5) for i in range(1, 33)])
e.clear(65, 65.01, ('FLK',))
e.air(65, 12)

# m72 repeats the ups at 0.1x. Plates would hang over the
# field. Lift at the release, rub at 1/16 instead of 1/32
# and lift on the final accent before the rest.
e.clear(72, 73.1, ('FLK',))
e.long(72, 8, end=True).air = 'AIR'
for i in range(1, 16):
    e.add('FLK', 72+i/16, 0, 16, flick='L' if i%2 else 'R')
e.add('CHR', 73, 0, 16, air='AIR')
# 42.75, 43, 60.75: the half- and full-width taps on the
# unjudged releases are real. Show each new strike on its own.
for m, key in ((42.75, 0), (43, 8), (60.75, 0)):
    e.restrike(m, key)

# 1: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(1, 0, 1.25)
e.line(1, 12, 1.25, 12)
# 7, 8 and 35: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((7, 8, 8), (8, 0, 4), (35.625, 12, 8)):
    e.line(m, x, m+0.25, y)
# 19: sustain the central hold release over the rest and land on the
# tap.
e.line(19.625, 5, 19.875, 5)
# 36 and 41: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m in (36.625, 41.75):
    e.line(m, 0, m+0.1875, 4)

# 11 and 12: take the exposed five keys on each side change.
# The hand leaving the half-width tip can lift in the middle.
e.handoff(11.375, 8, 5)
e.handoff(12.375, 3, 5)

# 19.375: take both taps in to the centre. One hand holds the common
# end. Reverse the gesture at 61.5, taking the two halves of the gold
# pickup outwards to their separate lifts.
e.lead_in(19.375, 0, 6, 5, side='L')
e.carry(19.375, 12, (19.375+3/384, 9, 4), (19.375+6/384, 8, 3))
e.split(61.5, 6)
e.lead_in(61.5, 4, 6, 1, side='L')
e.lead_in(61.5, 8, 6, 11, side='R')
save(e, 661, 31)
