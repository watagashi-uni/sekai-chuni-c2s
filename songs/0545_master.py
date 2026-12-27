"""脳天 MASTER"""
from song import *
e = start()

# m8: the narrow hold covers the centre of the gold trace.
e.cut(8.75, 7)
# m59-65: preserve the release before the return path. Leave
# three ticks for the other hand to strike at the same edge.
for m, x in ((59.5, 8), (60.5, 8), (63.5, 0), (64.5, 0), (65.5, 0)):
    arm = e.long(m, x, end=True)
    arm.points[-1] = (e.t(m)-3, *arm.points[-1][1:])

# m7.875: carry the lifts across the gap to the next keys.
e.kind(7.875, 11, 'CHR')
e.line(7.875, 11, 8.25, 11)

# m65.25: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(65.25, 5, 'CHR')

# 9-13 and 39: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((9, 0, 0), (11, 8, 11), (13, 0, 0), (39, 7, 7), (39.375, 11, 11)):
    e.line(m, x, m+0.25, y)
# 16: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(16.75, 0, 17, 3)
# 21: carry the left slide release straight up to the next tap.
e.line(21.875, 0, 22.125, 0)
# 22: carry the right flick straight up to the next slide.
e.line(22.125, 11, 22.375, 8)
# 23-29: sustain the slide releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((23.5, 12, 11), (24.5, 12, 11), (27.5, 0, 0), (28.5, 0, 0), (29.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 40: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(40.75, 11, 40.9375, 8)

# 50-65: one hand flicks off the chord while the other sweeps in.
# Start on the actual tap, including the collapsed centre holds. Keep
# both trace steps, the change of sides and the four shorter returns
# at 57.875-58.625.
for m in (50, 51, 62, 63, 64):
    e.lead_in(m+.875, 0, 12, 8)
for m in (54, 55, 56, 58, 59):
    e.lead_in(m+.875, 9, 12, 0)
for m in (51, 52, 55, 56, 57):
    e.lead_in(m+.5, 4, 9, 8 if m < 54 else 0)
for m, x, y in ((57.875, 8, 3), (58.125, 9, 4), (58.375, 11, 5), (58.625, 12, 7)):
    e.lead_in(m, x, 8, y)
save(e, 545, 27)
