"""星に一番近い場所 MASTER"""
from song import *
e = start()
e.flow()

# m36-37: the outer hand lifts inward. The other hand takes
# the new centre strip without a flick under its head.
for m, x, direction in ((36.25, 11, 'AUL'), (36.75, 0, 'AUR'),
                        (37.25, 11, 'AUL'), (37.75, 0, 'AUR')):
    e.cut(m, x)
    e.long(m, x, end=True).air = direction

# m30.75: carry the lifts across the gap to the next keys.
e.line(30.75, 0, 31.25, 0)
e.kind(30.75, 7, 'CHR')
e.line(30.75, 7, 31.25, 7)
e.line(53 + 2/3, 0, 54, 0)
e.line(53 + 2/3, 12, 54, 12)

# 14 and 15: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((14, 0, 0), (14.5, 12, 11), (15, 0, 0)):
    e.line(m, x, m+5/12, y)
# 28: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(28.75, 11, 29, 11)
# 47-57: hold both lifts up to the next chord.
for m, x, y in ((47.25, 0, 5), (47.25, 11, 12), (49.25, 0, 5), (49.25, 12, 12), (53.25, 4, 3),
                (53.25, 8, 9), (57.25, 0, 3), (57.25, 12, 9)):
    e.line(m, x, m+0.25, y)
# 51 and 52: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((51.25, 4, 4), (51.25, 8, None), (52.25, 0, 4), (52.25, 12, None)):
    e.line(m, x, m+0.25, y)
# 90 and 91: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((90, 0, 4), (90.5, 11, 8), (91, 0, 4), (91.5, 11, 8)):
    e.line(m, x, m+5/12, y)

# 44.5: take the six exposed keys to the right of the old
# tip and finish the arc on the right with the original up.
e.handoff(44.5, 5, 6)

# 63: the two short gold guides point outwards. Lift at
# their actual tips, then land left on the slide and right
# on the inward pickup for the next outward flick.
for x, tip, landing in ((4, 1, 0), (9, 12, 7)):
    e.guide_up(63 + 1/6, x, 63.25)
    e.line(63.25, tip, 64, landing)

# 84.5-87: take the outer and inner hits to the same four keys. At
# 88.5 and 92.5 follow the intermediate traces as well. Keep the
# opposite-hand taps and flicks.
for i in range(3):
    e.lead_in(84.5+i, 5, 3, 3)
    e.lead_in(85+i, 0, 3, 3)
    e.lead_in(92.5+i, 7, 6, 12)
    e.lead_in(93+i, 12, 6, 7)
for m, x, y in ((88.5, 5, 0), (89, 0, 5), (89.5, 5, 0)):
    e.lead_in(m, x, 6, y)
save(e, 681, 28)
