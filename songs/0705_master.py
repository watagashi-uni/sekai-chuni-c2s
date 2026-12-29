"""ラズベリー＊モンスター MASTER"""
from song import *
from draft import span, trail
e = start()

# 0-1.5: the two full-width traces stay down to the first lift. Follow
# the three shrinking guide panels in the air, one plate per later up.
e.clear(0, 1.625)
e.slide((0, 0, 16), (190/384, 0, 16), (1, 0, 16), ex=True)
e.line(1, 12, 1.5, via=[(1.25, 5, 6, 5)])
e.c.lines[-1].points[-1] = (e.t(1.5), 0, 5, 5, True)
e.plates((1.25, 5, 6, 5), (1.5, 0, 5, 5))

# 9, 13, 21: the critical tap supplies the missing slide head.
# Leave both shaking curtains and the strikes on top at full width.
for m, x in ((9.625, 11), (13.625, 0), (21.875, 0)):
    e.cut(m, x)
    e.long(m, x).ex = True

# 17: both hands swap and return on the guides before sweeping out.
# Follow the two traces as steps, then flick once per side off the tips.
e.clear(17.75, 17.97)
for x, other, key, up in ((5, 8, 0, 'AUL'), (8, 5, 11, 'AUR')):
    l = e.long(17.75, x, end=True)
    l.points.extend([(l.last + 40, other, 3, True), (l.last + 80, x, 3, True)])
    e.air(18, key, up)

# 24, 26, 40, 49, 78: right up before the left-hand accent, a hand
# apiece. At 47 the slide into 4-8 can catch the next left tap early.
for m in (24.75, 26.75):
    e.air(m, 12)
for m in (40.75, 49.75, 78.75):
    e.air(m, 8, 'AUR')
e.kind(47.5625, 5, 'CHR')

# 36/38, 44/46, 74/76, 82/84: the hand is already up on the side flick.
# Carry its repeated ups in the air, following the width and oscillation
# of the traces. The plates would run directly over the widening
# and full-width slides. Keep all the turns on the raised line.
for m, key in ((36, 12), (38, 2), (44, 2), (46, 12),
               (74, 12), (76, 2), (82, 2), (84, 12)):
    end = e.long(m + .125, 5).last
    e.drop(m + .125, 5)
    e.kind(m - .125, key, 'CHR')
    ups = [(n.tick/384, *span(n.cell, n.width), 5) for n in e.source.notes
           if e.t(m) < n.tick <= end and n.trace and n.flick == 'U']
    e.line(m - .125, key, ups[-1][0], via=ups[:-1])
    e.c.lines[-1].points[-1] = (e.t(ups[-1][0]), *ups[-1][1:], True)

# 51, 89: the full-width up is the release of the last short hold.
for m, x in ((51.875, 4), (89.875, 8)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'

# 57-63: the tap and the narrowing guide are one press. On the right
# they run into an existing moving slide. Keep the simultaneous quick
# sweeps off both tips and point each pair in its actual direction.
for m, w, mid in ((57, 13, 9), (61, 16, 11)):
    e.clear(m + .125, m + .375)
    e.slide((m + .125, 0, w), (m + .1875, 0, mid), (m + .25, 0, 5), ex=True)
for m, x, spans in ((59, 7, [(3, 13), (7, 9), (11, 5)]),
                    (63, 8, [(0, 16), (5, 11), (11, 5), (9, 4)])):
    l = e.long(m + .5, x)
    e.clear(m, m + .5)
    l.ex = True
    l.points[:0] = [(l.tick - 48 * (len(spans) - i), a, w, True)
                    for i, (a, w) in enumerate(spans)]
for n in e.c.notes:
    for m in (58, 60, 62):
        if e.t(m) - 8 <= n.tick <= e.t(m):
            n.flick = 'L' if m == 60 else 'R'

# 70-72: the two accelerating guide crossings have no ground attacks.
# Draw their paths over the gap and take both real slides at the split.
# Restore the stepped guide outline at 1 and every flickering frame
# at 94-96 too, including the short gaps the draft left undrawn.
e.c.crushes = [c for c in e.c.crushes if c.tick < e.t(94)]
for g in e.source.longs:
    if g.kind == 'GUIDE' and (g.tick in (0, e.t(70)) or g.tick >= e.t(94)):
        e.c.crushes.extend(trail(g))

# 86: here BOTH hands are occupied. Let the two fans carry the up
# pulses as steps nearest each integral edge, lifting together at 87.25.
e.clear(86.125, 87.25, ('FLK',))
for x in (0, 9):
    l = e.long(85.875, x)
    l.points[-1:-1] = [(e.t(86.125) + round(i * 27/8)*16, i if x else 0, 16-i, True)
                       for i in range(1, 8)]

# 94-96: only the first pair of holds has heads. The other flashes are
# headless over a 10000x scroll. Keep both hands down to the final two
# traces and show the pulses as steps, with the guide flashes intact.
e.clear(94, 97)
e.c.longs = [l for l in e.c.longs if l.tick < e.t(94)]
for x in (0, 8):
    times = [n.tick/384 for n in e.source.notes if n.tick >= e.t(94) and n.cell == x]
    e.slide((94, x, 8), *((m, x, 8) for m in times))

# 9 and 13: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((9.875, 8, 8), (13.875, 0, 3)):
    e.line(m, x, m+0.25, y)
# 20 and 22: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((20.75, 8, 11), (22.75, 3, 0)):
    e.line(m, x, m+0.25, y)
# 52 and 90: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((52.25, 11, 9), (90.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 52, 53 and 54: sustain the slide releases over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((52.5, 0, 0), (53, 0, 0), (53.5, 0, 0), (54.5, 9, 11)):
    e.line(m, x, m+0.25, y)
# 65 and 87: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((65.75, 0, 0), (65.75, 8, 11), (87.25, 0, 3), (87.25, 8, 8)):
    e.line(m, x, m+0.25, y)
# 90, 91 and 92: sustain the slide releases over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((90.5, 11, 11), (91, 9, 11), (91.5, 8, 8), (92.5, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 705, 30)
