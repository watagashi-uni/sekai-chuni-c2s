"""腐れ外道とチョコレゐト EXPERT"""
from song import *
e = start()
# 4-18, 43 and 127: the short pairs of lifts are a beat
# apart. Keep both, including the single beside the slide.
for m, k in ((4.75, 12), (5.75, 12), (8.75, 1), (9.75, 1), (13.75, 6),
             (17.75, 8), (18, 12), (43.125, 5), (127.75, 1)):
    e.air(m, k)

# 28-29 and 44-45: the lifted hand lands at the edge as
# the other strip comes in. 122: the right hand stays up
# beside the long winding left strip until the rest.
for m, k, end in ((28, 9, 13), (29, 5, 1), (44, 5, 1), (45, 9, 13)):
    if m in (29, 45): e.kind(m, k, 'CHR')
    e.line(m, k, m + .375, end)
e.kind(122, 10, 'CHR')
e.line(122, 10, 125)

# 31 and 47: four pairs of simultaneous up flicks move
# across the lane. Keep both lifts at all four positions.
for m in (31, 47):
    for i in range(4):
        for k in (1, 13): e.air(m + i/4, k)

# 57 and 105: eight alternating up flicks, 231 ms per hand.
# At 105 take the two centre hits with different hands.
for m, keys in ((57, (12, 5, 10, 4, 9, 2, 8, 1)),
                (105, (12, 1, 6, 6, 12, 1, 6, 6))):
    for i, k in enumerate(keys): e.air(m + i/8, k)

# 116-119: lift on every downbeat, first on the right,
# then on the left. The other hand has all the offbeats.
# Keep the broad staggered strips and taps at 132-135 intact.
for i in range(6):
    e.air(116 + i/4, 13)
    e.air(118 + i/4, 1)
save(e, 250, 30)
