"""初音ミクの消失−劇場版− MASTER"""
from song import *
e = start()
# 23-25: the six little swipes from the middle go outwards. Keep
# both traces in each and the separate attacks on the other side.
# 90 and 98: the three eight-key accents overlap. Take the first
# run R-L-R (keys 10, 4, 7), then the mirror L-R-L (5, 11, 8).
# Even at 240 BPM one hand has 333 ms between its lifts.
e.air(90.5, 10)
e.air(98 + 2/3, 9)
# 102.5: both gold sweeps keep their narrow steps. The left pickup
# and especially the full-width taper come just 42 ms after a moving
# release. Use the gold heads and preserve the lift at 107.
for m, k in ((102.5, 12), (102.75, 2), (103, 7)): e.long(m, k).ex = True
save(e, 709, 33)
