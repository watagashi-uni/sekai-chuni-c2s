"""怪獣になりたい APPEND

Long notes that shake, flash or leap are effects of the chart: kept as PJSK draws them, not made still."""
from song import *
e = start()
T = e.t


def heads(m):
    return [l for l in e.c.longs if abs(l.tick - T(m)) <= 2]


def notes(m, m2=None, kinds=('TAP', 'CHR', 'FLK')):
    a, b = T(m) - 2, T(m if m2 is None else m2) + 2
    return [n for n in e.c.notes if a <= n.tick <= b and n.kind in kinds]


def cut_all(m, m2=None, kinds=('TAP', 'CHR', 'FLK')):
    gone = notes(m, m2, kinds)
    e.c.notes = [n for n in e.c.notes if not any(n is g for g in gone)]


# 2, 4: a full-width tap and two full-width slides without heads under it, one running to each edge.
# The tap is their heads, a half each, so that two heads are not on top of each other.
for m in (2, 4):
    cut_all(m)
    for l in heads(m):
        c, w = l.at(l.tick + 192); left = c + w / 2 < 8
        l.points = [(t, c, w, s) if t > l.tick + 192 else (t, c, min(c + w, 8) - c, s) if left else (t, max(c, 8), c + w - max(c, 8), s)
                    for t, c, w, s in l.points]

# 28.375, 32.375: a short hold drawn on top of a longer one on the same keys: one hold.
for m, key in ((28.4375, 14), (32.4375, 2)): e.drop(m, key, end=True)
# 42: the right half of the fan carries the trace up. Lift off
# the release with the right hand. The left starts the narrow
# staircase at the far edge 91 ms later.
e.cut(42, 12)
e.long(42, 12, end=True).air = 'AIR'

# 45: a key a lane wide walks 1.3 keys a step. Rounded one by one, two of them share keys; laid edge to
# edge instead (as draft.py's tiles() lays stairs): 0-1 1-3 3-4 4-5 5-7 7-8 8-9 9-11.
walk = ((45, 0), (45.125, 0), (45.25, 2), (45.375, 4), (45.5, 4), (45.625, 6), (45.75, 8), (45.875, 10))
for (m, key), (cell, w) in zip(walk, ((0, 1), (1, 2), (3, 1), (4, 1), (5, 2), (7, 1), (8, 1), (9, 2))): e.place(m, key, cell, w)

# 63.875-64: the hold on the right ends where the middle slide starts: that one 2 keys wide, as its tap was.
l = e.long(64, 8); l.points[0] = (T(64), 7, 2, True)

# 65-69: a full-width critical tap; one half flicks up, the other is the head of a slide that crosses
# to the far side. Then two slides from the near side to the far one, which end in flicks up, and a
# shimmer on the other half up to the next full-width tap, where that half flicks up (kept as PJSK draws it). PJSK
# writes the heads as taps on top of headless slides: here the taps are the heads (ExTAPs). The two
# slides on the same keys are one, for one hand; the flicks up off held keys are AIRs on their ends.
for m, flip in ((65, 0), (66, 1), (67, 0), (68, 1)):
    up, on = ((0, 8), (8, 8)) if not flip else ((8, 8), (0, 8))
    cut_all(m)
    if m == 65: e.add('CHR', m, *up, air='AIR')
    else: e.long(m, up[0] + 4, end=True).air = 'AIR'   # the shimmer before it
    e.long(m, on[0] + 4).ex = True
    two = sorted(heads(m + .375), key=lambda l: l.points[-1][1])
    keep = two[0]; e.c.longs.remove(two[1])
    a, b = min(l.points[-1][1] for l in two), max(sum(l.points[-1][1:3]) for l in two)
    keep.points[-1] = (keep.last, a, b - a, True); keep.ex, keep.air = True, 'AIR'
    for n in notes(m + .375):
        if n.cell < on[0] + on[1] and on[0] < n.cell + n.width: e.c.notes.remove(n)
    e.add('CHR', m + .375, *up)

# 107.75-108: a full-width slide narrows into the middle while critical traces close in from both
# edges onto it and go out again, 1/64 apart, then flick up off both halves. The traces run
# along the slide under the same two flat hands: the slide is them, and its end the flick up. (As
# keys of their own, 1/64 apart, on both sides of a slide both hands hold, they would be a third hand.)
cut_all(107.8, 108.01)
e.long(107.75, 8).air = 'AIR'

# Everywhere: PJSK writes many heads as a tap on top of a slide without a head. The tap is the head
# (an ExTAP if critical), as wide as the tap where that is wider, narrowing to the slide at once.
for l in e.c.longs:
    t, a, w = l.points[0][:3]
    for n in [n for n in e.c.notes if n.tick == t and n.kind in ('TAP', 'CHR') and not n.air]:
        if min(n.cell + n.width, a + w) - max(n.cell, a) < 0.5 * min(n.width, w): continue
        e.c.notes.remove(n)
        l.ex = l.ex or n.kind == 'CHR'
        if n.cell < a or n.cell + n.width > a + w:
            l.points[0] = (t, min(n.cell, a), max(n.cell + n.width, a + w) - min(n.cell, a), True)
            if l.points[1][0] > t + 8: l.points.insert(1, (t + 8, a, w, False))
            l.kind = 'SLD'
# Everywhere: flicks up off held keys and off taps that flick up are written in PJSK again as trace
# flicks on top of them, or a few ticks beside them (57, 59, 64.5, 103, 105, 107, 109; 13.33-13.39 a
# wave of them over the ends of the two slides). Those are the same hands going up: the AIRs. As FLKs
# they would ask a hand to rub the floor while it lifts.
for n in [n for n in e.c.notes if n.kind == 'FLK']:
    near = [(l.points[-1][1], l.points[-1][2]) for l in e.c.longs if l.air and abs(l.last - n.tick) <= 8]
    near += [(x.cell, x.width) for x in e.c.notes if x.air and x.kind != 'FLK' and abs(x.tick - n.tick) <= 2]
    if any(min(n.cell + n.width, c + w + 1) - max(n.cell, c - 1) > 0 for c, w in near): e.c.notes.remove(n)
# m11: the edge hand lifts while the other stays on the
# two-key shaking strip. Its free fingers hit the outer part
# of the gold accent without a second slide head.
l = e.long(11, 8)
l.points[0] = (l.tick, 7, 2, True)
e.add('CHR', 11, 9, 7)

# m6: the two outer fingers must stay on the narrow strips
# that continue. Keep the playtested outward rub with the inner
# fingers. Release the two broad strips six ticks before the rub
# so the flicks are clear of their tails.
for cell, x, side in ((0, 3, 'L'), (8, 8, 'R')):
    l = e.long(6, cell, end=True)
    l.air = ''
    l.points[-1] = (T(6)-6, cell, 8, True)
    e.add('FLK', 6, x, 5, flick=side)

# 13: the five ups sweep across the tips in 68 ms. Carry the
# two actual releases, twelve ticks apart, to the two new heads
# at 14. The gold tap between them stays on its own.
e.line(13 + 11/32, 9, 14, 12)
e.line(13.375, 4, 14, 5)
save(e, 671, 38)
