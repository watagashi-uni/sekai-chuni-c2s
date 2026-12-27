"""CHAOS MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])


def sweep(notes, ex=False, air=''):
    pts = [(n.tick / 384, *span(n.cell, n.width), n in (notes[0], notes[-1])) for n in notes]
    e.slide(*pts, ex=ex or notes[0].crit or notes[0].trace, air=air)


def between(a, b):
    return [n for n in source.notes if e.t(a) <= n.tick <= e.t(b)]


# 17 and 21: play the fast alternating sweeps in the free hand,
# preserving the gold hits, all four traces and the widening strips.
for m, key in ((17.5, 2), (19.25, 13), (21.5, 13), (23.25, 2)):
    e.cut(m, key)
for m, way in ((17.625, 'R'), (17.75, 'L'), (21.625, 'L'), (21.75, 'R')):
    e.clear(m, m + .03)
    for n in between(m, m + 8/384):
        e.add('FLK' if n.trace else 'CHR', n.tick/384, *span(n.cell, n.width),
              flick=way if n.trace else '')
for m in (17.875, 21.875):
    e.cut(m, 7)  # The wide trace is already held, opposite the new head.

# 20: the left and right turns each follow a real tap. Restore the
# flicks in both directions, keeping every narrow step of the turns.
e.long(20.125, 8).air = 'AIR'
e.drop(20.5625, 11)
e.drop(20.6875, 1)
e.clear(20.5, 20.8125)
for m, ways in ((20.5, 'RRRRL'), (20.625, 'LLLLRRRR')):
    head, *steps = between(m, m + len(ways)/48)
    e.add('CHR' if head.crit else 'TAP', m, *span(head.cell, head.width))
    for n, way in zip(steps, ways, strict=True):
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way)
e.swipe(20.8125, 8, 'RRRLLLLL', head='CHR')

# 24.75: two right swipes, each with a new attack. The last
# narrow trace also belongs to the sweep before the full lift.
e.swipe(24.75, 0, 'R', head='TAP')
e.swipe(24.875, 2, 'R', head='CHR')
n = e.note(24 + 47/48, 14)
n.kind, n.flick = 'FLK', 'R'
# m23.75. Left lifts in the middle while right taps, then they swap.
# m25.81. The right tap swipes inwards as in the mirrored bar 27.
e.air(23.75, 7)
e.note(25.828125, 7).flick = 'L'

# m37-38. The outer hand flicks out every eighth against the taps.
# Lift on alternate strokes, leaving 0.4 s between lifts of that hand.
for i in range(4):
    e.air(37 + i/4, 14, 'AUR')
    e.air(38 + i/4, 1, 'AUL')

# m41-43. Keep all three small arcs over the taper. The full gold tap
# starts the taper and its tip is the start of the two outward swipes.
e.cut(41.5, 7)
e.long(41.5, 7).ex = True
e.cut(42.5, 7)
e.note(43.375, 11).flick = 'L'

# m43.5. The gold fork sends one hand right. The other steps left
# and back under three up traces. Take the lift on the last of those.
e.cut(43.5, 7)
fork = e.long(43.5, 7)
fork.ex, fork.air = True, 'AIR'
e.clear(43.625, 43.8)
e.drop(43.625, 1)
left = e.long(43.25, 12)
left.points.extend([(e.t(43.625) + 2, 0, 3, False), (e.t(43.6875), 0, 3, True),
                    (e.t(43.6875) + 2, 3, 2, False), (e.t(43.75), 3, 2, True)])
left.air = 'AIR'

# m43.875-44.75. The flashing strips alternate hands. At 44.25
# the left up trace and the new right gold hit fill the field
# together. Let each keep its own keys through the flash.
for m, k in ((43.875, 8), (44, 13), (44.125, 4), (44.25, 13), (44.375, 1), (44.5, 0)):
    e.cut(m, k)
    e.long(m, 9 if m == 44.5 else k).ex = True
for m, k in ((44.125, 13), (44.25, 3), (44.5, 1)):
    e.cut(m, k)
    e.long(m, k, end=True).air = 'AIR'
e.long(44.25, 3, end=True).points[-1] = (e.t(44.25), 0, 11, True)
# Leave the final 2 ticks for the full-width gold head at 44.625.
flash = e.long(44.5, 9)
flash.points.pop()
flash.points[-1] = (*flash.points[-1][:3], True)
e.long(44.625, 9).ex = True

# m44.75-45.5. Both hands flick up along the two guides and keep
# flicking at the ends of each crossing. Carry the original bends in
# the air, with plates only on the repeated ups. Right lands on the
# moving slide, left ends in the air before the taps at 45.583.
e.clear(44.8, 45.51)
for line in e.c.lines:
    rail = e.long(45, line.points[0][1] + 1)
    flight = [(t, x, w, 5, t == e.t(45.5)) for t, x, w, _ in rail.points if t <= e.t(45.5)]
    line.points[-1:] = flight
    if rail.last == e.t(45.5):
        e.c.longs.remove(rail)
    else:
        rail.points = [q for q in rail.points if q[0] >= e.t(45.5)]
        rail.ex = True
for n in between(44.8125, 45.25):
    if n.trace and n.flick == 'U':
        e.plates((n.tick / 384, *span(n.cell, n.width), 5))

# m47-48. Keep every tick of the flashing strip from the gold hit.
# The two pairs 3 and 6 ticks after its up flick are the same lift.
# At 48.125 and 48.375 both hands fan out from the centre. Follow
# those tiny fans and leave the last pair of lifts to the double at 48.5.
e.cut(47, 13)
flash = e.long(47, 13)
flash.ex = True
flash.points.append((e.t(47.890625), 0, 16, True))
e.clear(47.875, 47.91)
for m in (48.125, 48.375):
    e.clear(m, m + .03)
    tap, *echo = between(m, m + 6/384)
    x, w = span(tap.cell, tap.width)
    for i in (0, 1):
        pts = [(n.tick / 384, *span(n.cell, n.width), j == 1) for j, n in enumerate(echo[i::2])]
        e.slide((m, x + i*w//2, w//2), *pts, ex=True, air='AIR' if m == 48.125 else '')

# m49. Each full tap is the other hand's accent, not the second
# half of the sweep. Keep the 1/64 traces on either side of it.
for m, key in ((49, 12), (49.125, 8), (49.25, 1), (49.375, 8)):
    e.drop(m, key)
for m in (49, 49.25):
    notes = between(m, m + .25)
    head = next(n for n in notes if not n.trace)
    sweep([head] + [n for n in notes if n.tick > head.tick and n.trace and not n.flick])
    e.add('TAP' if m == 49 else 'CHR', m + .125, 0, 16)
# The next run of ups travels the entire field every quarter during
# the speed changes. Ride its changing width and lift at the end.
e.long(49.5, 8).air = 'AIR'

# m50-52. Both gold hits lead into the shaking strips. The second
# mirrored flash is unjudged like the first one. Draw it without
# adding a head. The centre trace is their shared tip.
for m in (50.5, 51.5):
    e.cut(m, 7)
    e.long(m, 7).ex = True
e.drop(51 + 337/384, 14)
for l in source.longs:
    if l.tick == e.t(51) + 337:
        e.c.crushes.extend(trail(l, color='BLK'))
e.cut(52.5, 7)

# m53. Continue through the overlapping blocks at 53.25. Keep both branches at
# 53.5, the small arc over the broad one and the following short
# holds. The next two sweeps start only 25 ms after the broad tail.
e.cut(53.25, 2)
e.long(53, 3).air = ''
for l in e.c.longs:
    if e.t(53.5) <= l.tick < e.t(53.875):
        l.ex, l.air = True, ''

# m53.89-54.25. Follow the two colours through the shared middle
# and back out. A two-key trace on the edge is part of the sweep.
# Both lift at 54.25. The two unjudged curls after it just draw in.
# Both early releases in compare are those decorative curls.
e.clear(53.89, 54.251)
for key in (3, 13):
    e.drop(53.890625, key)
    e.drop(54.25, key)
for gold in (False, True):
    sweep([n for n in between(53.890625, 54.25) if n.crit == gold or n.tick == e.t(54) + 6], air='AIR')
for l in source.longs:
    if l.tick == e.t(54.25):
        e.c.crushes.extend(trail(l))

# m54.5. Each full tap has its own trace 8 ticks later. Alternate
# hands on nine short holds instead of playing over one extra hold.
e.drop(54 + 200/384, 8)
e.clear(54.5, 54.875)
for i in range(9):
    m = 54.5 + i/24
    e.hold(m, m + 8/384, 8 * (i % 2), 8)

# m60.5. One gold hold under the four unjudged strokes of the
# butterfly. Retain the curves without asking for four more heads.
e.cut(60.5, 7)
e.long(60.5, 7).ex = True
for l in e.c.longs[:]:
    if l.tick == e.t(60) + 249:
        e.draw(*((t/384, x + w/2) for t, x, w, _ in l.points), color='BLK')
        e.c.longs.remove(l)

# m61-67. The side flicks have scattered traces, no following rail.
# Keep the lifted accents and the swipes. The taps over the alternating
# half-width holds in m69-72 are real strikes from the free hand.

# m76.5. Left sweeps out and back through the right-to-left run,
# meeting on the same centre trace. Keep the turns at the two-key
# edges and the separate right tap at the start. Lift at the full up.
for m, key in ((76.5, 2), (76.625, 13), (76.6875, 10), (76.875, 13)):
    e.drop(m, key)
e.clear(76.51, 77.01)
run = between(76.5, 77)
sweep([n for n in run if (n.trace or n.crit) and
       (n.tick <= e.t(76) + 328) and
       (not n.flick or n.tick % 384 in (256, 296, 328))])
sweep([n for n in run if e.t(76) + 240 <= n.tick <= e.t(76) + 280 and n.flick])
sweep([n for n in run if n.tick >= e.t(76) + 336], air='AIR')

# 31: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(31, 0, 31.25, 0)
e.line(31, 8, 31.25)

# 12.5: eight traces follow a single expanding and shrinking band.
# Stay down through both guides, from the right edge to the left.
# The gold full-width attack at 13 starts afresh after the gap.
assert e.clear(12.5, 13) == 8
e.slide((12.5, 14, 2), (12.71875, 4, 8), (12.9375, 0, 2), ex=True)
e.long(13, 0).ex = True

# 19.375 and 23.375: the centre strip opens to six keys.
# Take the gold attack on its free side, following every jump
# back to the edge. Mirror the exchange in the second phrase.
e.handoff(19.375, 11, 5)
e.handoff(23.375, 0, 5)
save(e, 744, 33)
