"""お気に召すまま MASTER"""
from song import *
e = start()
# 12: both right ups are free beside the left arc.
e.air(12.125, 12)
# 55: sustain the left lift until the original left return tap.
e.kind(55.25, 1, 'CHR')
e.line(55.25, 1, 55.625, 1)

# 59: the alternating runs rest on the two right slide exits
# after 70 ms. Keep both true attacks and protect their timing.
for m, x in ((59+1/24, 12), (59+13/24, 8)):
    e.kind(m, x, 'CHR')

# 4 and 10: alternate the flicks over the rests, starting on the right.
for m, x, y in ((4.25, 13, 12), (10.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 12: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(12.25, 12, 12.625, 12)
# 60: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(60.25, 9, 60.5, 13)
# 62: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(62.25, 5, 62.5, 0)
save(e, 106, 29)
