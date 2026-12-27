"""花弁、それにまつわる音声 MASTER"""
from song import *
e = start()
# 3: the hand stays on the strip until the held trace, then
# leaves to the right with the guide. That trace is a step.
e.cut(3.375, 8)
arm = e.long(3.25, 12)
arm.points = [(t, x, w, show or t == e.t(3.375)) for t, x, w, show in arm.points]

# 12 and 26: both hands swipe in from the edges, on each
# pair straight off the hold tips or taps. Where they share
# one trace, one panel less on the right keeps the two
# contacts from cancelling out. The third pair runs into
# the centre strip.
e.note(12+14/96, 3).flick = 'R'
e.note(12+14/96, 8).flick = 'L'
e.place(12+26/96, 4, 4, 7)
e.place(26+82/96, 5, 5, 5)
e.long(12+38/96, 5).ex = True

# 13-15: the hand of each up stays raised over the partner's
# two outside strokes and comes down on its next tap.
for m, x, y in ((13.25, 0, 0), (13.75, 0, 5), (14.25, 11, 12),
                (14.75, 11, 7), (15.25, 0, 0), (15.75, 0, 0)):
    e.line(m, x, m+.25, y)

# 19-20: one arm widens steadily to the full field. The
# free hand follows the critical zigzag above it. Show every
# trace as a step: strip on strip, only the steps can be read.
e.clear(19.87, 20.05)
arm = e.long(18+5/6, 3)
a, b = e.t(19.375), e.t(20.625)
arm.points = [p for p in arm.points if not a < p[0] < b]
e.slide(*((19.875+i/24, x, w) for i, (x, w) in enumerate((
    (12, 3), (9, 3), (7, 3), (4, 3), (1, 3), (4, 3), (7, 3), (9, 3), (12, 3),
    (8, 4), (4, 4), (0, 4), (3, 5), (7, 5), (11, 5), (5, 7), (0, 7), (4, 8), (0, 8)))), ex=True)

# 38: the two critical traces run right, into the head of
# the curve. 44: the short strokes lead to the next head.
for m in (38+23/24, 38+47/48):
    n = e.note(m, 7)
    n.kind, n.flick = 'FLK', 'R'
e.long(39, 8).ex = True
e.long(44.625, 13).ex = True

# 45-46: hand over hand between the long curves, the free
# one stays up until its own next entrance.
for m, x, d, y in ((45.75, 0, .25, 0), (46, 8, .5, 8), (46.5, 0, .5, 0)):
    e.line(m, x, m+d, y)

# 48: the tap is the head of the shaking strip. Start on
# its eight panels, then take the full original width.
e.cut(48.625, 5)
arm = e.long(48.625, 5)
arm.points[:1] = [(arm.tick, 4, 8, True), (arm.tick+2, 1.333, 13.333, False)]

# 5, 6 and 7: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((5, 11, 8), (6, 0, 4), (7, 11, 8)):
    e.line(m, x, m+5/24, y)
# 17: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(17, 11, 17.25, 11)
# 17: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(17.5, 0, 17.75, 1)
# 18: keep the right hand up from the slide release to the next hold
# while the left follows the long note.
e.line(18, 11, 18+5/24, 8)
# 33, 34 and 36: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((33.25, 9, 12), (33.5, 9, 12), (34.25, 4, 0), (34.5, 4, 0), (36, 8, 9), (36.125, 3, 1),
                (36.25, 11, 12)):
    e.line(m, x, m+0.125, y)
# 35: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((35, 8), (35.25, 4), (35.5, 8), (35.75, 4)):
    e.line(m, x, m+0.25, x)

# 12.375: both gold hits sweep in along the two guides. Meet at the
# middle trace. Carry just one strip beyond it to keep the single
# original release.
m = 12.375
e.lead_in(m, 0, 8, 5, side='L')
e.carry(m, 11, (m+4/384, 8, 5), (m+8/384, 8, 3))
save(e, 638, 29)
