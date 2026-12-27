"""ダブルラリアット APPEND"""
from song import *
e = start()
# 9.125-16.625: each critical tap shifts slightly outwards to a
# critical trace on much the same keys six ticks later. Keep the
# repeated strikes but let each finger stay down for its own trace.
for i in range(31):
    m = 9.125 + i / 4
    a, b = (1, 0) if m < 13 else (9, 12)
    e.cut(m, a)
    e.cut(m + 6/384, b)
    e.slide((m, a, 6), (m + 6/384, b, 4), ex=True)
# 27, 32-33, 43-44, 51-52: PJSK puts the taps on the held strips.
# Keep their widths. At 33.625-33.875 the overlapping slides peel
# off under one hand, which lifts with the last strip.
# 38.25, 42.25 and 66.25: the arc returns to the edge over a trace.
# 38.5, 42.5 and 66.5: both hands flick out over traces 0.027 s later.
# Reach those traces with the ends of the strokes before lifting so
# neither hand has to come back down immediately.
for m, key, edge in ((38.25, 10, 11), (42.25, 4, 0), (66.25, 4, 0),
                     (38.5, 4, 0), (42.5, 10, 11), (66.5, 10, 11)):
    e.cut(m + 6/384, edge)
    e.long(m, key, end=True).points.append((e.t(m) + 6, edge, 5, True))
for m, a, b in ((38.5, 8, 11), (42.5, 3, 0), (66.5, 3, 0)):
    n = e.note(m, a)
    e.cut(m, a)
    e.cut(m + 6/384, b)
    e.slide((m, a, 5), (m + 6/384, b, 5), ex=True, air=n.air)
# 46-46.5: one, two, then three critical taps flick right. Traces
# shrink towards the right edge within 0.054 s. Every one is covered
# by the outer tap during that same flick. Keep all taps and lifts.
# compare.py counts the last trace at 46.25 and the last three at
# 46.5 as missing because their positions are held by the swipe.
# 66, 66.25: each hand taps, crosses a trace and reaches its slide
# in twelve ticks. Start the arc on that tap and pass through the
# trace without striking the same keys a second or third time.
for m, a, b, key in ((66, 0, 1, 3), (66.25, 11, 9, 8)):
    l = e.long(m + 12/384, key)
    e.cut(m, a)
    e.cut(m + 6/384, b)
    l.points[:0] = [(e.t(m), a, 5, True), (e.t(m) + 6, b, 6, False)]
    l.ex = True

# 24: bring both hands in from the outer flicks to the narrower chord.
e.line(24.5, 0, 24.75, 3)
e.line(24.5, 11, 24.75, 9)
# 47 and 48: alternate the flicks over the rests, starting on the
# right.
for m, x in ((47.75, 11), (48.75, 0)):
    e.line(m, x, m+0.25, x)
save(e, 256, 28)
