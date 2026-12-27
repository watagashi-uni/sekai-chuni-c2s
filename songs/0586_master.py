"""ヤンキーボーイ・ヤンキーガール MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m10: the first two swipes travel in from the left, then
# two from the right. Keep the other hand's paired up accents.
for m, x, way in ((10.5, 4, 'R'), (10.625, 4, 'R'),
                  (10.75, 9, 'L'), (10.875, 9, 'L')):
    e.note(m + 1/48, x).flick = way

# m14 and 55: ground taps zigzag on the guide every 120 ms.
# Keep every turn and the left taps, lifting right at m15.
# The second passage lands on a fresh full-width gold attack.
e.c.lines.clear()
for m, x, w, end, air in ((14.5, 11, 5, 15, 'AUR'), (55.5, 8, 4, 56.1875, '')):
    e.cut(m, x)
    if air:
        e.cut(end, x)
    e.slide((m, x, w), *((n.tick/384, *span(n.cell, n.width))
                         for n in source.notes if e.t(m) < n.tick <= e.t(end)
                         and n.trace), air=air)

# m16/51: stationary gold taps with traces four ticks later
# remain individual short holds. m28: one head splits into two.
for l in e.c.longs:
    if l.kind == 'HLD' and l.tick//384 in (16, 51) and l.last-l.tick == 4:
        l.ex = True
    if l.tick == e.t(28.25) and l.points[-1][1] == 12:
        l.ex = True

# m27 and 31: the outside triples come 240 ms apart. Keep
# the first and last lift on each side, with the doubles intact.
for m, x, way in ((27, 14, 'R'), (27.5, 1, 'L'), (31, 6, 'R'), (31.5, 9, 'L')):
    e.air(m, x, 'AU'+way)

# m33-38 and 45: the single trace at the tip of each tiny
# guide is an outward swipe only 20 ms after the attack.
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick//384 in (33, 34, 35, 37, 38, 45) and g.last-g.tick == 4:
        x, w = span(*g.points[-1][1:3])
        e.add('FLK', g.last/384, x, w)
        e.note(g.last/384, x).flick = 'L' if x == 0 else 'R'

# m40: the two taps travel to the right edge and stay there
# through both traces. m43: the double guide opens into a
# left swipe and a moving right strip. Protect that head.
for m in (40.0625, 40.4375):
    e.cut(m, 9)
    e.clear(m, m+.26, ('FLK',))
    e.slide((m, 8, 3), (m+1/16, 13, 3, False), (m+1/8, 13, 3), (m+.25, 13, 3))
e.long(43.875 + 1/48, 13).ex = True

# m46 and 54: only the final triangle of each group has a real
# release (m47 and 55, one hand holds while the other lifts).
# Draw the earlier unjudged outlines beside the wide side flicks.
# These are the three apparent early releases in compare.
for m in (46, 46.5, 54.5):
    e.drop(m, 7)
    g, = [l for l in source.longs if l.tick == e.t(m)+1]
    e.c.crushes.extend(trail(g))

# m53-54: both crossing slides end on ups. The next three
# double flicks each lead straight along two outward guides.
# Stay on the ground for their FLKs, lifting on the preceding tails.
for x in (4, 11):
    e.long(53.75, x).air = 'AIR'
    e.air(54.25, x, '')

# m58: the left gold tap itself starts the headless strip.
e.cut(58.375, 5)
e.long(58.375, 5).ex = True

# 0-3: one short trace run between the two sides' taps. Sweep
# to the right twice, then use the mirrored gesture twice.
for bar in range(4): e.swipe(bar + .375, 7, 'R' if bar < 2 else 'L')

# 8: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(8.5, 9, 8.625, 13)
# 21: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(21, 8, 21.125, 12)
# 28, 32 and 44: hold both lifts up to the next chord.
for m, x, y in ((28.375, 0, 0), (28.375, 12, 11), (32.375, 0, 0), (32.375, 12, 11), (44.125, 0, 0),
                (44.125, 8, 11)):
    e.line(m, x, m+0.125, y)
# 29: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(29.125, 11, 29.25, 11)
# 29: carry the right flick outwards to the next tap.
e.line(29.625, 8, 29.75, 11)
# 39: hold both flicks up to the next chord.
e.line(39, 0, 39.25, 0)
e.line(39, 9, 39.25, 11)
save(e, 586, 31)
