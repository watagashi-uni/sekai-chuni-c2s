"""人マニア MASTER"""
from song import *
from draft import approach, span, stroke, trail
e = start()

# 2: the tiny gold traces are the pulse of the wide up flick itself.
# Use a single strike and lift from the last contact, 25 ms later.
e.cut(2, 8)
e.drop(2 + 3/384, 7)
e.hold(2, 2 + 1/64, 0, 16, ex=True, air='AIR')

# 3.75: both flashing sides share one strike. Divide the cap and
# keep their full expansions, with the silent border behind them.
for l in e.c.longs:
    if l.tick == e.t(3.75):
        x = 0 if l.points[1][1] < 8 else 8
        l.points[0:1] = [(l.tick, x, 8, True), (l.tick+2, 0, 16, False)]
for g in e.source.longs:
    if g.tick == e.t(3.75) and g.kind == 'GUIDE': e.c.crushes.extend(trail(g))

# 7.75: the two outer tips sweep back to the contact in the middle.
# Continue the left hand through the wide release without a regrab.
e.clear(7.75, 7.8)
centre = e.long(7.78125, 7)
a, b = (e.long(7.75, k, end=True) for k in (1, 13))
a.points.extend(centre.points)
a.air = centre.air
e.c.longs.remove(centre)
b.points.append((e.t(7.78125), 7, 4, True))

# 8-10: the side flick takes its side of the full strike. The other
# hand has the rest, not a one-key tap under the flick. At 9 the left
# strip has already reached that edge, so lift straight off its tip.
for m in (8.25, 8.75, 9.25, 9.75):
    n = e.note(m, 0, ('CHR',))
    n.cell, n.width = 5, 11
    if m > 9:
        e.cut(m, 2)
        e.long(m, 1, end=True).air = 'AUL'

# 11: the wide traces on the two releases are caught by the held hand.
for m, k in ((11.125, 10), (11.375, 3)): e.cut(m, k)

# 12-13: cross the long narrow ribbon along the guides. Take each
# headless diagonal from the preceding tap without striking again.
for m, x, k in ((12, 6, 9), (12.5, 10, 5), (13, 3, 11), (13.5, 13, 2)):
    n = e.note(m, x)
    l = e.long(m + 1/12, k)
    l.points.insert(0, (e.t(m), n.cell, n.width, True))
    e.cut(m, x)

# 14.25: one centre strike separates into two arms. Keep the stop and
# both lifts, with a visible step on each half of the fork.
e.cut(14.25, 7)
for l in e.c.longs:
    if l.tick == e.t(14.25):
        x = 5 if l.points[-1][1] == 0 else 8
        l.points[:3] = [(l.tick, x, 3, True), (e.t(14.5), x, 3, True)]

# 21: each side flick already starts the 25 ms pulse of full-width
# traces. Hold only to the last one and release in the original direction.
for m, d in ((21.625, 'AUR'), (21.75, 'AUL')):
    e.cut(m, 7)
    e.drop(m + 2/384, 7)
    e.hold(m, m + 1/64, 0, 16, ex=True, air=d)

# 24-25: keep the central attack full size. Its headless half is
# held to the release, not hit again underneath.
for m, x in ((24.25, 8), (24.5, 4), (25.25, 8), (25.5, 4)):
    e.cut(m, 6)
    h = e.long(m, x)
    h.kind = 'SLD'
    h.points[0:1] = [(h.tick, 4, 8, True), (h.tick+2, x, 4, False)]

# 28.5: the two guides cross, one from the held tip and one from a
# gold attack. Draw both, keeping the two short stops at 29.5 separate.
e.clear(28.5, 28.6)
e.drop(28.5 + 1/64, 8)
l = e.long(28.375, 6)
l.kind = 'SLD'
l.points.append((e.t(28.5625), 12, 4, True))
e.glide(4, (28.5, 12), (28.5625, 5), ex=True)
e.long(29.5, 1).ex = True
e.cut(29.5625, 8)
e.long(29.375, 8).points[-1] = (e.t(29.5625), 7, 4, True)

# 31, 59: the close lifts alternate hands. Keep both halves, with the
# outside hand taking each side flick and the other ready for the next.
for m, x in ((31.125, 6), (31.5, 6), (31.75, 9), (59.5, 10), (59.75, 5)):
    e.air(m, x)
e.air(59.125, 8, 'AUR')

# 33: two gold attacks each lead to a quick outward swipe. The
# release at 33.75 goes left, with both of its traces on one stroke.
for m, k, d in ((33, 13, 'R'), (33.25, 1, 'L'), (33.75, 10, 'L')):
    n = e.note(m + 1/64, k)
    n.kind, n.flick = 'FLK', d
e.add('FLK', 33.78125, 7, 4, flick='L')
# 34.625: the wide repeat is the free right hand's attack. Give it
# the right half while the original central hold stays full size.
e.place(34.625, 8, 8, 8)
e.kind(34.625, 9, 'CHR')

# 35 and 63: two headless sides fan out from a common centre.
for m in (35.25, 63.25):
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.points = approach(l.points, 4 if l.points[-1][1] == 0 else 8, 4, e.c.notes)

# 39.75: the speed flash starts with a three-tick hold. Stay on the
# same contact through the alternating wide traces, up to the full end.
e.drop(39.75, 7)
e.clear(39.75, 40.05)
pulses = [(n.tick, *span(n.cell, n.width), (n.tick % 24 == 0))
          for n in e.source.notes if e.t(39.75) < n.tick <= e.t(40) and n.trace]
e.c.longs.append(Long('SLD', [(e.t(39.75), 0, 16, True)] + pulses))

# 40: catch the isolated contact on gold, then follow the small
# diagonal under the left up flick. 47.75 already has both hands rising.
e.clear(40.25, 40.8)
e.add('CHR', 40.25, 7, 2)
e.glide(3, (40.5, 4), (40.625, 7), (40.75, 9), ex=True)
e.add('CHR', 40.625, 0, 4, air='AIR')
# 46.625: when the full strip jumps right, let the other hand lift
# just left of centre so that the fingers staying on the ribbon are clear.
e.cut(46.625, 7)
e.add('CHR', 46.625, 4, 3, air='AIR')
e.cut(47.75, 7)

# 48-50: preserve the small crossed strokes on each taper as unjudged
# drawings. The original short attacks underneath stay independent.
for g in e.source.longs:
    if e.t(48) <= g.tick < e.t(51) and not g.head and not g.end:
        (t, x, w, _), (u, y, v, _) = g.points
        e.c.crushes.append(stroke(t, x+w/2, u, y+v/2, 'YEL'))

# 51: start the trace-headed return on the right tap. Take the guide
# across the stationary hand before lifting from the left edge.
e.kind(51, 13, 'CHR')
e.cut(51.375, 12)
l = e.long(51.5, 1)
l.points.insert(0, (e.t(51.375), 11, 5, True))
l.ex = True
e.line(51, 13, 51.375, 12)
# 52-53: protect the three crossing attacks from the sustained strip.
for m, k in ((52.25, 1), (52.75, 12), (53.25, 1)): e.long(m, k).ex = True
e.note(53.765625, 8).flick = 'L'  # 53.75: one uninterrupted left swipe.

# 55-56: lift on both outer traces, then stay on the right column.
# The following two sweeps each resolve into two moving trace heads.
e.clear(55, 55.99)
for x in (0, 12): e.add('CHR', 55, x, 4, air='AIR')
e.hold(55.25, 55.75, 9, 3, ex=True)
for m, x, y, k in ((56, 1, 9, 13), (56.5, 12, 4, 2)):
    e.clear(m - 1/24, m + 1/24, ('FLK',))
    for a, key, dx in ((m, 7, x), (m + 1/24, k, y)):
        l = e.long(a, key)
        l.points.insert(0, (e.t(m - 1/24 if a == m else m + 1/48), dx, 3, True))
        l.ex = True

# 57.5: each full-width hit is followed by three same-direction flick
# traces within 25 ms. Lift once at the edge of the same short stroke.
for m, x, d in ((57.5, 11, 'AUR'), (57.625, 0, 'AUL')):
    e.cut(m, 7)
    e.slide((m, 0, 16), (m + 1/64, x, 5), ex=True, air=d)

# 61: these gold contacts and the last pair leaving the tip are fast
# side sweeps. Keep the real taps and restore the left-to-right exit.
for m, x, d in ((61, 13, 'R'), (61.25, 1, 'L'), (61.75, 4, 'R')):
    n = e.note(m + 1/64, x)
    n.kind, n.flick = 'FLK', d
e.add('FLK', 61.78125, 5, 4, flick='R')

# 62.625: start on the free left half under the sustained right hand.
# Return to full width immediately and keep the two separate releases.
l = e.long(62.625, 1)
l.ex = True
l.points[:1] = [(l.tick, 0, 8, True), (l.tick + 2, 0, 16, False)]

# 64: both hands go right in parallel. 72: two paths cross, the left
# entering a trace head before the slowdown, the right sweeping off.
e.note(64.265625, 5).flick = 'R'
e.cut(72, 1)
e.clear(72, 72.05, ('FLK',), (0, 8))
l = e.long(72 + 3/64, 6)
l.points.insert(0, (e.t(72), 0, 5, True))

# 74: the left hand stays down as its wedge shrinks and the other
# opens outwards. The up trace belongs to the free hand at the split.
e.clear(74, 74.6)
e.slide((74, 0, 13), (74.0625, 0, 13), (74.125, 0, 12),
        (74.1875, 0, 11), (74.25, 0, 9), (74.3125, 0, 7),
        (74.375, 0, 4), (74.5, 0, 4), ex=True, air='AIR')
e.long(77.25, 1).ex = True  # 77: a contact joins the widening right side.

# 5, 28 and 29: sustain the flicks over the ground notes on the other
# side. Land on the next hit for that hand.
for m, x in ((5, 11), (28.25, 12), (29.25, 0)):
    e.line(m, x, m+0.25, x)
# 5: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(5.5, 11, 5.75, 11)
# 7: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(7, 0, 7.1875, 4)
# 11 and 14: bring both hands in from the outer lifts to the narrower
# chord.
for m, x, y in ((11.75, 0, 5), (11.75, 13, 8), (14.75, 0, 4), (14.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 28 and 29: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((28.75, 12, 9), (29.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 35 and 63: carry the paired slide releases over the gap to the two
# new heads.
for m in (35.5, 63.5):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 12, m+0.25, 12)
# 47: both hands rise on the chord. Land the left on the slide and let
# the right finish in the air.
e.line(47.75, 0, 48, 1)
e.line(47.75, 8, 48)
save(e, 664, 30)
