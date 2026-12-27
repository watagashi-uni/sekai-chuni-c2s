"""インビジブル MASTER"""
from song import *
e = start()
# m61.625-63.375. Keep all the sawtooth changes of width and
# direction. The short taps are at the releases, not extra heads.

# m75. The full-width up can be taken on the left. The three
# rapid taps in its span go R-L-R, giving left 0.156 s to return.
# This is one group before the final lift and the following rest.

# m109. The four outward doubles are 0.156 s apart. Retain all
# eight gold hits. The first and last chords are 0.469 s apart
# and both can lift, with the middle two on the ground.
e.air(109, 3, 'AUL')
e.air(109, 13, 'AUR')

# 28: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(28.5, 0, 29, 0)
# 31 and 33: alternate the flicks over the rests, starting on the
# right.
for m, x in ((31.5, 12), (33.5, 0)):
    e.line(m, x, m+0.25, x)
# 48: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(48, 0, 48.25, 4)
# 48: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(48.5, 12, 48.6875, 8)
# 49: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(49, 0, 49.25, 0)
# 50: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(50.25, 12, 50.5, 12)
# 59 and 109: keep both hands up from the lifts to the next pair of
# hits.
for m, x in ((59.75, 0), (59.75, 11), (109.375, 0), (109.375, 8)):
    e.line(m, x, m+0.25, x)
save(e, 284, 32)
