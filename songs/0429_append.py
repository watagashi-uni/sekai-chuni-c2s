"""はぐ APPEND"""
from song import *
e = start()
# 6.75: the critical tap spans 5-11 over a headless hold on 5-8. Strike the
# full tap once and keep only the held fingers down for the rest of the eighth.
e.cut(6.75, 6)
e.drop(6.75, 6)
e.slide((6.75, 5, 6), (6.75 + 4/384, 5, 3, False), (6.875, 5, 3), ex=True)
# 27, 51: a full-width upward trace on two unjudged hold ends. The holding
# hand lifts from both ends. At 51 the right hand takes the headless slide
# starting under that trace, with a yellow head to catch the handoff.
for m, keys in ((27, (8, 12)), (51, (0, 4))):
    e.cut(m, 7)
    for key in keys:
        e.long(m, key, end=True).air = 'AIR'
e.long(51, 9).ex = True
# 34.208-34.5: a plain tap leads seven traces out and back every 1/24. Follow
# the guide on the ground through the turn instead of lifting over the traces.
line, = e.c.lines
assert line.points[0][0] == e.t(34 + 5/24)
e.c.lines.remove(line)
e.cut(34 + 5/24, 2)
e.cut(34.5, 5)
e.slide((34 + 5/24, 1, 3), (34.375, 12, 3, False), (34.5, 4, 3))
# 56.625: the left half of a full-width critical tap flicks left. Leave the
# other half for the hand releasing the holds, mirroring 56.875. The draft
# puts a one-key tap under the flick instead.
e.place(56.625, 0, 8, 8)
# 61: the last short guide runs from a tap straight into the final slide.
# Give its head the same protection as the preceding guided swipes.
e.long(61, 3).ex = True

# 24 and 48: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((24.75, 1, None), (24.75, 9, 12), (48.75, 1, 0), (48.75, 9, None)):
    e.line(m, x, m+0.25, y)
save(e, 429, 29)
