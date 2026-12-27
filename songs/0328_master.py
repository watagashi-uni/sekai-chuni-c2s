"""星界ちゃんと可不ちゃんのおつかい合騒曲 MASTER"""
from song import *
e = start()
# 47, 55, 97 and 105: each eighth releases one hand to lift while
# the other takes the next slide. Keep the 97 and 105 stair steps.
# 91: one right lift before the full-width run. Start the sixteenths
# on the left. At 93 keep both shifting outlines and all their holes.
# 112: the first four chords lift L-R-L-R, then both hands are needed
# for the 68 ms run. Keep its final right lift and land on the left.
e.air(112.375, 11, 'AUR')
# 113: each left-pointing tap spans eight keys. Take 113.125-113.75
# L-R-L-R-L-R, 273 ms per hand. The left is free to start the short
# slide beside the last accent, just like the opposite releases at 47.
for m in (113.125, 113.375, 113.5, 113.625): e.air(m, 7, 'AUL')

# 9 and 13: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((9.25, 0), (13.25, 12)):
    e.line(m, x, m+0.25, x)
# 89: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(89, 12, 89.375, 8)
# 110 and 111: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((110, 4, 3), (110.25, 9, 11), (110.5, 1, 0), (110.75, 12, 12), (111, 0, 1),
                (111.5, 3, 4), (111.75, 8, 8)):
    e.line(m, x, m+0.25, y)
# 114: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(114, 0, 114.25, 0)
# 114 and 118: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x in ((114.25, 12), (118.25, 0)):
    e.line(m, x, m+0.25, x)
# 115, 119 and 128: alternate the flicks, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((115.25, 12, 8), (119.25, 0, 4), (128.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 118: keep the right hand up from the flick to the next slide while
# the left follows the long note.
e.line(118, 12, 118.25, 12)
save(e, 328, 33)
