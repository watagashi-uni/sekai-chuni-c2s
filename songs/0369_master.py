"""メランコリック MASTER"""
from song import *
e = start()
# m56.25: follow the guide on the floor from the non-flick head.
e.ground()

# m9: the guide ends on a flick. Lift from the strip.
e.long(9, 0, end=True).air = 'AUL'
e.long(80, 0, end=True).air = 'AUR'

# m41.75: carry the lifts across the gap to the next keys.
e.line(41.75, 0, 42, 0)
e.kind(41.75, 7, 'CHR')
e.line(41.75, 7, 42, 11)
e.line(62.75, 0, 63, 0)
e.line(62.75, 8, 63, 7)
e.line(70.75, 3, 71, 0)
e.line(70.75, 8, 71, 8)

# 11, 54 and 82: sustain the flicks over the long notes on the other
# side. Land on the next slide for that hand.
for m, x, y in ((11, 0, 0), (54, 11, 12), (82, 12, 12)):
    e.line(m, x, m+0.25, y)
# 12: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(12.5, 12, 12.875, 9)
# 44: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(44.75, 0, 45, 0)
# 45: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(45, 12, 45.1875, 8)
# 52 and 57: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((52.75, 12, 12), (57.75, 0, 3)):
    e.line(m, x, m+0.25, y)
# 73: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((73.25, 0), (73.5, 11)):
    e.line(m, x, m+0.25, x)
# 82: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(82.5, 0, 82.75, 0)
save(e, 369, 27)
