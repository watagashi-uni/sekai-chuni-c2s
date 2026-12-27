"""Call!! MASTER"""
from song import *
e = start()
from draft import over, span

e.ground()
e.flow()

# 6, 16 and 17: a strip ends where the other hand strikes the
# next one. The tail stops a cell short of that head, or the
# two run into one.
for m, x, y, w in ((6.25, 2, 5, 2), (14.5, 8, 9, 4), (16, 5, 3, 4)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last, y, w, True)

# 7-8: the last of the traces is a flick up over the whole field.
e.long(7.75+8/384, 8).air = 'AIR'

# 15: gold traces over the strip, a tenth of a second and less
# apart, right across and back in: the hand sweeps, it cannot
# strike them one by one. FLKs the way it goes.
for n in e.c.notes:
    if e.t(15.1) <= n.tick <= e.t(15.9):
        n.kind = 'FLK'
        n.flick = 'R' if n.tick < e.t(15.3) or n.tick >= e.t(15.7) else 'L'

# 19-20: two strips close in on the middle over eleven traces
# and open again, 40 ms a step, and go on from there. The draft
# makes one strip of the traces. A half each, the left one is
# still the same hand in the strip of 20-22.
e.drop(19.75+8/384, 8)
left, right, after = e.long(19.25, 5), e.long(19, 6), e.long(20, 3)
right.points = [p for p in right.points if p[0] <= e.t(19.75)]
for i, w in ((8, 7), (16, 5), (24, 4), (32, 3), (64, 3), (72, 4), (80, 5), (88, 7), (96, 8)):
    seen = i in (32, 64, 96)
    right.points.append((e.t(19.75)+i, 8, w, seen))
    if i < 96: left.points.append((e.t(19.75)+i, 8-w, w, seen))
right.air = 'AUR'
left.points += after.points
left.air = after.air
e.c.longs.remove(after)

# 20-27: two traces 23 ms apart are one swipe. Both halves go
# the way from the first to the second.
for m, way in ((20.75, 'L'), (22.75, 'R'), (24.75, 'L'), (25.75, 'R'), (27.25, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and 0 <= n.tick-e.t(m) <= 4: n.flick = way

# 21: a gold trace 23 ms after the tail of a strip, half a hand
# further back: the strip ends there.
for m, x in ((21.25, 3), (21.75, 8)):
    e.cut(m+4/384, x+2)
    arm = next(l for l in e.c.longs if l.last == e.t(m) and l.tick == e.t(m-.25))
    arm.points.append((arm.last+4, x, 5, True))

# 28-34 and 42: a wide gold key and, 12-46 ms after it, a trace
# over the same keys that is flicked to the side: the flick of
# that key. The hands take turns.
for m in (28, 30, 32, 34, 42):
    for i in (1, 2, 3, 4):
        t = e.t(m+i/8)
        big = max((n for n in e.c.notes if n.tick == t and n.kind == 'CHR'), key=lambda n: n.width)
        flick = next(n for n in e.source.notes if n.trace and n.flick and 0 < n.tick-t <= 8)
        big.air = 'AUL' if flick.flick == 'L' else 'AUR'
        e.c.notes = [n for n in e.c.notes if not (n.kind == 'FLK' and 0 < n.tick-t <= 8)]

# 28-34 and 42-43: a key, a trace and a hold on a trace head
# within 46 ms, each further out. One press that slides out and
# stays: one SLIDE.
for g in [l for l in e.source.longs if l.kind == 'HLD' and l.trace_head]:
    step = next(n for n in e.source.notes if n.trace and n.tick == g.tick-4)
    key = max((n for n in e.source.notes if not n.trace and n.tick == g.tick-8 and not n.flick and over(n.cell, n.width, step.cell, step.width)), key=lambda n: n.width)
    x, w = span(key.cell, key.width)
    e.c.notes.remove(next(n for n in e.c.notes if n.tick == key.tick and n.cell == x and n.width == w))
    y, v = span(*g.points[0][1:3])
    old = next(l for l in e.c.longs if l.tick == g.tick and l.points[0][1] == y)
    e.c.longs.remove(old)
    e.slide((key.tick/384, x, w), (g.tick/384, y, v), (old.last/384, y, v), air=old.air)

# 16 and 17, 36-39: one hand on a strip, the other one lifts and
# comes down on its next key a quarter later (37: three eighths).
for m, x, m2, y in ((16.25, 8, 16.5, 13), (17.25, 8, 17.5, 2), (36, 2, 36.25, 2), (37.375, 8, 37.75, 13),
                    (38, 13, 38.25, 14), (39.375, 8, 39.625, 2)):
    if m < 18: e.kind(m, x, 'CHR')
    e.line(m, x, m2, y)

# 29 and 33: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((29, 11, 8), (33, 0, 3)):
    e.line(m, x, m+0.125, y)
# 29-35: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((29.25, 0, 3), (30.75, 0, 0), (31+19/96, 11, 11), (33.25, 12, 7), (34.75, 11, 8),
                (35+19/96, 0, 0)):
    e.line(m, x, m+0.125, y)
# 29 and 33: the paired flicks lead to a single wide hit. Keep both
# hands up to that beat.
for m in (29.75, 33.75):
    e.line(m, 0, m+0.125)
    e.line(m, 8, m+0.125, 8)
save(e, 594, 28)
