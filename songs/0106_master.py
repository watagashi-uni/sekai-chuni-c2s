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
save(e, 106, 29)
