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
save(e, 469, 27)
