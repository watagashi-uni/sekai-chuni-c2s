"""青く駆けろ！ APPEND"""
from song import *
e = start()
# 13.875-15.125: long notes whose edges twitch every 4 ticks, an effect: plain HOLDs
for l in e.c.longs:
    if e.t(13.875) <= l.tick <= e.t(14.875): l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
# 67: the left hand swipes from one HOLD to the next 0.03 s later, over a critical trace: it stays
# on the floor, so no AIR and a FLK the way it goes; the HOLD it slides into is an ExTAP
for m, key, right in ((67, 9, False), (67.25, 4, True), (67.5, 9, False), (67.75, 1, True)):
    e.any(m, key)[4].air = ''
    n = e.note(m+6/384, 6); n.kind, n.flick = 'FLK', 'R' if right else 'L'
    e.long(m+12/384, 9 if right else 4).ex = True
save(e, 93, 30)
