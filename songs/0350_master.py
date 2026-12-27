"""眠らせ姫からの贈り物 MASTER"""
from song import *
e = start()

# m44.375: Keep the source lifts on the original hits and releases.
e.air(44.375, 0, 'AIR')

# m24.75: carry the lifts across the gap to the next keys.
e.line(24.75, 5, 25, 0)
e.kind(24.75, 12, 'CHR')
e.line(24.75, 12, 25, 11)
e.kind(28.75, 0, 'CHR')
e.line(28.75, 0, 29, 0)
e.line(28.75, 7, 29, 11)
e.line(32.75, 0, 33, 0)
e.kind(32.75, 12, 'CHR')
e.line(32.75, 12, 33, 11)

# 24, 28 and 32: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x in ((24.5, 12), (28.5, 0), (32.25, 0), (32.5, 12)):
    e.line(m, x, m+0.25, x)
# 32: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(32, 12, 32.25, 12)
# 44: carry the paired flicks over the gap to the two new heads.
e.line(44.5, 0, 44.75, 0)
e.line(44.5, 8, 44.75, 11)
# 46 and 66: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x, y in ((46, 8, 11), (46.5, 8, 11), (46.75, 4, 0), (66, 12, 12)):
    e.line(m, x, m+0.125, y)
# 50: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(50, 5, 50.1875, 0)
# 63 and 65: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((63, 12), (65, 0)):
    e.line(m, x, m+0.125, x)
save(e, 350, 27)
