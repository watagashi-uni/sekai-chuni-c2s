"""アディショナルメモリー MASTER"""
from song import *
from draft import path

e = start()

# m1-3: after the full-width UP, all the critical traces can be
# held in the middle. Show every beat on the same pulsing strip.
# Each guide narrows towards the next beat; open back out there.
e.clear(1.25, 3.75)
for m in (1.4375, 2.4375, 3.4375):
    e.drop(m, 5)
e.c.crushes = [z for z in e.c.crushes if z.tick >= e.t(3.75)]
pulses = []
for g in e.source.longs:
    if g.kind != 'GUIDE' or not e.t(1.25) <= g.tick <= e.t(3.625):
        continue
    points = path(g)
    pulses.append(points[0])
    if g.tick < e.t(3.625):
        pulses.extend((t, x, w, False) for t, x, w, _ in points[1:-1] if t < g.last - 3)
        pulses.append((g.last - 3, 7, 2, False))
e.c.longs.append(Long('SLD', pulses, ex=True))

# m6.875: the first strip continues round the left half of the
# ring while the other hand joins. Separate the new right head
# from the relay just on that beat, then resume both full paths.
stem = e.long(4.875, 3)
left, right = sorted((l for l in e.c.longs if l.tick == e.t(6.875)),
                     key=lambda l: l.points[1][1])
t = left.tick
for l, x in ((left, 3), (right, 8)):
    l.points[:1] = [(t, x, 5, True), (t+2, *l.at(t+2), False)]
stem.points[-1:] = left.points
e.c.longs.remove(left)
right.ex = True

# m25/28: the fast right exit at 25.75 is a flick pair. The
# slower return at 28.375 follows the two guides in one motion.
# Keep its corner and the intervening beat on a three-key strip.
e.cut(28.5, 11)
e.cut(28.625, 13)
e.glide(3, (28.375, 8), (28.5, 11), (28.625, 13))

# m40/56: the double flicks fan out into the rests. At 56.5
# the UP traces sit on zero-length holds, one lift on each side.
e.clear(56.5, 56.625)
for x in (0, 8):
    e.add('CHR', 56.5, x, 8)
    for m, end in ((40.875, 41.25), (56.5, 56.8125)):
        e.line(m, x, end)
        e.c.lines[-1].points[-1] = (e.t(end), 0 if x == 0 else 14, 2, 5, True)

# m46/67: the critical taps start the headless curves. A single
# gold head for each, including both hands at 67.875.
for m, x in [(46.5, 13), (46.75, 5), (67.875, 0), (67.875, 9)]:
    e.cut(m, x)
    e.long(m, x).ex = True

# m46.75: keep the incoming left tap alongside the new step
# where the rightward section returns across the middle.
e.add('CHR', 46.75, 5, 2)

# m57/65: the tap flicks lead directly into a fast outward
# swipe. Lift at the outer edge, after the two floor flicks.
for m, x in [(57, 0), (57.875, 15), (65, 15), (65.875, 0)]:
    hit = e.note(m, 7)
    e.note(m + 8/384, x).air, hit.air = hit.air, ''

# m63: the first trace at each turn is already inside the held
# strip. The other hand flicks out from there. Give the next slide
# a gold head to catch the end of the returning swipe.
e.long(63.875, 11).ex = True

# m71: both hands sweep right. m72: follow the curved guide from
# the left tap, then flick outwards off its tip before the trill.
e.note(71.4375, 3).flick = 'R'
g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(72))
e.cut(72, 0)
e.cut(72.375, 5)
pts = [p for p in path(g) if p[0] < e.t(72.375)]
e.c.longs.append(Long('SLD', pts + [(e.t(72.375), 5, 4, True)]))

# 21 and 82-86: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((21.25, 0, 1), (21.5, 9, 9), (21.75, 0, 1), (82.75, 12, 9), (85.75, 0, 0),
                (86.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 32: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(32.375, 0, 32.625, 4)
# 47, 59 and 67: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x, y in ((47, 0, 4), (59.25, 8, 11), (67.25, 4, 0)):
    e.line(m, x, m+0.25, y)
# 47 and 59: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((47.375, 12, 9), (59, 0, 4)):
    e.line(m, x, m+0.25, y)
# 49 and 50: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((49.5, 1, 4), (50.5, 9, 8)):
    e.line(m, x, m+0.25, y)
# 60 and 68: bring both hands in from the outer slide releases to the
# narrower chord.
for m in (60.25, 68.25):
    e.line(m, 0, m+0.25, 3)
    e.line(m, 13, m+0.25, 9)
save(e, 751, 31)
