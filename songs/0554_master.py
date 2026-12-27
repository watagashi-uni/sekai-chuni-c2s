"""snooze MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# 59.5 and 59.75: the two shaking strips have separate gold
# attacks. The second tap is right where the first shake ends.
# Protect it while leaving the short gap between the two strips.
for m, key in ((59.5, 4), (59.75, 0)):
    e.long(m, key).ex = True
e.kind(59.75, 12, 'CHR')

def sweep(m, last, x, *, ex=True, air=''):
    a = e.t(m)
    n = e.note(m, x)
    e.cut(m, x)
    e.clear(m+1/384, (a+last+1)/384, ('FLK',))
    pts = [(q.tick/384, *span(q.cell, q.width), q.tick == a+last)
           for q in source.notes if a < q.tick <= a+last and q.trace]
    e.slide((m, n.cell, n.width), *pts, ex=ex, air=air)

# 14: each gold tap narrows into three traces on the outside.
# Keep the narrow first step on the same strip. The other hand
# keeps striking the centre even on the exact beat of each tip.
for m, key in ((14, 11), (14.1875, 3), (14.5, 11)):
    e.cut(m + 1/48, key)
    sweep(m, 24, 7)
# 15: each answer leads inwards.
for m in (15, 15.25, 15.625):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m)+24 and n.kind == 'FLK':
            n.flick = 'R' if m == 15.25 else 'L'

# m21: one gold hit starts the swelling slide, with the short
# unjudged branch drawn beside it. m23: one full tap starts
# both halves of the opening and both lift together.
e.cut(21, 5)
e.c.longs = [l for l in e.c.longs if not (l.tick == e.t(21) and l.last == e.t(21.0625))]
e.long(21, 5).ex = True
e.c.crushes.extend(trail(next(l for l in source.longs if l.tick == e.t(21) and not l.end)))
e.cut(23, 8)
for l in e.c.longs:
    if l.tick == e.t(23) and l.points[-1][1] == 0:
        l.ex = True

# 30.75: strike the two real keys and rub inward twice before the
# double pickup at 31. Count each shared centre trace once, giving
# one hand the extra key so mirrored movements do not cancel.
e.c.lines.clear()
e.clear(30.75, 31)
e.add('CHR', 30.75, 0, 5)
e.add('TAP', 30.75, 11, 5)
for i in range(1, 8):
    m = 30.75 + i/32
    if i in (2, 6):
        e.add('FLK', m, 5, 5, flick='R')
    else:
        x = 0 if i == 4 else 3
        e.add('FLK', m, x, 5, flick='L' if i in (3, 4, 7) else 'R')
        e.add('FLK', m, 11 - x, 5, flick='R' if i in (3, 4, 7) else 'L')
for x in (0, 11): e.long(31, x).ex = True

# 35: four traces leave the centre in 67 ms. The other hand lifts.
for m, way in ((35, 'L'), (35.5, 'R'), (35.6875, 'L'), (35.875, 'R')):
    e.clear(m + 1/384, m + 17/384, ('FLK',))
    for n in source.notes:
        if n.trace and e.t(m) < n.tick <= e.t(m) + 16:
            e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way)
# m36.6875 is a real tap on the moving strip. m37: stay down
# on the inward guide to the central hold. The other hand takes
# the zigzag of gold traces over it, then lifts on the right
# together with the hold release. Both final guides coincide.
# The hold itself starts on a trace. Keep its head and
# the preceding trace at 37.1875 on the same inward stroke.
e.cut(37, 12)
e.drop(37.25, 7)
e.slide((37, 11, 5), (37.1875, 7, 5), (37.25, 5, 6), (37.5, 5, 6), air='AIR')
e.clear(37.25, 37.51)
pts = [(n.tick/384, *span(n.cell, n.width), n.tick in (e.t(37.25), e.t(37.5)))
       for n in source.notes if e.t(37.25) <= n.tick <= e.t(37.5)]
pts.insert(-1, (37 + 27/64, 11, 5, False))
e.slide(*pts, ex=True, air='AIR')

# m37.875 and 41.5: the slide or hold is reached straight from
# a fast sweep. Include the traces before its original head.
for m, d, key in ((37.875, 16, 2), (41.5, 18, 11)):
    a = e.t(m)
    l = e.long((a+d)/384, key)
    points = [(n.tick, *span(n.cell, n.width), n.tick == a)
              for n in source.notes if a <= n.tick < a+d and not n.flick]
    e.clear(m, (a+d)/384, ('FLK',))
    if m == 37.875:
        e.cut(m, 6)
    l.points[:0] = points
    l.kind, l.ex = 'SLD', True

# m41: both short strokes run towards the centre. m45: follow
# the overlapping traces outwards under the separate up.
e.note(41 + 1/64, 9).flick = 'L'
e.note(41 + 13/64, 4).flick = 'R'
sweep(45.625, 48, 9, ex=False)

# m50: both leftward sweeps have critical starts.
e.long(50.5, 6).ex = True
e.long(50.75, 12).ex = True

# 1: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(1.25, 0, 1.625)
e.line(1.25, 12, 1.625, 8)
# 4: carry the right slide release straight up to the next tap.
e.line(4, 12, 4.25, 12)
# 4 and 9-11: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((4.875, 12, 12), (9.5, 1, 3), (10.5, 11, 9), (11.5, 1, 3)):
    e.line(m, x, m+0.25, y)
# 18: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(18.25, 11, 18.4375, 12)
# 18: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(18.75, 0, 19.125, 0)
# 23: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(23.5, 0, 13, 23.75, 4)
# 30: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(30.25, 0, 30.5, 0)
# 48: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(48.8125, 11, 49, 11)

# 42: each gold attack jumps straight to one side. Show
# the right first, then start the left beside the right tip.
e.long(42, 8).ex = True
e.handoff(42.125, 0, 8)
save(e, 554, 31)
