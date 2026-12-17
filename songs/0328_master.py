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
save(e, 328, 33)
