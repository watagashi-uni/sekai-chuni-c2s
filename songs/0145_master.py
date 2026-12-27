"""ベノム MASTER"""
from song import *
e = start()
# 38 and 66: alternating raised halves of the chord resolve
# into a double lift. Each outer hand can still lift on the
# last offbeat, 197 ms before its next press.
e.air(38.875, 13)
e.air(66.875, 1)

# 6: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(6.875, 0, 7.0625, 0)
# 16 and 28: hold both lifts up to the next chord.
for m, x, y in ((16.75, 0, 0), (16.75, 8, 7), (28.75, 0, 0), (28.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 44: carry the right flick outwards to the next tap.
e.line(44.75, 8, 45, 13)
# 62: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((62, 0), (62.25, 12)):
    e.line(m, x, m+0.25, x)
save(e, 145, 29)
