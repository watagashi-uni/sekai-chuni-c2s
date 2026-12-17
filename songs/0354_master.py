"""セツナトリップ MASTER"""
from song import *
e = start()
# m10 and 12. Each run has four flicks travelling inward, with
# a tap beside each one. The same hand takes the narrow notes.
# Lift at the ends of the run, not on consecutive eighths.
for m, key, last, direction in ((10, 13, 8, 'AUR'), (12, 1, 7, 'AUL')):
    e.air(m + .25, key, direction)
    e.air(m + .5, last, '')

# m42. Mirror the three accents at 34.25. Lift on the first and
# third, with the middle one grounded. At 49.5, as in 50 and 51,
# only the last of the two same-hand flicks lifts.
e.air(42.25, 12, 'AUR')
e.air(42.375, 10, '')
e.air(49.5, 2, '')

# m58.125. Right is free again after the outer left lift at 58.
# It can also take 58.375 before left takes the wide hit at 58.625.
e.air(58.125, 13, 'AUR')

# m60.75-64.75. Keep the full eight-key hold and every original
# tap on top of it. The taps move from one side to the other.

# m84.25. Four pairs of opposing flicks walk left. The same
# hand would repeat every 0.207 s. Use the first and last pairs.
e.air(84.25, 12, 'AUR')
e.air(84.3125, 9, 'AUL')
e.air(84.4375, 8, '')
e.air(84.625, 5, 'AUR')

# m85.875 and 86.0625. Keep all three hits in each group. The
# last two lifts belong to opposite hands, L-R then R-L.
save(e, 354, 32)
