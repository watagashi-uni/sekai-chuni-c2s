"""嬢王 MASTER"""
from song import *
from draft import path
e = start()
# 36-44: the two gold guides bracket the travelling row of taps,
# crossing before and after it. Keep the bends and route each hairline
# just outside the rounded edges of the keys, in the gaps between rows.
for g in load_pjsk(sys.argv[1]).longs:
    if g.kind != 'GUIDE' or g.tick // 384 not in (36, 40): continue
    base = g.tick // 384
    pts = [(t / 384 - base, x + w/2) for t, x, w, _ in path(g)]
    if pts[0][1] < 2:
        edge = [(.5, 7.5), (1.125, 8.75), (1.875, 11.25),
                (2.3125, 12.25), (3.375, 15.25), (3.5, 15.25)]
    else:
        edge = [(.5, .75), (2.125, 4.75), (3.5, 8.5)]
        pts = [(m, max(x, 11.25) if 3.80 <= m < 3.84 else x) for m, x in pts]
    line = [q for q in pts if q[0] < .5] + edge + [q for q in pts if q[0] > 3.5]
    e.draw(*((base + m, x) for m, x in line), color='YEL')

# 48: the left taps and right traces climb together.
e.note(48.125, 6).flick = 'R'

# 77: the ordinary tap sweeps right on the ground through all three
# inner traces. Only its last trace lifts.
e.c.lines.clear()
e.cut(77, 1)
e.cut(77.25, 13)
e.slide((77, 0, 5), (77.0625, 3, 5, False), (77.125, 5, 6, False),
        (77.1875, 8, 5, False), (77.25, 11, 5), air='AIR')
# 80: keep the continuous zigzag from the right trace. The left hand
# lifts from the taps in the middle while the right sweeps past.
e.long(80, 13).ex = True
# 85.25: the left hand takes the middle lift, then the short left
# hold. The right hand is free for the arrow at 85.4375.
e.air(85.25, 7)
# 107.5: the second sweep starts on a trace as the first ends on the
# right. Preserve the two narrow steps and the final full-width lift.
for m, k in ((107.5, 6), (107.625, 4)): e.long(m, k).ex = True
e.long(107.625, 4).air = 'AIR'

# 1: carry the right flick inwards to the next slide.
e.line(1.5, 12, 1.875, 8)
# 7, 75, 86 and 87: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((7.75, 0, 0), (75.75, 8, 12), (86.75, 11, 12), (87.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 17 and 21: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((17.5, 11), (21.75, 0)):
    e.line(m, x, m+0.25, x)
# 61 and 62: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((61.25, 0, 4), (61.75, 8, 8), (62.25, 8, 8)):
    e.line(m, x, m+1/6, y)
save(e, 465, 33)
