"""ラグトレイン MASTER"""
from song import *
e = start()

# m74.75: Keep the source lifts on the original hits and releases.
e.air(74.75, 12, 'AIR')

# m19.875: carry the lifts across the gap to the next keys.
e.line(19.875, 0, 20.125, 0)
e.line(19.875, 7, 20.125, 7)
e.kind(47.875, 0, 'CHR')
e.line(47.875, 0, 48.125, 0)
e.kind(47.875, 7, 'CHR')
e.line(47.875, 7, 48.125, 7)
e.kind(57.875, 0, 'CHR')
e.line(57.875, 0, 58.125, 0)
e.kind(57.875, 7, 'CHR')
e.line(57.875, 7, 58.125, 7)

# m34-40: one stationary guide takes all 26 traces.
# Switch the holding hand as the taps move to the other edge.
e.clear(34, 40.51, kinds=('FLK',), keys=(7, 9))
e.cut(34, 4)
e.hold(34, 40.5, 4, 8)

# 14, 18 and 73: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((14, 12, 8), (18, 0, 4), (73.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 60-67: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((60.75, 8, 12), (64.25, 8, 12), (64.75, 0, 0), (65.25, 8, 12), (67.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 61: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(61.25, 0, 61.5, 0)
# 70: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(70, 11, 70.25, 12)
# 71: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(71, 0, 71.375, 0)
save(e, 469, 27)
