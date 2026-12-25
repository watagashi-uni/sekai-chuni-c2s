"""再会 MASTER"""
from song import *
e = start()
e.flow()

# m67: both traces sit on the shared two-key release.
e.cut(67.5, 7)
e.long(67.5, 7, end=True).air = 'AIR'

# m59.25: The four up flicks alternate hands at 109 ms per hit.
e.air(59.25, 0, 'AIR')
e.air(59.3125, 8, 'AIR')
e.air(59.375, 0, 'AIR')

# m27.5: carry the lifts across the gap to the next keys.
e.line(27.5, 0, 27.75, 0)
e.line(27.5, 8, 27.75, 11)
e.line(29.5, 0, 29.75, 0)
e.line(29.5, 11, 29.75, 11)
e.line(31.5, 0, 31.75, 0)
e.line(31.5, 11, 31.75, 11)

# m48.125: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(48.125, 4, 'CHR')
e.kind(49.9375, 4, 'CHR')
save(e, 830, 27)
