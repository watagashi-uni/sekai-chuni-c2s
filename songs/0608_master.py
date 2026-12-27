"""星宙メランコリア MASTER"""
from song import *
from draft import approach
e = start()

# 1, 3 and 10.75: real taps feed the little ground zigzags. Stay down
# through all nine intermediate traces and keep the turns on the grid.
e.c.lines.clear()
for m, d in ((1, -1), (3, 1)):
    e.cut(m, 7)
    e.cut(m + .25, 7)
    e.glide(2, *((m + j/16, 7 + d*(j % 2)) for j in range(5)))
e.cut(10.75, 13)
e.cut(11, 13)
e.glide(4, (10.75, 12), (10.875, 7), (11, 12))

# 2, 24, 79-80: use the rests after the up flicks, landing each hand
# on its own next attack. The right hand is still on the curve at 80.
e.kind(2.125, 2, 'CHR')
e.long(2.75, 2).ex = True
e.line(2.125, 2, 2.75, 2)
e.kind(24, 5, 'CHR')
e.line(24, 5, 25, 2)
# 25: the three gold lifts are 230 ms apart and alternate hands.
e.air(25.5, 12)
e.kind(79.375, 12, 'CHR')
e.line(79.375, 12, 79.75, 6)
e.line(80.375, 1, 80.75, 1)

# 7: the guide turns back only three keys from the hold. Follow the
# turn on the same contact instead of scrubbing four nearby flicks.
e.clear(7.5, 7.875, ('FLK',))
e.drop(7.375, 9)
e.glide(3, (7.375, 8), (7.5, 8), (7.625, 11), (7.75, 8))

# 13, 30 and 92: a guide leads straight to a contact-only head. Link
# it to the old tip or actual tap, leaving the original pauses in place.
for a, x, b, y in ((13.375, 5, 13.5, 1), (30.25, 11, 30.375, 6),
                   (92.25, 0, 92.375, 6)):
    tail = e.long(b, y)
    if a == 13.375:
        first = e.long(a, x, end=True)
        e.c.longs.remove(first)
        pts = first.points
    else:
        n = e.note(a, x)
        pts = [(n.tick, n.cell, n.width, True)]
        tail.ex = n.kind == 'CHR'
        e.cut(a, x)
    e.cut((a + b)/2, (x+y)//2 + 1)
    tail.kind = 'SLD'
    tail.points = pts + tail.points
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(13.375)]
e.kind(31.3125, 1, 'CHR')  # 31: protect the real repeat after the left curve.

# 35-38: each pair sweeps away from the gold attack in 38 ms. Keep the
# taps beside them, pointing both flicks along the actual movement.
for a, ways in ((35.75, 'RRR'), (37, 'LLL'), (37.75, 'RLR')):
    for j, d in enumerate(ways):
        t = e.t(a + j * .1875)
        for n in e.c.notes:
            if n.kind == 'FLK' and t < n.tick <= t + 12: n.flick = d

# 39: the left tap and right hold close onto a single trace hold, then
# open out again. Share the stop between the hands instead of asking for
# another strike in the middle or a new head on the way out.
e.clear(39.1875, 39.5)
for m, key in ((39, 12), (39.21875, 7), (39.40625, 1)): e.drop(m, key)
e.slide((39.1875, 0, 5), (39.21875, 5, 3), (39.375, 5, 3),
        (39.40625, 0, 5), (39.625, 0, 5))
e.slide((39, 11, 5), (39.1875, 11, 5), (39.21875, 8, 3),
        (39.375, 8, 3), (39.40625, 11, 5), ex=True)

# 57-60: the edge taps are the real starts of the arcs. In 38 ms the
# traces already reach their moving heads. Keep the last left hand down
# on its way into the crossing, with only the right hand starting anew.
for m, x, k in ((57, 0, 4), (58, 11, 9), (59, 0, 4), (60, 11, 9)):
    e.clear(m, m + 1/32)
    l = e.long(m + 1/32, k)
    l.points.insert(0, (e.t(m), x, 5, True))
    l.ex = m == 57
left = e.long(59, 1)
branch = e.long(60 + 1/32, 4)
left.points.extend(branch.points)
e.c.longs.remove(branch)

# 66.75: the unjudged right fork is one tick late. Start together on
# opposite halves of the original cap, easing back into both curves.
for l in e.c.longs:
    if e.t(66.75) <= l.tick <= e.t(66.75) + 1:
        x = 5 if l.points[-1][1] == 0 else 8
        l.points[0] = (e.t(66.75), 5, 6, True)
        i = next(i for i, p in enumerate(l.points) if p[0] == e.t(67))
        l.points[:i+1] = approach(l.points[:i+1], x, 3, e.c.notes)

# 11: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(11.875, 11, 12.25, 11)
# 17, 52 and 93: sustain the releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((17, 0, 0), (52.25, 0, 4), (52.5, 8, 12), (93.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 20 and 78: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((20.375, 0), (78.25, 11)):
    e.line(m, x, m+0.25, x)
# 36: carry the right flick straight up to the next tap.
e.line(36.25, 8, 36.5, 11)
# 41 and 68: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((41, 0), (68, 11)):
    e.line(m, x, m+0.25, x)
# 69: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(69.875, 0, 70.125, 0)
# 89: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(89, 11, 89.25, 11)
save(e, 608, 30)
