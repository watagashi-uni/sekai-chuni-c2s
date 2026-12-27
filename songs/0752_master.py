"""アヤノの幸福理論 MASTER"""
from song import *
e = start()
e.flow()

# m7: the central up trace spans the two outward releases.
# Both hands are already lifting. No third rub on the floor.
e.cut(7, 8)

# m20: the first left lift belongs to the slide. Strike the
# right half, then both halves, then the whole field once.
e.clear(20.25, 20.51)
e.clear(20.75, 20.76)
e.long(20, 0).air = 'AUL'
e.add('CHR', 20.25, 5, 11, air='AUR')
e.add('TAP', 20.5, 0, 8, air='AUL')
e.add('TAP', 20.5, 8, 8, air='AUR')
e.add('TAP', 20.75, 0, 16, air='AIR')

# 8.75: both outer flicks return to one narrower tap. Bring
# the tips in over their own halves of the landing.
e.land_pair(8.75, 0, 11, 9, 8)
e.kind(20.75, 0, 'CHR')
e.line(20.75, 0, 21, 5)

# 5: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(5.125, 8, 5.375, 13)
# 24 and 32: alternate the flicks over the rests, starting on the left.
for m, x in ((24.625, 0), (32.625, 8)):
    e.line(m, x, m+0.125, x)
# 27: carry both flicks to the left in parallel across the rest.
e.line(27.75, 3, 27.875, 0)
e.line(27.75, 11, 27.875, 7)
# 28 and 36: keep both hands up from the slide releases to the next
# pair of hits.
for m, x, y in ((28.75, 0, 5), (28.75, 8, 12), (36.75, 0, 0), (36.75, 8, 7)):
    e.line(m, x, m+0.125, y)
# 36: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(36.5, 11, 36.625, 12)

# 42.55: all eight traces move right. Follow the accelerating spacing
# as written, including the first three on the left.
for tick, key in ((213, 1), (228, 4), (240, 5)):
    e.flick(42 + tick/384, key, 'R')

# 16 and 38: each gold strike has its own short guide to an outside
# trace three ticks later. Alternate first, then swipe with the hand
# opposite the lift, keeping the four real taps on the other side.
for i in range(4):
    e.add('FLK', 16.625 + i/8 + 1/128, 0 if i%2 else 11, 5, flick='L' if i%2 else 'R')
for i, (x, w) in enumerate(((9, 7), (11, 5), (12, 4), (0, 4))):
    e.add('FLK', 38.625 + i/8 + 1/128, x, w, flick='R' if x else 'L')
save(e, 752, 27)
