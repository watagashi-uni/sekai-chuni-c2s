"""黒塗り世界宛て書簡 MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m4: return across the same two cells on the second rub.
e.note(4.625, 11).flick = 'L'

# m8, 79 and 87: the free hand repeats three ups in 162 ms,
# too short for an air line. Rub twice and lift on the third.
for m, x in ((8, 10), (79, 4), (87, 4)):
    e.note(m+.375, x).flick = 'L' if m == 8 else 'R'
    e.kind(m+.5, x, 'CHR')
    e.air(m+.5, x)

# m12, 83 and 91: both short guides swipe straight onto
# holds. The second even has a trace just before the head.
for m, a, b in ((12, 12, 2), (83, 2, 12), (91, 2, 12)):
    e.long(m+1/3, a).ex = True
    e.long(m+13/24, b).ex = True

# m15-73: each gold block starts with a real tap. Make it
# the head of the strip, keeping every short hold separate.
# At m60-73 the stationary critical trace marks the release,
# sometimes covering only the half opposite a fresh tap.
for g in source.longs:
    if g.kind == 'GUIDE' or g.head or g.tick >= e.t(74):
        continue
    m = g.tick/384
    x, w = span(*g.points[0][1:3])
    n = e.note(m, x, ('CHR',))
    assert (n.cell, n.width) == (x, w)
    e.c.notes.remove(n)
    e.long(m, x).ex = True
    if m > 59:
        t, = [n for n in source.notes if n.trace and n.crit and n.tick == g.last]
        a, b = span(t.cell, t.width)
        e.c.notes[:] = [n for n in e.c.notes if (n.tick, n.cell, n.width) != (g.last, a, b)]

# m17: the left trace lifts from the narrow tip. Take the
# exposed right side of the full gold attack and swing right.
# At 25 the lift is already clear of the next head.
for m, key in ((17, 1), (25, 4)):
    e.cut(m, key)
    e.long(m, key, end=True).air = 'AIR'
e.handoff(17, 5, 11)
# m22: the separate tap on the broad hold swipes left, like
# its neighbours. Keep the hold full width throughout.
l = e.long(22.5, 7)
l.kind, l.ex = 'HLD', True
l.points = [l.points[0], l.points[-1]]
e.add('FLK', 22+49/64, 0, 5, flick='L')

# m28: each up peels off the right edge of the stepped
# strip while the left hand stays on the narrowing base.
for m, x in ((28, 13), (28.25, 9), (28.5, 5)):
    e.kind(m, x, 'CHR')
    e.air(m, x)

# m61 and 65: three steps at 68 ms intervals head left.
# Start on the actual tap, keeping the three steps equidistant
# between the outside edges of the sweep.
for m in (61.625, 65.125):
    if m == 65.125:
        e.drop(m, 5)
    n = e.note(m, 4 if m < 62 else 13)
    e.c.notes.remove(n)
    e.clear(m, m+.13, ('FLK',))
    e.slide(*((m + i/24, n.cell - 1 - i, 5) for i in range(4)),
            air='AUL' if m < 62 else '')

# m64 and 70-71: the zero-length left tap and same-key
# flick are a single accent alongside the held right half.
for m in (64.125, 70.25, 70.625, 71):
    e.clear(m, m+.01, ('FLK',))
    e.air(m, 1, 'AIR' if m < 65 else 'AUL')

# m74-76: the five gold blocks are one sustained press.
# Only the last has a judged release. The four flickers
# during the stops and jumps must not ask for a new strike.
for m in (74, 75, 75.25, 75.5, 75.75):
    e.drop(m, 7)
e.hold(74, 76, 0, 16, ex=True)
for g in source.longs:
    if e.t(74) < g.tick < e.t(76) and not g.head:
        e.c.crushes.extend(trail(g, color='BLK' if g.ex else 'GRY'))

# m92-97: the entire glitch after the final two releases is
# unjudged. Draw the original edges through the speed jump.
e.drop(92, 7)
for g in source.longs:
    if g.tick == e.t(92):
        e.c.crushes.extend(trail(g))

# 5, 9 and 28: alternate the slide releases over the rests, starting on
# the left.
for m, x, y in ((5, 1, 3), (9, 8, 8), (28.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 8, 36 and 43: sustain the flicks over the long notes on the other
# side. Land on the next slide for that hand.
for m, x, y in ((8.5, 8, 8), (36.5, 0, 4), (43.875, 0, 4)):
    e.line(m, x, m+0.25, y)
# 11 and 82: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((11.75, 0, 0), (82.75, 11, 12)):
    e.line(m, x, m+0.375, y)
# 29: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(29.75, 0, 30, 0)
# 30-34: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((30.25, 8, 8), (31.25, 4, 3), (32.25, 8, 12), (32.75, 11, 11), (33.75, 4, 0),
                (34.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 37, 39 and 83: hold both lifts up to the next chord.
for m, x, y in ((37, 0, 0), (37, 11, 11), (39, 0, 0), (39, 11, 8), (83.75, 1, 0), (83.75, 11, 12)):
    e.line(m, x, m+0.25, y)
# 79: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(79.5, 1, 79.75, 1)
# 87: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(87.5, 1, 87.75, 1)

# 73.5: take the four broad flicks right-left-right-left as they move
# across. The right hand comes down on the full-width hold.
e.air(73.5, 4, 'AUR')
e.air(73.75, 1, 'AUR')
# 46.5: alternate from the full-width release through the two gold ups.
# This gives each hand 432 ms between lifts.
for m in (46.5, 46+2/3):
    e.air(m, 0)

# 12, 83 and 91: slide from the tap into the short resting part on
# the right, then the left. Hold to the original end.
for m, x, y in ((12.3125, 8, 11), (83.3125, 4, 1), (91.3125, 4, 1)):
    e.lead_in(m, x, 8, y)
save(e, 704, 31)
