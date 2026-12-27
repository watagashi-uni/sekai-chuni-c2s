"""Masquerade APPEND"""
from song import *
e = start()
# 0-8, 40-50: slides that narrow in the middle and swell back out (hourglasses), 10-17, 30, 38, 62:
# slides that shake: effects, kept as PJSK draws them.
# 15-15.25: the held slide swings left and back to the right while the other hand's critical traces
# go left under it: the hands do not cross, the right one takes the slide's end as it comes over.
# 21.69: hands.py counts a 5-key leap here (the end of a slide at 13-16, then 8-11 1/32 later). The
# taps 5-8, 8-11, 5-8 are one hand's roll with two fingers, as PJSK has them; the other hand only lets go.
# 42.75, 66.75: three traces 1/96 apart widening to the right as the other hand flicks up: one swipe of
# FLKs, left as the draft has them.

# 42.75: follow the left release rightwards through all three
# widening traces as the right hand lifts off the other half.
e.flow(42.75, 42.78125)

# 8, 12 and 14: carry the left-hand flicks to the next hits while the
# right hand takes the long notes.
for m, x, y in ((8, 3, 3), (12, 3, 4), (14, 3, 4)):
    e.line(m, x, m+0.25, y)
# 43-50: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((43, 3, 4), (43.5, 11, 9), (44, 4, 1), (44.5, 8, 12), (46, 1, 1), (48.75, 8, 9),
                (50, 0, 1)):
    e.line(m, x, m+0.25, y)
# 53: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(53.25, 0, 53.4375, 5)
# 53: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(53.75, 8, 53.9375, 7)
# 54: carry the left-hand flicks to the next taps while the right hand
# takes the offbeats.
for m, x, y in ((54, 0, 5), (54.25, 0, 4)):
    e.line(m, x, m+0.125, y)
save(e, 746, 31)
