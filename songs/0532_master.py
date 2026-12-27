"""レイヤーノート MASTER"""
from song import *
e = start()
e.flow()

# m6.5: carry the lifts across the gap to the next keys.
e.kind(6.5, 12, 'CHR')
e.line(6.5, 12, 6.625, 9)
e.kind(8.5, 1, 'CHR')
e.line(8.5, 1, 8.625, 4)

# 7: the six return traces go left from the tip. Keep all
# six as one brush and strike the right tap independently.
for m, x in ((7+1/48, 7), (7+4/48, 3)):
    e.flick(m, x, 'L')

# 16: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(16.75, 1, 16+23/24)
e.line(16.75, 9, 16+23/24, 8)
# 17: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(17+11/24, 0, 17+7/12)
e.line(17+11/24, 12, 17+7/12, 13)
# 23: carry the right flick inwards to the next tap.
e.line(23.75, 12, 23+5/6, 8)
# 24: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x, y in ((24.25, 0, 4), (24.75, 12, 8)):
    e.line(m, x, m+0.125, y)
# 25 and 36: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((25.25, 0, 4), (25.25, 12, None), (36, 0, 3), (36, 11, None)):
    e.line(m, x, m+1/12, y)
# 28 and 32: hold both lifts up to the next chord.
for m, x, y in ((28, 0, 0), (28, 8, 13), (32, 0, 0), (32, 9, 11)):
    e.line(m, x, m+0.125, y)
save(e, 532, 27)
