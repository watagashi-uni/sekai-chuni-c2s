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
save(e, 763, 28)
