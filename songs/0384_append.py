"""トワイライトライト APPEND"""
from song import *
e = start()
# 15.625: the hold ends beside two critical traces spaced 1/96 apart.
# The first is two keys wide but it is part of the same outward swipe.
n = e.note(15.6354, 11, ('TAP',))
n.kind, n.flick = 'FLK', 'R'
# 18.875 and 22.875: the critical trace covers exactly the unjudged
# short hold end. Release it while striking the tap immediately beside it.
for m, key in ((18.875, 4), (22.875, 8)):
    e.cut(m, key)
# 19: the travelling arc crosses two separate slide heads. Leave the
# crossings and both short groups of outward traces intact.
# 20 and 20.5: both lifts follow curved guides while the other hand
# keeps its slide. Protect each landing where the hands cross.
for m, key in ((20.25, 5), (20.75, 10)):
    e.long(m, key).ex = True
# 35.958: each critical tap supplies the head of two branches with
# different releases. Start both from one yellow head on each side.
for key in (1, 12):
    e.cut(36 - 1/24, key)
branches = [l for l in e.c.longs if l.tick == e.t(36 - 1/24)]
assert len(branches) == 4
for l in branches:
    l.ex = True

# 33: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(33+5/6, 12, 33+23/24, 8)
save(e, 384, 27)
