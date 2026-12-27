"""初音狂奏曲第01番「彗惺」 EXPERT"""
from song import *
from draft import path
e = start()

# 0, 17, 19, 25-26, 45-46, 84-85 and 130-131:
# all twenty guides begin with actual strikes, not lifts.
# Follow the original strokes on the floor, keeping the
# tight corners at 17 and 19 and the longer return at 84.
e.c.lines.clear()
for g in e.source.longs:
    if g.kind != 'GUIDE': continue
    m = g.tick/384
    if 85.75 <= m < 89: continue
    pts = path(g)
    e.cut(m, pts[0][1])
    e.cut(g.last/384, pts[-1][1])
    if m in (17.75, 19.25, 84):
        x, y, w = {17.75: (11, 6, 5), 19.25: (5, 11, 5), 84: (12, 7, 4)}[m]
        e.glide(w, (m, x), ((m + g.last/384)/2, y), (g.last/384, x), ex=g.ex)
    else:
        e.c.longs.append(Long('SLD', pts, ex=g.ex))

# 50, 75, 83, 98 and 108: use the lifted hand through
# each break, with a real landing. At 83 the right hand
# stays up beside the turning left strip for a full bar.
e.line(50, 5, 50.5, 8)
e.line(75.5, 4, 76, 1)
e.line(75.5, 8, 76, 9)
e.line(83, 12, 84, 12)
e.line(98.5, 1, 99, 1)
e.line(98.5, 12, 99, 10)
e.line(108, 7, 110, 4)
e.long(110, 4).ex = True

# 85, 87 and 88: the tap starts a fast brush. Keep the
# moving flicks, including all four one-way runs in 88.
for n in e.c.notes:
    if n.kind != 'FLK': continue
    if n.tick < e.t(86): n.flick = 'R'
    if n.tick // 384 == 88: n.flick = 'RL'[(n.tick // 48) % 2]

# 17-19, 45-46, 85-90 and 130-132: on each return the
# previous finger may still be leaving the target lane.
# Protect the real offbeat hits without joining them to the tip.
for m, k in ((17.1875, 4), (18.0625, 12), (19.5625, 8),
             (85.3125, 5), (85.6875, 7), (86.5625, 5),
             (89 + 1/3, 5), (90.8125, 4)):
    e.kind(m, k, 'CHR')
for m in (45, 46):
    e.kind(m + 1/3, 7, 'CHR')
    e.kind(m + 5/6, 11, 'CHR')
for m in (130, 131):
    e.kind(m + 9/16, 7, 'CHR')
    e.kind(m + 17/16, 5, 'CHR')

# 16, 29 and 30: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((16.5, 12, 8), (29.5, 8, 8), (30.5, 4, 4)):
    e.line(m, x, m+0.375, y)
# 41-44: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((41.5, 3, 0), (42, 8, 8), (42.5, 11, 8), (43, 8, 12), (43.5, 8, 12), (44, 3, 0),
                (44.5, 3, 0)):
    e.line(m, x, m+0.25, y)
# 51, 54, 65, 110 and 124: sustain the flicks over the long notes on
# the other side. Land on the next hit for that hand.
for m, x, y in ((51, 0, 0), (54, 9, 12), (65, 12, 12), (110, 11, 11), (124, 0, 0)):
    e.line(m, x, m+0.25, y)
# 70: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(70, 12, 70.25, 12)
# 74 and 98: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((74.125, 0, 0), (74.125, 12, 9), (74.625, 0, 0), (74.625, 9, 8), (98.125, 0, 0),
                (98.125, 9, 9)):
    e.line(m, x, m+0.375, y)
# 119: alternate the flicks over the rests, starting on the left.
for m, x, y in ((119, 0, 4), (119.25, 8, 12), (119.5, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 755, 31)
