"""夜咄ディセイブ MASTER"""
from song import *

e = start()
# m51.6875-52.3125: mirrored pairs of chords. The centre
# swipe in the second pair is still the left hand, just 231 ms
# after the outside one. Match the right pair: lift on the second.
e.air(52.1875, 1, '')
# m53.5: keep all 50 points of the flashing wedge. Keep the
# distinct heads on neighbouring keys at m56.75 and m67-68.
save(e, 81, 30)
