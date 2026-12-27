"""魔法みたいなミュージック！ MASTER"""
from song import *
e = start()
# m63.75. Keep the right wave through all four outside hits.
# m91-92. The two single musical notes and the following
# beamed pair are real slides. Preserve their stems, flags
# and separate heads, including the opposite taps at 91.
# m116.167. The accent in the wake of the bend stays gold.

# 1 and 15: hold both lifts up to the next chord.
for m, x, y in ((1, 0, 5), (1, 8, 12), (15, 0, 0), (15, 8, 7)):
    e.line(m, x, m+0.25, y)
# 14 and 112: alternate the slide releases, starting on the right.
# Leave the long notes to the opposite hand.
for m, x in ((14, 12), (112, 0)):
    e.line(m, x, m+0.5, x)
# 21: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(21+11/12, 12, 22.25, 12)
# 41: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(41+11/12, 0, 42.25, 0)
# 112: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(112+11/12, 0, 113+1/6)
e.line(112+11/12, 8, 113+1/6, 8)
save(e, 317, 31)
