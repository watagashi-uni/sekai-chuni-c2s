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
save(e, 174, 28)
