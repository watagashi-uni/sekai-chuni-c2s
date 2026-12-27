"""サヨナラ天国また来て地獄 MASTER"""
from song import *
from draft import guard
e = start()
e.c.lines.clear()

# 3, 10, 19, 26 and 38: lift from the ends and the accompanying taps
# across the rests, landing on the next real strikes.
for m, k, end, target in ((3 + 67/96, 5, 4, 6), (3 + 67/96, 12, 4, 13),
                         (10.75, 2, 11, 4), (19.625, 3, 20, 3),
                         (19.625, 11, 20, 11), (26.625, 3, 26.875, 1),
                         (38.125, 12, 38.375, 13)):
    if (m, k) in ((3 + 67/96, 12), (19.625, 11), (26.625, 3), (38.125, 12)):
        e.kind(m, k, 'CHR')
    e.line(m, k, end, target)
e.long(20, 2).ex = True
e.long(20.25, 12).ex = True  # 20: right hand hits over the held left half.

# 8 and 16: a single gold attack slides out over the quick traces to
# a contact-only head. Keep the stops and both outward release curves.
for m, x, w, key, ticks in ((8, 8, 5, 12, 8), (8.25, 3, 5, 1, 8),
                            (16, 0, 11, 12, 12), (16.25, 0, 11, 12, 12)):
    a = m + 55/96
    e.cut(a, x)
    l = e.long(a + ticks/384, key)
    l.kind, l.ex = 'SLD', True
    l.points.insert(0, (e.t(a), x, w, True))

# 24 and 36: one hand can stay on the shaking edge for a full second.
# Keep every wiggle but show the pulse rather than 24 overlapping bars.
# The shorter return opposite it has two ground traces before the lift.
for a, x, d, y, z in ((24.5, 4, -1, 11, 9), (36, 5, 1, 0, 3)):
    e.clear(a, a + .51)
    edge = x + 4*d
    e.slide((a, x, 7), *((a + j/48, edge - d*((j+1) % 2), 7, j % 3 == 0)
                          for j in range(3, 25)), air='AIR')
    e.slide((a + 31/96, y, 5), (a + .375, z, 4),
            (a + 43/96, z, 4), (a + .5, y, 5), air='AIR')

# 31.75-32.25: the long curve changes hands on real overlapping taps.
# Leave the strip full size and strike toward the free edge each time.
for m, x in ((31.75, 4), (32, 9), (32.25, 4)): e.place(m, 6, x, 3)

# 43 and 43.5: a fresh attack on the new part of the widening strip
# starts the right sweep. Leave the left hand down on the same ribbon.
for m, x in ((43, 4), (43.5, 8)):
    e.add('CHR', m, x, 4)
# 43.25: take the skipped end trace in the same swipe as its gold key.
e.add('FLK', 43.25 + 1/48, 11, 5, flick='R')
e.kind(46 + 1/6, 6, 'CHR')  # 46: protect the repeat just after the centre tip.

# 48.75: six short, separately attacked strokes alternate hands. The
# gaps between strokes on each side contain the other hand's attack.
strokes = [l for l in e.c.longs if e.t(48.75) <= l.tick < e.t(49)]
for l in strokes: e.c.longs.remove(l)
finish(e.source, e.c)
# From the third stroke the preceding finger can brush the next head.
for l in strokes[2:]: l.ex = True
e.c.longs.extend(strokes)

# 8: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(8+55/96, 0, 8.75, 0)
# 17: keep the right hand up from the slide release to the next tap
# while the left takes the two taps.
e.line(17, 11, 17.375, 9)
# 23 and 35: open out from the paired lifts to the next chord.
for m in (23+67/96, 35+19/96):
    e.line(m, 3, m+17/96, 0)
    e.line(m, 8, m+17/96, 11)
# 24 and 36: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((24.5, 11), (36, 0)):
    e.line(m, x, m+31/96, x)
# 28: hold both flicks up to the next chord.
e.line(28, 0, 28.25, 0)
e.line(28, 8, 28.25, 8)
# 31: alternate the slide releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((31.125, 12, 9), (31.5, 0, 0)):
    e.line(m, x, m+0.125, y)
# 47: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(47.875, 12, 48, 8)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 649, level=30)
