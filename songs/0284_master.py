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
save(e, 284, 32)
