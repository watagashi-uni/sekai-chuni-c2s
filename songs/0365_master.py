"""恋は戦争 MASTER"""
from song import *
e = start()

# m98-102: the left trace moves to the centre and stays there
# for 29 pulses. The right hand still flicks out at the start.
e.kind(98, 0, 'CHR')
e.follow(98, 0)

# m8: carry the lifts across the gap to the next keys.
e.line(8, 0, 8.5, 0)
e.line(8, 8, 8.5, 8)
e.line(35, 4, 35.5, 0)
e.line(35, 8, 35.5, 12)

# 25 and 27: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((25.5, 12), (27.5, 0)):
    e.line(m, x, m+0.5, x)
# 51 and 70: keep both hands up from the slide releases to the next
# pair of hits.
for m, x, y in ((51.5, 4, 0), (51.5, 8, 12), (70.5, 0, 0), (70.5, 12, 12)):
    e.line(m, x, m+0.25, y)
# 58 and 91: carry the left-hand slide releases to the next taps while
# the right hand takes the long notes.
for m, x, y in ((58.5, 0, 0), (91.5, 0, 3)):
    e.line(m, x, m+0.25, y)
# 59, 60 and 63: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((59.125, 12, 8), (60.5, 0, 5), (63.125, 12, 8)):
    e.line(m, x, m+0.25, y)
# 59, 83 and 91: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((59.5, 12, 12), (83, 3, 3), (91, 13, 12)):
    e.line(m, x, m+0.25, y)
# 61: keep the left hand up from the flick to the next tap while the
# right plays the run.
e.line(61.5, 0, 62, 0)
save(e, 365, 27)
