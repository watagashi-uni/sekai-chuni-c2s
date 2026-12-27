"""Un-Lock MASTER"""
from song import *
e = start()

# 43-46: both hands are flicked out on every eighth, 0.23 s apart,
# after a tail or a tap of the middle. The draft kept every other lift.
for m in (43.625, 44.625, 45.625):
    e.air(m, 1, 'AUL'); e.air(m, 14, 'AUR')
e.air(43.5, 1); e.air(43.5, 14)
for m in (44.5, 45.5, 46): e.air(m, 7)
e.air(46.125, 2, 'AUL'); e.air(46.125, 13, 'AUR')
# 60.875 and 68.875: broad flicks to and fro, the hands in turn.
# 69.375: the first of the two over the whole field.
e.air(60.875, 9, 'AUR'); e.air(68.875, 7, 'AUR'); e.air(69.375, 8)

# 30.375: both tails end on a flick, the bar is empty up to the pair
# of slides. 46.5: the same from the full field into the middle.
e.line(30.375, 6, 30.75, 1); e.line(30.375, 14, 30.75, 8)
e.line(46.5, 2, 46.75, 6); e.line(46.5, 13, 46.75, 9)
# 47.5-50.5: one hand draws the long curve, the other was flicked
# off and has nothing until the next curve starts from its side.
for m, x, end in ((47.5, 13, 48.5), (48.5, 2, 49.5), (49.5, 13, 50), (50, 2, 50.5)): e.line(m, x, end, x)

# 18: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(18.6875, 12, 18.875, 8)
# 47: keep both hands up from the slide releases to the next pair of
# hits.
e.line(47.25, 0, 47.5, 0)
e.line(47.25, 12, 47.5, 11)
# 70: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((70, 8, 12), (70.375, 0, 0)):
    e.line(m, x, m+0.1875, y)
save(e, 393, 28)
