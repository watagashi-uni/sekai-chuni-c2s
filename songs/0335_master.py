"""トラッシュ・アンド・トラッシュ！ MASTER"""
from song import *
e = start()
# m19 and 27. Hold the longer moving part across the two
# short strokes, with the lift on its release.
# m78-81. Preserve each tempo step from 220 down to 177 and
# back. Switch hands on the waves at 81. The inside edge of
# the tap at 81.75 stays just outside the bend.

# 1 and 85: bring each raised hand back on its next tap after the gap.
for m, x, y in ((1, 12, 8), (85, 13, 8), (85.25, 0, 5)):
    e.line(m, x, m+0.25, y)
# 7, 11 and 12: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x, y in ((7.75, 0, 0), (11.75, 12, 12), (12, 0, 4)):
    e.line(m, x, m+0.25, y)
# 18 and 26: bring each raised hand back on its next slide after the
# gap.
for m, x, y in ((18.25, 0, 0), (18.75, 8, 12), (26.25, 8, 8), (26.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 40 and 44: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x in ((40.5, 0), (44, 0), (44.5, 11)):
    e.line(m, x, m+0.25, x)
# 85: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(85.5, 13, 85+11/12, 8)
# 100 and 104: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((100.5, 12), (104, 11), (104.5, 0)):
    e.line(m, x, m+0.25, x)
save(e, 335, 31)
