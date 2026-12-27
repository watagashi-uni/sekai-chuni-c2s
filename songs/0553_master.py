"""パリィ MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m3 and 23: the narrow traces walk right and left respectively.
# Start on the gold hit or trace, keeping the independent chord.
for m, end, x, w in ((3.6875, 3.75, 3, 2), (23.625, 23.75, 13, 3)):
    e.cut(m, x)
    pts = [(m, x, w)]
    for n in source.notes:
        if e.t(m) < n.tick <= e.t(end) and n.trace:
            a, b = span(n.cell, n.width)
            e.cut(n.tick/384, a)
            pts.append((n.tick/384, a, b, n.tick == e.t(end)))
    e.slide(*pts, ex=True)

# m4-6: the plain traces widen the unjudged releases only on
# the side the hand came from. The finger holding the slide
# already covers them. Preserve the widening on the last step.
for n in source.notes:
    if n.trace and e.t(4) < n.tick < e.t(7):
        x, w = span(n.cell, n.width)
        l = e.long(n.tick/384, x+4, end=True)
        e.cut(n.tick/384, x)
        l.points[-1:] = [(n.tick-2, *l.points[-1][1:3], False), (n.tick, x, w, True)]

# m7: lift on both ends of the split and on the last double
# flick. At m9 the first right up also has time before the pair.
# m40: protect the headless half of the second split.
for l in e.c.longs:
    if l.tick == e.t(7 + 11/24):
        l.ex, l.air = True, 'AIR'
    if l.tick == e.t(40.875) and l.air and l.points[-1][1] == 0:
        l.ex = True
e.air(9.5, 13)
# 11.625: take the four narrow traces in one left swipe.
e.swipe(11.625, 7, 'L')

# m15: the two gold curves after the wide tap have no judged
# ends. Draw both so the three real left flicks remain free.
e.c.longs = [l for l in e.c.longs if l.tick != e.t(15)]
for l in source.longs:
    if l.tick == e.t(15):
        e.c.crushes.extend(trail(l))

# m17: both gold taps sweep right through traces 18 ms apart.
# The first leads onto the hold, the second crosses underneath
# it. Keep the second sweep as its own gold attack.
e.cut(17.5, 5)
l = e.long(17 + 17/32, 12)
l.ex = True
l.points[:0] = [(e.t(17.5), 4, 5, True), (e.t(17.5)+4, 7, 5, False),
                (e.t(17.5)+8, 9, 6, False)]

e.clear(17.625, 17.66)
e.add('CHR', 17.625, 0, 5)
for i, (x, w) in enumerate(((3, 5), (5, 6), (8, 4)), 1):
    e.add('FLK', 17.625 + i/96, x, w, flick='R')
# m35: the first gold strike starts the linked curves, with
# the other three accents played on top of the moving strip.
e.cut(35, 6)
l = e.long(35, 6)
l.points[0] = (e.t(35), 4, 8, True)
l.ex = True

# m44-45: the four critical traces are exactly the short hold
# ends. Preserve each gold start, without a tap on release.
for end in (44 + 23/24, 45.125):
    for x in (3, 9):
        e.cut(end, x)
        e.long(end, x, end=True).ex = True

# m66-68: unlike the opening these really are side flicks.
# Lift from the first three ends on each side. At the changes
# of hand the next up on those keys is only 214 ms away.
# Keep the wider outward FLKs there and through the alternation.
for m, way in ((66, 'L'), (67, 'R')):
    for i in range(3):
        end = m + .125 + i/4
        l = e.long(end, 9 if m == 66 else 5, end=True)
        e.cut(end, 7)
        l.air = 'AU' + way

# 9: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(9, 12, 9.25, 11)
# 17: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(17.75, 8, 18, 8)
# 31: the paired flicks lead to a single wide hit. Keep both hands up
# to that beat.
e.line(31+11/24, 3, 31.625)
e.line(31+11/24, 9, 31.625)
# 36: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(36.25, 0, 36.5, 0)
# 47: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(47.875, 9, 48+1/12, 8)
save(e, 553, 31)
