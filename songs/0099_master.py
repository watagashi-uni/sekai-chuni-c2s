"""モア！ジャンプ！モア！ MASTER"""
from song import *
e = start()
# m17. The hits on the other half keep the second hand busy.
# With only 149 ms in each repeated pair, lift on the repeat.
# m26. The 1, 2 and 3 are real playable strips. Keep all
# steps of the digits and the double outward flick on three.
# m83.75-84.25. Five pairs switch the lift from side to side,
# giving each hand 297 ms between lifts.

# 32: alternate the flicks, starting on the left. Leave the ground
# notes to the opposite hand.
for m, x, y in ((32.25, 4, 4), (32.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 33: keep the right hand up from the hold release to the next tap
# while the left takes the two taps.
e.line(33.375, 8, 33.75, 12)
# 37, 39 and 40: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((37.75, 11, 12), (39, 12, 8), (39.25, 0, 0), (39.75, 8, 12), (40, 0, 4),
                (40.25, 12, 12), (40.75, 4, 0)):
    e.line(m, x, m+0.25, y)
# 67-73: sustain the slide releases over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x in ((67.75, 8), (69.75, 8), (71.75, 4), (73.75, 4)):
    e.line(m, x, m+0.25, x)
# 68, 70 and 72: hold both slide releases through the rest. Only the
# side with a new hit needs to land.
for m, x, y in ((68.75, 0, None), (68.75, 8, 8), (70.75, 0, 4), (70.75, 8, None), (72.75, 4, 4),
                (72.75, 12, None)):
    e.line(m, x, m+0.25, y)
save(e, 99, 31)
