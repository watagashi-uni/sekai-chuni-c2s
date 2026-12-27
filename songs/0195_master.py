"""PaⅢ.SENSATION MASTER"""
from song import *
e = start()
# 54: both middle ups come from the left hand alongside the
# far right tap. Lead it out to the left of the returning chord.
e.line(54, 7, 54.25, 1)
e.line(54.5, 7, 54.75, 1)

# 10 and 14: alternate the flicks over the rests, starting on the left.
for m, x in ((10+11/12, 0), (14+11/12, 12)):
    e.line(m, x, m+0.25, x)
# 56 and 60: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((56+11/12, 0), (60+11/12, 12)):
    e.line(m, x, m+1/3, x)
# 74 and 82: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((74.75, 12), (82.75, 0)):
    e.line(m, x, m+0.25, x)
# 87: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(87, 11, 87.25, 11)
# 87: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(87.75, 0, 88, 0)
save(e, 195, 29)
