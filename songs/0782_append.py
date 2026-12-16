"""プシ APPEND"""
from song import *
e = start()
# 9.625, 13.625: two notes held for 1/4, one a hand, that shake every 4 to 8 ticks: held where they start
for m, key in ((9.625, 9), (9.875, 2), (13.625, 9), (13.875, 2)): l = e.long(m, key); l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
# 11.875: a trace on the end of the hold, while the other hand starts the next: the end, not a FLICK
e.cut(11.875, 8)
# 81.6-83.75: the two inner ones of four long slides shake, up to every 4 ticks over half the field:
# straight on to their ends, two slides a hand side by side
for l in e.c.longs:
    if l.tick == e.t(76) and l.last == e.t(83.75): l.points = [q for q in l.points if not e.t(81.63) < q[0] < e.t(83.75)]
save(e, 782, 35)
