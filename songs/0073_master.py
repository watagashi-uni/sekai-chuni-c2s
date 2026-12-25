"""ニア MASTER"""
from song import *
e = start()

# m41.25: The shifted chords still open with both hands.
e.air(41.25, 5, 'AUR')
e.air(41.625, 3, 'AUL')
e.air(42.125, 12, 'AUR')
e.air(42.25, 5, 'AUR')
e.air(42.375, 12, 'AUR')

# m43: carry the lifts across the gap to the next keys.
e.line(43, 0, 43.25, 0)
e.line(43, 12, 43.25, 7)
e.line(44, 0, 44.25, 5)
e.line(44, 12, 44.25, 12)
e.line(47, 0, 47.25, 0)
e.line(47, 12, 47.25, 7)
e.line(48, 0, 48.25, 5)
e.line(48, 12, 48.25, 12)
save(e, 73, 27)
