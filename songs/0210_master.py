"""雨とペトラ MASTER"""
from song import *
e = start()
# 46, 54, 70 and 78: each arc runs into the key played
# 77 ms after its tip. Keep the intervening opposite hit intact.
for m, x in ((46, 7), (54, 5), (70, 0), (78, 12)):
    e.kind(m+.6875, x, 'CHR')

# 66: hold the up after the strobing wide strip until the
# entrance of the new chord, without changing the flash.
e.line(66.5, 7, 67)
e.long(67, 1).ex = True

# 3-7 and 83-87: bring each raised hand back on its next tap after the
# gap.
for m, x in ((3, 0), (7, 12), (83, 12), (87, 0)):
    e.line(m, x, m+0.25, x)
# 9 and 89: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((9.5, 0, None), (9.5, 12, 12), (89.5, 0, 0), (89.5, 12, None)):
    e.line(m, x, m+0.25, y)
# 19 and 63: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m in (19, 63):
    e.line(m, 12, m+0.25, 12)
# 27 and 35: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((27, 12), (35, 0)):
    e.line(m, x, m+0.25, x)
# 43 and 51: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((43.375, 12), (51.375, 0)):
    e.line(m, x, m+0.25, x)
# 44, 52, 68 and 76: sustain the slide releases over the long notes on
# the other side. Land on the next hit for that hand.
for m, x in ((44.75, 12), (52.75, 0), (68.5, 12), (68.75, 0), (76.5, 0), (76.75, 12)):
    e.line(m, x, m+0.25, x)
save(e, 210, 29)
