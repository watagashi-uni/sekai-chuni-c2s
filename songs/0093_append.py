"""青く駆けろ！ APPEND"""
from song import *
e = start()
# 13.875-15.125: long notes whose edges twitch every 4 ticks: an effect, kept as PJSK draws it
# 67: the left hand swipes from one HOLD to the next 0.03 s later, over a critical trace: it stays
# on the floor, so no AIR and a FLK the way it goes; the HOLD it slides into is an ExTAP
for m, key, right in ((67, 9, False), (67.25, 4, True), (67.5, 9, False), (67.75, 1, True)):
    e.any(m, key)[4].air = ''
    n = e.note(m+6/384, 6); n.kind, n.flick = 'FLK', 'R' if right else 'L'
    e.long(m+12/384, 9 if right else 4).ex = True

# 0, 2 and 84: the right hand comes in from the edge over two
# traces. Keep the first arrow going left like the second one.
for m in (0, 2, 84):
    e.flow(m+.625, m+.75)

# 28-31: sustain the hold releases over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((28.25, 4, 0), (28.75, 0, 4), (29.25, 12, 8), (29.75, 8, 12), (30.25, 4, 0),
                (30.75, 0, 4), (31.25, 12, 8), (31.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 32, 33 and 34: sustain the hold releases over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((32.25, 0, 4), (32.75, 4, 0), (33.25, 8, 12), (33.75, 12, 8), (34.25, 0, 4),
                (34.75, 4, 0)):
    e.line(m, x, m+0.25, y)
save(e, 93, 30)
