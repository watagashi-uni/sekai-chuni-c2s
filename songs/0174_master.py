"""いーあるふぁんくらぶ MASTER"""
from song import *
e = start()
# 64.5 and 65.5: one hand flicks to the side twice, a step further out
# each time, 0.21 s apart. The other one has a tap and then a strip.
e.air(64.5, 6, 'AUL')
e.air(65.5, 8, 'AUR')

# 2 and 68: a full-width double flick with a rest after it. Up with
# both hands and down on the next pair.
e.line(2, 0, 2.25, 0)
e.line(2, 12, 2.25, 8)
e.line(68, 0, 68.5, 0)
e.line(68, 13, 68.5, 13)
# 70: the left hand holds the wide strip that narrows for two bars and
# the right one has nothing until it is over. It stays up that long.
e.line(70, 13, 72.125, 9)

# 8 and 9: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((8, 0, 4), (9, 12, 8)):
    e.line(m, x, m+0.25, y)
# 19: keep both hands up from the slide releases to the next pair of
# hits.
e.line(19.75, 0, 20, 0)
e.line(19.75, 12, 20, 12)
# 31, 36 and 40: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((31.75, 11, 12), (36, 0, 0), (36.25, 11, 12), (40, 11, 8), (40.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 46: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(46, 0, 46.25, 0)
# 50: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(50, 0, 50.25, 0)
# 64 and 65: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((64.625, 0), (65.625, 12)):
    e.line(m, x, m+0.25, x)
save(e, 174, 28)
