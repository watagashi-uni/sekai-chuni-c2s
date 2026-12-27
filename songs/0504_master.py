"""I know 愛脳. MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m2: the same stationary trace pair as m0 and m1, 100 ms
# apart. Hold through to the left tap with a gold head.
e.cut(2.6875, 13)
e.cut(2.75, 13)
e.hold(2.6875, 2.75, 12, 4, ex=True)

# m25/27: plain full-width attacks, with traces turning at the
# edge and returning through centre. The second full-width tap
# halfway through really is a fresh strike on top of the slide.
# Leave the side flicks for the other hand.
e.c.lines.clear()
for m, end in ((25, 1), (27, 13)):
    e.cut(m, 7)
    e.cut(m + .75, end)
    pts = [(m, 0, 16)]
    for n in source.notes:
        if e.t(m) < n.tick <= e.t(m+.75):
            if n.trace:
                pts.append((n.tick/384, *span(n.cell, n.width), n.tick % 96 == 0))
            elif n.tick == e.t(m+.5):
                pts.append((m+.5, 5, 6, False))
    e.slide(*pts)
    e.add('CHR', m+.5, 0, 16)

# m32/35 and 62: the flicks arrive only 25 ms before the next
# head. Keep all the short slides and holds, protecting the heads.
for m, x in ((32, 12), (35, 2)):
    for i in range(3):
        e.long(m + i/4 + 1/32, x).ex = True
for m, x in ((62, 12), (62.1875, 1)):
    e.long(m + 1/32, x).ex = True

# m37: a trace every 67 ms off the left tail, crossing the new
# right slide. Follow them and lift both hands on the last up.
left = e.long(37, 1)
e.clear(37.5, 37.76, ('FLK',))
left.points.extend((n.tick, *span(n.cell, n.width), n.flick == 'U')
                   for n in source.notes if e.t(37.5) < n.tick <= e.t(37.75))
left.air = 'AIR'

# m42: one head fans out to two releases. Protect the headless
# right branch where it shares the left start.
for l in e.c.longs:
    if l.tick == e.t(42.5) and l.points[-1][1] == 11:
        l.ex = True

# 36.75: the centre dots fan out first left, then right.
# Each one starts a swipe beside a real tap on the far side.
e.flick(36.75, 7, 'L')
e.flick(36.875, 7, 'R')

# 0: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(0, 0, 0.25, 0)
# 16, 18 and 22: sustain the slide releases over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((16.6875, 8, 8), (18.6875, 5, 5), (22.6875, 0, 5)):
    e.line(m, x, m+0.1875, y)
# 17 and 20: carry the right-hand slide releases to the next taps while
# the left hand takes the offbeats.
for m, x, y in ((17.6875, 13, 11), (20.6875, 8, 13)):
    e.line(m, x, m+0.3125, y)
# 40 and 41: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((40.75, 8, 11), (41.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 51: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(51.375, 11, 51.625, 9)
# 58: hold both lifts through the rest. Only the side with a new hit
# needs to land.
for m, x, y in ((58, 0, None), (58, 12, 11), (58.5, 0, 0), (58.5, 11, None)):
    e.line(m, x, m+0.1875, y)
save(e, 504, 31)
