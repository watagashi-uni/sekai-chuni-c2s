"""悪役にキスシーンを MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 4 and 6: sustain the broad up, then take the three rising
# accents in order. In 25-30 the hand beside the slide has
# 242 ms to lift again with its partner.
# 4.6875: move slightly left to the pickup before the right response
# 121 ms later.
e.line(4.6875, 0, 4.875, 4)
for m, x in ((6.75, 5), (25.625, 5), (26.625, 8), (29.625, 7), (30.625, 4)):
    e.air(m, x)
# 34, 38 and 75: the right hand leads out of each double up.
for m, x, y in ((34.625, 5, 12), (38.625, 0, 7), (75.25, 0, 11)):
    if m != 34.625:
        e.kind(m, x, 'CHR')
    if m != 38.625:
        e.kind(m, y, 'CHR')
    b = m + (.25 if m == 75.25 else .1875)
    e.line(m, y, b, 12)
    e.line(m, x, b+.0625, 8)

# 39 and 71: one arm lifts outward while the other hand
# sweeps inward in 121 ms. Both flicks take that direction.
for m in (39, 71):
    for i in range(4):
        t = m+.125+i*3/16
        way = 'R' if i % 2 else 'L'
        e.note(t+1/32, 3 if i % 2 else 8).flick = way
        e.note(t+1/16, 5).flick = way
# 40-44: the left hand stays up through the right flick.
# The outer slide tips then come back to the inner keys.
e.line(40.5, 0, 41, 3)
for m, x in ((41.4375, 12), (41.9375, 0), (42.4375, 12),
             (43.4375, 0), (43.9375, 12)):
    e.line(m, x, m+.1875, 7)
e.long(44.625, 5).ex = True
e.line(44.4375, 0, 44.625, 5)

# 48: one tap leads the shallow trace down and back.
# Fit both edges straight through the original sample times,
# showing the reversal on the floor exactly on the eighth.
e.cut(48.75, 12)
e.cut(49, 12)
e.slide(*((48.75+i/32, 7+abs(4-i)*1.25, 4, i in (0, 4, 8)) for i in range(9)))

# 65: the two middle flicks are by opposite hands.
e.air(65.6875, 5, 'AUR')

# 6: carry the right flick straight up to the next tap.
e.line(6.875, 11, 7, 12)
# 25-30 and 47: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((25, 11, 8), (26, 0, 4), (29, 0, 4), (30, 11, 8), (47.4375, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 26, 30, 44 and 62: hold both lifts through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((26.75, 4, 4), (26.75, 12, None), (30.75, 0, 4), (30.75, 8, None), (44.75, 0, None),
                (44.75, 12, 8), (62.25, 0, None), (62.25, 8, 12)):
    e.line(m, x, m+0.125, y)
# 68: carry the left flick straight up to the next tap.
e.line(68.875, 0, 69.25, 0)
save(e, 377, 29)
