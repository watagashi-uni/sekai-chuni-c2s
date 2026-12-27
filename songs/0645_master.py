"""深海シティアンダーグラウンド MASTER"""
from song import *
e = start()
# All over the song a tap, or the tip of a long note, throws the
# hand aside along a guide 20-40 ms long. Flick the way the
# guide goes, not to the side of the field it is on. Out of a
# tip only the keys beside it are swept; the tip holds the rest.
for g in e.source.longs:
    if g.kind != 'GUIDE' or g.last-g.tick > 12: continue
    (t, x, *_), (u, y, *_) = g.points[0], g.points[-1]
    if abs(y-x) < 1: continue
    tail = next((l.points[-1][1:3] for l in e.c.longs
                 if l.last == t and abs(l.points[-1][1]-x) <= 1), None)
    for n in e.c.notes:
        a, w = g.at(min(n.tick, u))
        if not t < n.tick <= u or min(n.cell+n.width, a+w)-max(n.cell, a) < 1: continue
        n.kind, n.flick = 'FLK', 'R' if y > x else 'L'
        if tail:
            left, right = n.cell, n.cell+n.width
            if y > x: left = max(left, sum(tail))
            else: right = min(right, tail[0])
            n.cell, n.width = left, right-left

# 17: both outside taps sweep into the short hold. Show the
# sweep on the free keys, and let the hands slide onto its head.
e.add('FLK', 17+1/96, 3, 2, flick='R')
e.add('FLK', 17+1/96, 11, 2, flick='L')
e.long(17+1/48, 5).ex = True

# 16-17: the right hand lifts from its shaking slide while the
# left stays on the centre, then both rise and fall on the edges.
e.kind(16.75, 9, 'CHR')
e.line(16.375, 12, 16.75, 9)
e.line(16.75, 3, 17, 0)
e.line(16.75, 9, 17, 12)

# 19: two arms open from one four-key head, one half each.
for m in (19.125, 19.625):
    for arm in [l for l in e.c.longs if l.tick == e.t(m)]:
        x = arm.points[0][1] + (2 if arm.points[-1][1] > 8 else 0)
        arm.points[:1] = [(arm.tick, x, 2, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 25-26: the figure on the broad hold is a pair of beamed
# notes. Draw it whole, with closed heads that meet the stems.
e.c.crushes = [z for z in e.c.crushes if not e.t(25) < z.tick < e.t(27)]
for m, x in ((25.2031, 0), (26.2031, -4)):
    for stem in (8.5, 14):
        e.draw(*((m+y, x+u) for u, y in arc(stem-1.7, 0, 1.7, 1/64, 0, 2, 12)), color='BLK')
        e.draw((m, x+stem), (m+.1, x+stem), color='BLK')
    e.draw((m+.1, x+8.5), (m+.1, x+14), color='BLK')

# 32: both hands are up before the next pair at the edges.
e.kind(32.375, 12, 'CHR')
e.line(32.375, 0, 32.625, 0)
e.line(32.375, 12, 32.625, 12)

# 42: the three flashes above the narrow tip are on a guide
# that stands still. The left hand stays down through them and
# lifts with the last, onto the first of the two swings.
e.clear(42.65, 42.76)
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(42.625)]
arm = e.long(42.5, 0)
arm.points.extend((e.t(m), 7, 2, True) for m in (42+2/3, 42+17/24, 42.75))
e.line(42.75, 7, 43, 5)

# 43 and 47: one hand swings, the other goes up on every beat.
for m, x in ((43, 9), (47, 0)):
    e.line(m, x, m+.25, x)
    e.line(m+.25, x, m+.5, x)

# 48 and 60: the centre tap goes up to the left like its mirror
# at 44 and 64. The left hand is back for the next arm.
for m in (48.375, 60.375): e.air(m, 5, 'AUL')

# 71-72: every wide strip is a new strike by the hand that will
# hold it, while the other goes to the offbeat taps. Strike on
# the keys the strip before has left, then open to full width.
for m, x, w in ((71.5, 5, 10), (72, 3, 8), (72.5, 7, 5)):
    arm = e.long(m, x)
    arm.points[:1] = [(arm.tick, x, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 77-85: the full-width head opens into two strips. The left one
# is a guide with a trace on each note of the melody: the hand
# rests there to the end, with a step for every trace.
right = e.long(77.875, 0)
right.points[:1] = [(right.tick, 8, 8, True), (right.tick+2, *right.at(right.tick+2), False)]
right.ex = True
at = sorted(n.tick for n in e.source.notes if n.trace and n.tick > e.t(78) and n.cell < 8)
e.clear(78, 86, ('FLK',))
steps = []
for t in at:
    if t < e.t(79.125): x, y = 0, 10
    else:
        x = 3 if t == at[-1] else min(2, round(8/3*(t-e.t(79.125))/(at[-1]-e.t(79.125))))
        y = 8-x
    steps.append((t, x, y-x, True))
e.c.longs.append(Long('SLD', [(right.tick, 0, 8, True), (right.tick+2, 0, 15.9, False)]+steps, ex=True))

# 45 and 73: carry the right-hand slide releases to the next taps while
# the left hand takes the long notes.
for m, x, y in ((45.875, 11, 11), (73, 8, 11)):
    e.line(m, x, m+0.25, y)
# 68: carry the left slide release inwards to the next tap.
e.line(68.75, 0, 69, 4)
save(e, 645, 29)
