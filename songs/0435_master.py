"""リレイアウター MASTER"""
from song import *

e = start()
# m14 and 42: keep the marks on the opening strips.
# m63-64.625: the short alternating strips shake while the
# tempo falls from 151 to 23. Preserve each head and jump.
# m77.9375: the duplicated guides draw one heart on the
# double hold. Trace its outline once, leaving the middle open.
half = [(0, 0), (1.5, 2), (3.67, 6), (5.33, 12), (6.33, 18),
        (6.67, 24), (6.5, 29), (6.1, 33), (5.6, 36), (4.9, 38),
        (4.2, 39), (3.33, 40), (2.46, 39), (1.76, 38), (1.06, 36),
        (.56, 33), (.16, 29), (0, 24)]
for side in (-1, 1):
    e.draw(*((77.9375 + t/384, 8 + side*x) for x, t in half), color='BLK')
# m78.89: the two short marks inside the next broad strip.
for x in (7+1/3, 14):
    write(e, 78 + 347/384, 1/384, [arc(0, 0, 1.15, 3.5, 0, 2, 12)], x)

# m81-83: stay on the middle strip with one finger. The
# other hand travels the outside curves and takes the ups.
# m92.75: the same heart flashes in three ticks at 16x.
# Draw one path per side without starting a playable slide.
for side in (-1, 1):
    for path in (((0, 0), (5.33, 1), (6.67, 2), (3.33, 3)),
                 ((0, 2), (3.33, 3))):
        e.draw(*((92.75 + t/384, 8 + side*x) for x, t in path), color='YEL')
for piece in e.c.crushes:
    if piece.tick >= e.t(92.75):
        piece.shape = 'DEF'

# 15 and 29: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((15, 12), (29, 0)):
    e.line(m, x, m+0.25, x)
# 29: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(29.25, 12, 29.5, 12)
# 30 and 34: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((30.75, 0, 3), (34.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 38: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((38.5, 11, 8), (38.75, 0, 3)):
    e.line(m, x, m+0.25, y)
# 55 and 85: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((55, 0, 3), (55.25, 11, 11), (55.5, 0, 3), (85, 0, 0)):
    e.line(m, x, m+0.25, y)
# 85-91: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((85.75, 12, 8), (86.75, 12, 12), (89.75, 0, 4), (90.75, 0, 0), (91.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 88: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(88.25, 12, 88.5, 9)
save(e, 435, 30)
