"""ラグトレイン APPEND"""
from song import *
e = start()
# 25.75: both outer strips end under one full-width up trace. Either hand
# can take it. Put the lift on the right release and leave the left free.
e.cut(25.75, 8)
e.long(25.75, 13, end=True).air = 'AIR'

# 52-54 and 60-62: the speed flashes split each stationary column into
# pieces. Only the first piece has a head. Keep the pulses as visible
# nodes, including the three-tick overlaps, with no second strike.
for m, x, seams in ((52, 0, [52.25]), (52.25, 4, [52.5]), (52.5, 8, [52.75]),
                    (60.25, 0, [61.25]), (60.25, 4, [60.5, 61.5]),
                    (60.5, 8, [60.75, 61.75])):
    l = e.long(m, x)
    l.kind = 'SLD'
    for q in seams:
        tail = e.long(q, x)
        l.points[-1:] = tail.points
        l.air = tail.air
        e.c.longs.remove(tail)

# 57.625: lift off the short hold with the left hand. The right hand
# takes the far right up flick 204 ms later.
e.long(57.5, 9).air = 'AIR'

# 64-65: both traces of each 51 ms swipe point inward, from the gold
# tap towards the centre. Leave the matching stationary short holds.
for m, direction in ((64, 'R'), (64.5, 'L'), (65, 'R'), (65.5, 'L')):
    for step in (1, 2):
        e.note(m + step/64, 7 if direction == 'R' else 8, ('FLK',)).flick = direction

# 16, 17, 54, 55, 62 and 63: alternate the releases over the rests,
# starting on the left.
for m, x, y in ((16.25, 0, 4), (17.25, 8, 12), (54.25, 0, 4), (55.25, 8, 12), (62.25, 0, 4),
                (63.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 27 and 31: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((27.125, 0, 1), (27.125, 12, None), (31.125, 0, None), (31.125, 12, 12)):
    e.line(m, x, m+0.25, y)
# 70: keep the right hand up from the flick to the next hold while the
# left follows the long note.
e.line(70.875, 11, 71.125, 8)
# 71: keep the left hand up from the hold release to the next tap while
# the right follows the long note.
e.line(71.125, 4, 71.375, 4)
save(e, 469, 25)
