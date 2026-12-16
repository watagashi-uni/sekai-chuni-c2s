"""Journey APPEND"""
from song import *
e = start()
# 5.75, 7.25, 9.75, 79.75, 83.75 and the answers to them: a critical trace beside the note that was
# just struck, 0.03 s after it, along a guide: the hand swipes outwards, it does not strike twice
for m, key, way in ((5.765625, 14, 'R'), (5.890625, 1, 'L'), (7.265625, 2, 'L'), (9.765625, 1, 'L'), (9.890625, 14, 'R'),
                    (79.765625, 14, 'R'), (79.890625, 1, 'L'), (83.765625, 1, 'L'), (83.890625, 14, 'R')):
    n = e.note(m, key); n.kind, n.flick = 'FLK', way
# 24, 67: two broad slides that change sides four times in 0.23 s, an effect: a hold a hand
for m in (24, 67):
    for key in (1, 14): l = e.long(m, key); l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
# 39-40.9: the inner edge of the slide at the right shakes every 6 ticks: a hold, the keys beside it free
l = e.long(39, 14); l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
# 53.5: one that shakes wider and wider up to the whole field and back: its outline
l = e.long(53.5, 8); l.points = [l.points[0], (e.t(53.6641), 0, 16, False), (e.t(53.8047), 0, 16, False), l.points[-1]]
# 57.5, 58: the arm comes over from its AIR line, strikes and sweeps back along the floor to where the
# next line starts: no AIR off the first note of that
e.air(57.5, 14, ''); e.air(58, 12, '')
# 86.7: the guide only leads the hand back over the last two traces: not drawn
e.c.crushes = [z for z in e.c.crushes if z.tick < e.t(86.6)]
save(e, 235, 32)
