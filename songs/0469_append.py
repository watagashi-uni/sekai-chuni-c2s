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
save(e, 469, 25)
