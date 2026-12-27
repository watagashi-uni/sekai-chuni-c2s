"""推定ラブソング MASTER"""
from song import *
from draft import span, trail
e = start()

# 2, 4, 13, 40-41: each new arc is a real strike from the uncovered
# side of a wide panel. Preserve the side changes, then return to the
# original curve immediately after the attack.
for m, x, w in ((2, 8, 3), (2.25, 4, 3), (4.5, 9, 3), (13.25, 4, 3), (13.5, 4, 3),
                (40+5/24, 4, 3), (40+17/24, 4, 3), (41+5/24, 4, 3)):
    l = e.long(m, x)
    _, a, b, _ = l.points[0]
    l.points[:1] = [(l.tick, x, w, True), (l.tick + 2, a, b, False)]

# 2: the centre trace feeds the right fork over the held left arm.
l = e.long(2.5, 8)
l.points[:1] = [(l.tick, 8, 3, True), (l.tick + 2, 5, 6, False)]
l.ex = True

# 6, 14 and 43-44: same-side ups every 236 ms. The other hand
# takes the intervening keys; keep the whole outward sequence.
for m, x in ((6.125, 4), (6.25, 3), (6.375, 1), (6+7/12, 11),
             (14.5, 0), (14.625, 1), (43.125, 7), (43.25, 9),
             (44.125, 5), (44.25, 3)):
    e.note(m, x).air = 'AUR' if x >= 7 else 'AUL'

# 7-10: each side's six short holds end inside a wider trace.
# Stay down through the tip, with no extra rub against the taps.
for m, x in ((7, 4), (11.75, 9), (21.375, 12), (21.875, 1)):
    e.cut(m, x)
    e.long(m, x).ex = True
for m in (7, 9):
    for i in range(6):
        e.clear(m + i/4 + .125, m + i/4 + .13, ('FLK',))

# 10: two arms fan out from one key; set down side by side,
# then follow the original lobes back to the short middle trace.
e.cut(10.75+4/384, 7)
for l in e.c.longs:
    if l.tick == e.t(10.5):
        left = l.points[-1][1] < 8
        l.points[:1] = [(l.tick, 4 if left else 8, 4, True), (l.tick + 2, 4, 8, False)]
        l.points.append((l.last+4, 5 if left else 8, 3, True))

# 39: the first short hold starts right beside an incoming tip.
e.long(39.5, 10).ex = True

# 16: the headless shaking copy rides each real arc. 24, 28, 45,
# 46, 49 and 50: short silent marks sit inside two held panels.
# Draw these on the floor without extra heads or judgments.
groups = (24, 24.5, 28, 28.5, 45.5, 46, 49.5, 50)
for m in (16.75, 16.875):
    a = [l for l in e.c.longs if l.tick == e.t(m)]
    e.c.longs.remove(max(a, key=lambda l: len(l.points)))
    g = next(l for l in e.source.longs if not l.head and l.tick == e.t(m))
    e.c.crushes.extend(trail(g))
for m in groups:
    inside = lambda l: e.t(m+.28) <= l.tick < e.t(m+.32)
    e.c.longs = [l for l in e.c.longs if not inside(l)]
    e.c.crushes = [c for c in e.c.crushes if not (e.t(m+.25) < c.tick < e.t(m+.4))]
    for g in e.source.longs:
        if inside(g):
            e.c.crushes.extend(trail(g))
    # A centre strike feeds the lasting side directly through two
    # traces. The opposite side makes one fast outward swipe.
    e.cut(m, 7)
    l = next(l for l in e.c.longs if l.tick == e.t(m)+4)
    x = 3 if l.points[0][1] == 0 else 9
    l.points[:1] = [(e.t(m), 5, 6, True), (e.t(m)+4, x, 4, False),
                    (e.t(m)+8, l.points[0][1], 4, True)]
    l.ex = True

# 19: both tips move inward, ending at a shared centre trace.
for n in e.c.notes:
    if n.tick == e.t(19)+4:
        n.flick = 'R' if n.cell < 8 else 'L'

# 31 and 61: the free hand follows a ground guide until the last
# outward swipe. No AIR line through the two intermediate traces.
e.c.lines.clear()
for m, air in ((31.625, 'AUR'), (61.125, 'AUL')):
    e.clear(m, m+.13)
    e.slide(*[(n.tick/384, *span(n.cell, n.width)) for n in e.source.notes
              if e.t(m) <= n.tick <= e.t(m+.125)], ex=True, air=air)

# 11: bring both hands in from the outer slide releases to the narrower
# chord.
e.line(11.25, 0, 11.375, 1)
e.line(11.25, 13, 11.375, 9)
# 31: carry the right slide release straight up to the next hold.
e.line(31.75, 9, 32, 8)
# 32 and 33: bring each raised hand back on its next hit after the gap.
for m, x, y in ((32.125, 8, 8), (32.625, 11, 8), (32.875, 12, 11), (33.125, 0, 0)):
    e.line(m, x, m+0.125, y)
# 40: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(40.375, 8, 40.5, 11)
# 40: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(40.5, 0, 40+17/24, 4)
# 43 and 44: alternate the flicks over the rests, starting on the left.
for m, x, y in ((43.5, 0, 3), (44.5, 8, 8)):
    e.line(m, x, m+5/24, y)
save(e, 776, 30)
