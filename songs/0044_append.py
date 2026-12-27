"""Hand in Hand APPEND"""
from song import *
e = start()
# 14.5, 14.75: a critical tap at 0-5 swept right to 11-16 over eight critical traces 1/32 apart: a SLIDE
# along them (draft sweeps()); both palms can lie over the field and the left one strikes the heads.
# 34.5-34.97: four times a critical tap at 0-4 swept right over three critical traces 1/32 apart (to 12-16),
# then back to the tap: a swipe of three, below sweeps()'s four, so CHR and three FLKs each, the hand
# rubbing along (as 0002 44.25). The draft's first FLK (4-8) points left by the side of the field; the
# hand moves right: R.
for m in (34.5312, 34.6562, 34.7812, 34.9062): e.note(m, 5).flick = 'R'
# 36-41.5: three slides from heads a quarter apart on alternate sides that run into one zigzag, while the
# other hand strikes the half it leaves (check.py's notes on a long note): PJSK's design, one hand holds
# the zigzag. 42-49.75: slides gathered into a pillar or one side and peeled off one by one with a side
# flick (AUL / AUR on the ends): kept as PJSK draws them.
# 57.25: a plain TAP at 0-4 with a guide to 5-9 a quarter later, three traces on the way every 1/16 and
# one at its end, while the other hand strikes 11-16 and 8-12. The draft makes an AIR line of it, but the
# hand starts on a plain TAP and is carried along the floor over the traces, not lifted: a SLIDE along
# the guide, ending on the last trace (as 0127 26.25).
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(57.25)]
e.cut(57.25, 0)
e.cut(57.5, 6)
e.slide((57.25, 0, 4), (57.5, 5, 4))

# 6, 33 and 57: carry the left-hand flicks to the next hits while the
# right hand takes the offbeats.
for m, x, y in ((6.625, 1, 0), (33, 0, 0), (57.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 8: carry the right flick straight up to the next slide.
e.line(8.5, 12, 8.6875, 12)
# 12 and 56: carry the right-hand flicks to the next hits while the
# left hand takes the offbeats.
for m, x, y in ((12.5, 12, 12), (56.5, 11, 9)):
    e.line(m, x, m+0.1875, y)
# 26: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(26, 11, 26.25, 11)
save(e, 44, 28)
