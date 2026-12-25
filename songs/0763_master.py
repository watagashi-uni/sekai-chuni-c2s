"""ハイドレンジア MASTER"""
from song import *
e = start()
# m4.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m60: strike the full tap once and lift on its overlaid trace.
for m, x in ((60.75, 5), (60.875, 0)):
    e.cut(m, x+1)
    e.place(m, x, x, 11)
    e.air(m, x)

# m65-66: only the three keys outside the release need a swipe.
e.place(65.75, 0, 0, 3)
e.place(66, 15, 13, 3)

# m6.75: the guide ends on a flick. Lift from the strip.
e.long(6.75, 0, end=True).air = 'AIR'

# m30.5: carry the lifts across the gap to the next keys.
e.kind(30.5, 3, 'CHR')
e.line(30.5, 3, 30.75, 0)
e.line(30.5, 8, 30.75, 11)
e.line(32.5, 4, 32.75, 0)
e.line(32.5, 12, 32.75, 8)
e.line(52.5, 0, 52.75, 0)
e.line(52.5, 8, 52.75, 8)
e.kind(54.5, 0, 'CHR')
e.line(54.5, 0, 54.75, 3)
e.kind(54.5, 11, 'CHR')
e.line(54.5, 11, 54.75, 8)

# m26: alternate across the full width from the wide tail.
for m, direction in ((26.5625, 'L'), (26.625, 'R'), (26.6875, 'L'), (26.75, 'R')):
    e.note(m, 0).flick = direction
save(e, 763, 28)
