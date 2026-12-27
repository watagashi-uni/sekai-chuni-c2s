"""ポッピンキャンディ☆フィーバー！ MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

def sweep(m, end, x, w, *, ex=False, air=''):
    a, b = e.t(m), e.t(end)
    pts = [(n.tick/384, *span(n.cell, n.width), n.tick == b)
           for n in source.notes if a < n.tick <= b and n.trace]
    e.slide((m, x, w), *pts, ex=ex, air=air)

# m3-7: follow the narrow traces one lane at a time, including
# both reversals. No up flick on these alternating tap heads.
e.c.lines.clear()
for m, x in ((3.125, 8), (4.125, 5), (5.125, 8), (5.625, 5),
             (6.5, 5), (6.75, 8), (7, 5), (7.25, 8)):
    end = m + (.125 if m < 6 else .25)
    e.cut(m, x)
    for n in source.notes:
        if e.t(m) < n.tick <= e.t(end) and n.trace and (m < 6 or n.tick == e.t(end)):
            e.cut(n.tick/384, span(n.cell, n.width)[0])
    sweep(m, end, x, 3)

# m7.25: the right tap has its own two free keys beside
# the relay as the two arcs pass the middle.
e.add('CHR', 7.25, 9, 2)

# m8: both hands sweep in from the hold tails to one centre trace.
e.note(8 + 49/64, 4).flick = 'R'
e.note(8 + 49/64, 10).flick = 'L'

# m24: the two arcs meet at the edge. Continue the one without a
# release through the gold run, avoiding an extra strike 26 ms later.
# m40 has the same sweep from a free critical trace.
e.drop(24 + 74/96, 4)
# Separate the left release by two ticks so the shared end does
# not give its hand the other arc's continuation on c2s readback.
left = e.long(24.5, 6)
left.points[-1] = (e.t(24.75) - 2, 0, 5, True)
arc_in = e.long(24.5, 10)
arc_in.points.extend((n.tick, *span(n.cell, n.width), n.tick == e.t(24 + 5/6))
                     for n in source.notes if e.t(24.75) < n.tick <= e.t(24 + 5/6))
# 0.75 and 40.75: the two bare trace runs travel left across
# the field. There is no strike or release at either end.
for m in (.75, 40.75): e.swipe(m, 12, 'L')

# m42: keep both halves of the circle. The mirrored half has no
# head of its own in PJSK, so give it a gold start on the same hit.
for l in e.c.longs:
    if l.tick == e.t(42.5) and l.points[1][1] > 5:
        l.ex = True

# m48: lift both hands on the two outside pairs, leaving the
# intervening 0.21 s hits down. m53/61: the centre tails take
# turns from opposite sides. m71/72: lift on the first and last
# of the three widening flicks with the same hand.
e.air(48.5, 12)
for m, sides in ((53, 'LRL'), (61, 'RLR')):
    for i, side in enumerate(sides, 1):
        e.long(m + i/8, 7, end=True).air = 'AU' + side
e.air(71.5, 10, 'AUR')
e.air(72.5, 4, 'AUL')

# m74: left flicks out while the *right* tap starts the guide.
# Carry it along all four traces and lift on the last one.
e.air(74.75, 1, 'AUL')
e.cut(75, 14)
sweep(74.75, 75, 7, 4, air='AIR')

# m82 and 90: the four left traces at m90 move inward in 59 ms.
# The right hand has already reached the centre. Keep it down
# through the trace-headed hold, then swipe both hands out
# onto the two separate gold heads.
e.long(82 + 35/64, 13).ex = True
e.clear(90.25, 90.31)
for n in source.notes:
    if n.trace and e.t(90.25) <= n.tick < e.t(90.3125):
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='R')
middle = e.long(90.3125, 7)
e.long(90, 12).points.append(middle.points[-1])
e.c.longs.remove(middle)
for m, x in ((90.5625, 1), (90.5625, 12)):
    e.long(m, x).ex = True

# m97: the gold tap and eight overlapping traces form a single
# sweep across the other slide. Lift both hands out on the last pair.
e.clear(97.75, 98.01)
sweep(97.75, 98, 11, 5, ex=True, air='AUL')

# 17 and 79: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((17.75, 0, 0), (79.25, 8, 11)):
    e.line(m, x, m+0.25, y)
# 26, 70 and 94: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((26, 12), (70, 0), (94, 11)):
    e.line(m, x, m+0.25, x)
# 47: alternate the slide releases over the rests, starting on the
# right.
for m, x in ((47, 12), (47.5, 0)):
    e.line(m, x, m+0.25, x)
# 75-81: sustain the slide releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((75, 12, 10), (76.5, 11, 8), (77.75, 0, 0), (81, 0, 4)):
    e.line(m, x, m+0.25, y)
# 80: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(80, 0, 80.25, 0)
save(e, 494, 31)
