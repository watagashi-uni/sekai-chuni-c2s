"""0.0000034 MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# 15-19: each three-note brush runs left, even on the right half.
# The two longer guides at 18 and 18.375 both double back. Each
# starts on its own tap. At 18.75 the rapid brushes reset on the
# right after each trip left, so keep them separate.
n = e.note(19.125, 12)
n.kind = 'FLK'
for n in e.c.notes:
    if n.kind != 'FLK': continue
    m = n.tick / 384
    if 15.75 < m < 16.5 or 18 < m < 19.5:
        n.flick = 'R' if 18.1875 < m <= 18.5625 else 'L'
# 25: the right hand finishes the hold and takes the second lift.
# Two lifts 167 ms apart on the right do not work. Take the left-right
# pair, the left at 25.75, then the closing right-left pair.
e.air(25.25, 1, 'AUL')
e.air(25.5, 7, '')
e.air(26, 13, 'AUR')

# 33.75 and 35.25: the one tap opens into two headless curves.
# Keep one timed attack and give the second branch a gold head.
for m in (33.75, 35.25):
    e.cut(m, 7)
    max((l for l in e.c.longs if l.tick == e.t(m)), key=lambda l: l.last).ex = True
# 34.5 and 34.75: the trace just after each curve points inwards.
e.note(34.515625, 6).flick = 'R'
e.note(34.765625, 9).flick = 'L'

# 57: the old curve already holds the left three keys. The right gold
# tap starts its twin. Restore the full moving width two ticks later,
# just as the first curve opens out. The tap needs only one judgement.
e.cut(57, 9)
l = e.long(57, 9)
l.points[:1] = [(e.t(57), 8, 3, True), (e.t(57) + 2, 5, 6, False)]
l.ex = True

# 64.25: four leftward steps from a plain tap, not a lift. Leave the
# separate left-hand accent at 64.5 and protect the tap after the sweep.
e.c.lines.clear()
e.kind(64.25, 12, 'TAP')
e.cut(64.5, 5)
for i, (x, w) in enumerate(((11, 2), (8, 4), (7, 2), (4, 4)), 1):
    e.add('FLK', 64.25 + i/16, x, w, flick='L')
e.kind(64 + 7/12, 6, 'CHR')
# 68.5: start R-L-R after the left accent. The hand need not lift
# again until the right accent at 69.

# 69.75-74.25: four actual heads. The other holds have no heads and
# just shift one lane on each trace. Keep the square steps, the sustained
# gaps between them and the final swelling curve with its lift.
for m, k, steps in ((69.75, 0, (2, 3, 5)), (70.5, 8, (10, 11, 13)),
                    (71.25, 3, (5, 6)), (72.75, 5, (6, 7, 9, 10))):
    l = e.long(m, k)
    l.kind = 'SLD'
    for i, key in enumerate(steps, 1):
        part = e.long(m + i/4, key)
        e.c.longs.remove(part)
        l.points[-1] = (part.tick - 1, *l.points[-1][1:3], False)
        l.points.extend(part.points)
        l.air = part.air
# At 73.5 show both adjacent traces on the joint before moving right.
i = next(i for i, p in enumerate(l.points) if p[0] == e.t(73.5))
l.points[i:i+1] = [(e.t(73.5), 5, 6, True), (e.t(73.5) + 1, 8, 3, False)]
e.cut(73.5, 6)

# 78-79: only the left hand can lift. The right has to travel left
# along the short guide immediately. Restore its first missing endpoint.
for m in (78.375, 78.75, 79.125, 79.5): e.air(m, 14, '')
e.add('FLK', 78.40625, 7, 4, flick='L')

# 81-84 and 108-112: a side arrow leads straight into a round trip,
# not into the air. At 84.375 and 112.125 only the other hand lifts.
for m, k in ((81, 12), (82.5, 1), (84.375, 12), (108.75, 12),
             (109.125, 1), (110.25, 1), (110.625, 12), (112.125, 1)):
    e.air(m, k, '')
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m + .1875) < n.tick <= e.t(m + .375):
            n.flick = 'L' if k == 1 else 'R'
e.long(109.5, 12).ex = True

# 86-88, 102-105 and 114-115: gold taps are the heads of the
# headless fans. At 86.25 and 114 the side arrows follow the moving
# edge of the fan, so keep that hand on it.
for m, k in ((86.25, 7), (87.75, 7), (88.5, 7), (102, 1), (102.75, 12),
             (103.5, 1), (105, 12), (114, 7), (115.5, 7)):
    e.cut(m, k)
    e.long(m, k).ex = True
# 90-91 and 118-119: the quick side flicks from each gold tap
# start within 11 ms. Keep the fingers on the surface through them.
e.swipe(90.75, 6, 'L')
for m in (91.125, 91.5, 91.875, 118.5, 118.875, 119.25): e.air(m, 8, '')
# 98.25: one sweep to the right, four traces just three ticks apart.
# Use a straight seven-key strip so the middle trace makes no notch.
e.clear(98.25, 98.29)
e.slide(*((98.25 + i/128, i, 7) for i in range(5)), ex=True)
# 119.5: the first of five parallel yellow strokes between sweeps
# begins on the same tap as the top edge.
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(119.5) and g.last == e.t(119 + 19/24):
        e.c.crushes.extend(trail(g))
e.long(119.75, 14).ex = True

# 132.875-134.5: one full up before the 10000x jump. Left lifts
# while right holds all 39 plain traces through the flashing wedges.
# Keep both steps at 133.354 and 133.375, with no blind reattacks.
e.place(132.875, 1, 0, 8)
e.clear(132.9, 134.51, ('FLK',))
flashes = [n for n in source.notes if e.t(132.875) < n.tick <= e.t(134.5)]
assert len(flashes) == 39 and all(n.trace and not n.flick and n.width == 16 for n in flashes)
e.slide((132.875, 8, 8), (132.875 + 2/384, 0, 16, False),
        *((n.tick/384, 0, 16) for n in flashes), ex=True)
# 145.25: after the real hold, two unjudged gold curves cross into
# the final trails. Draw both without two new heads on the release.
for l in source.longs:
    if l.kind != 'SLD' or l.head or l.end: continue
    if l.tick == e.t(145.25): e.drop(145.25, 7)
    if e.t(132.875) <= l.tick <= e.t(134.5) or l.tick == e.t(145.25):
        e.c.crushes.extend(trail(l))

# m92-101: three strings of dotted strips have exactly one real
# attack each. All later heads are traces, even the one that
# grows into the last moving slide. Preserve each flash as a
# visible step, then follow the original bend and its release.
for m, last, x in ((92.25, 94.25, 7), (96 + 5/12, 97.25, 5), (100 + 1/12, 101, 8)):
    base = e.long(m, x)
    parts = sorted((l for l in e.c.longs if base.tick < l.tick <= e.t(last)
                    and l.points[0][1] == x), key=lambda l: l.tick)
    base.kind = 'SLD'
    base.points.pop()
    for l in parts:
        base.points.append(l.points[0])
        e.c.longs.remove(l)
    base.points.extend(parts[-1].points[1:])
    base.air = parts[-1].air

# 51.25 and 51.5: two short guides, one outward stroke
# each. Keep the 230 ms gap between them.
for m in (51.25, 51.5):
    e.flick(m, 11, 'R')

# 3: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(3.375, 4, 3.75, 1)
e.line(3.375, 10, 3.75)
# 40-48: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((40, 4, 5), (41.5, 9, 8), (43, 11, 12), (44.5, 3, 1), (46.5, 0, 1), (48, 12, 12)):
    e.line(m, x, m+0.25, y)
# 74: hold both lifts up to the next chord.
e.line(74.25, 0, 74.5, 0)
e.line(74.25, 8, 74.5, 5)
# 120: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(120.75, 11, 121, 8)
# 123, 124 and 125: alternate the flicks, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((123.375, 12), (124.125, 0), (124.875, 12), (125.625, 0)):
    e.line(m, x, m+0.25, x)

# 81-84 and 109-112: the arcing strokes reach the following hits 63
# ms early. Mark each return in gold, including the attack on the
# opposite half at the change of direction.
for m, x in ((81.4375, 7), (82.9375, 4), (84.8125, 8),
             (109.125, 0), (110.625, 8), (112.5625, 0)):
    e.kind(m, x, 'CHR')
save(e, 691, 34)
