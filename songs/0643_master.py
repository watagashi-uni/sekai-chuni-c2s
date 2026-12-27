"""About me MASTER"""
from song import *
from draft import path
e = start()
# 69.6875: the guide starts on a trace, not on an up. No line.
e.c.lines.clear()

# 23 and 39: the wide gold tap on the centre step is the new hand
# joining in as the strip opens into two arms. Let it be the head
# of the left arm. The hand already on the strip turns back right.
for m, start in ((23.375, 22.875), (39.375, 39.125)):
    old, arm = [l for l in e.c.longs if l.tick == e.t(start) and l.last == e.t(m+.25)
                and l.kind == 'SLD'][0], e.long(m, 5)
    if arm.points[-1][1] > 7:
        i = [p[0] for p in old.points].index(arm.tick)
        old.points[i+1:], arm.points[1:] = arm.points[1:], old.points[i+1:]
    arm.points[:1] = [(arm.tick, 4, 8, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True
    e.cut(m, 4)

# 64.75 and 65.25: one hand brings its strip to the middle, the other
# strikes the wide tap there and starts the next strip off its own half.
# That half is the head of the strip, the first strip's tip has the rest.
for m, x in ((64.75, 8), (65.25, 4)):
    arm = e.long(m, x)
    e.cut(m, 6)
    arm.ex = True

# 28-33: between the long curves the free hand has a rest after
# each up. It comes down on the side it was flicked to: the next
# beat, or the head of the next curve.
for m, x, y, end in ((28, 7, 12, 28.375), (28.75, 8, 12, 29), (29.75, 5, 5, 30),
                     (30.75, 8, 8, 31), (32, 12, 12, 32.375), (32.75, 7, 12, 33)):
    e.kind(m, x, 'CHR')
    if end in (29, 30, 31, 33):
        e.long(end, y).ex = True
    e.line(m, x, end, y)
# 56-57: the same over the two single ups of the quiet break.
for m, x, y, end in ((56.5, 11, 8, 56.875), (57.5, 3, 5, 57.75)):
    e.kind(m, x, 'CHR')
    e.line(m, x, end, y)

# 36-42 and 60-66: one tap of each pair is dragged over a trace
# straight into a trace-headed hold 37 ms later. The finger never
# leaves the floor: tap, slide across and stay, no second press.
for m in range(36, 67, 2):
    if 43 < m < 60:
        continue
    for t in (m, m+.25):
        via, = [n for n in e.source.notes if n.trace and n.tick == e.t(t+1/96)]
        hold, = [l for l in e.source.longs if l.kind == 'HLD' and l.tick == e.t(t+1/48)]
        x = 2*via.cell - hold.points[0][1]
        tap = e.note(t, round(x)+1)
        arm = e.long(t+1/48, round(hold.points[0][1])+1)
        arm.kind = 'SLD'
        arm.ex = tap.kind == 'CHR'
        arm.points.insert(0, (tap.tick, tap.cell, tap.width, True))
        e.c.notes.remove(tap)

# 46 and 50: each tap drifts right along its guide in steps of a
# little over a key, 56-75 ms apart. Slide with it. Swiping that
# short a way would only be scrubbing.
e.clear(46.25+1/96, 46.501, ('FLK',))
for m, x in ((46.25, 0), (46.375, 8)):
    e.cut(m, x)
    e.slide((m, x, 4), (m+1/16, x+2, 4), (m+1/8, x+4, 4))
e.drop(50.5, 7)
e.slide((50.5, 7, 4), (50.55, 9, 4), (50.625, 12, 4))

# 52-55: six shapes narrowing to an edge hang alone in the break.
# Nothing on them is judged, draw their outlines.
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(52) <= g.tick < e.t(56):
        for side in (0, 1):
            e.draw(*((t/384, x+.5+side*(w-1)) for t, x, w, _ in path(g)))

# 68-70: soft traces only. The three guides carry the right hand
# outwards, the rest are single brushes towards the next one.
e.clear(68, 68.126, ('FLK',))
e.clear(70, 70.126, ('FLK',))
for m in (68, 70):
    e.glide(3, (m, 8), (m+1/16, 11), (m+1/8, 13), ex=True)
e.cut(69.6875, 11)
e.cut(69.875, 13)
e.slide((69.6875, 11, 2), (69.75, 12, 2), (69.875, 13, 3), ex=True)
for m in (68, 70):
    for d, x, way in ((.6875, 3, 'R'), (.8125, 8, 'L'), (.875, 5, 'R')):
        e.note(m+d, x).flick = way
for m, x, way in ((69.25, 8, 'L'), (69.625, 3, 'R'), (69.875, 5, 'R')):
    e.note(m, x).flick = way

# 10: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(10.375, 8, 10.5625, 11)
# 14 and 18: carry the centre flicks across the gaps to the next taps.
for m in (14.875, 18.875):
    e.line(m, 4, m+0.25, 5)
# 59: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(59.375, 9, 59.5625, 12)
save(e, 643, 29)
