"""プロトディスコ APPEND"""
from song import *
from draft import AIRS, span
e = start()
# 3.125-3.5: three taps, each with a guide that stays over it and a trace at its end: they are
# held for 1/8, one hand after the other
for m, cell in ((3.125, 11), (3.25, 7), (3.375, 2)):
    if not any(l.tick == e.t(m) for l in e.c.longs):   # (the draft's own where it has one)
        n = e.note(m, cell + 1); e.c.notes.remove(n); e.hold(m, m + .125, n.cell, n.width)
for m, key in ((3.25, 12), (3.375, 8)): e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(m) and n.cell <= key < n.cell + n.width and n.kind == 'FLK')]
# 24.708, 25.708, 28.708: a hold of 1/24 and a trace of the same keys on its end: one touch, not two
for m, cell, crit in ((24.75, 7, False), (25.75, 5, False), (28.75, 11, True)):
    for t in (m, m - 1/24): e.cut(t, cell + 1)
    e.hold(m - 1/24, m, cell, 4, ex=crit)
# 32-34, 48-50: a slide that ends on a critical trace of the same keys: that is its end
for m in (32.625, 33.625, 34.625, 48.625, 49.625, 50.625): e.cut(m, 1)
# 44-72: traces flicked on a part of a broad tap, 63 of them: the tap, and the hand that has this
# part goes up from it. A tap of one hand's width is one note; a broader one is cut there: the part
# with the AIR, and what is left beside it for the other hand. Ends of slides in it stay free.
# (MIDDLE: three of them 1/8 apart go across the field. The hands take the first and the last.)
MIDDLE = {51.25, 52.25, 53.25}
pjsk = load_pjsk(sys.argv[1])
for tap in [n for n in pjsk.notes if not n.trace]:
    up = sorted((n for n in pjsk.notes if n.trace and n.flick and n.tick == tap.tick and min(n.cell + n.width, tap.cell + tap.width) - max(n.cell, tap.cell) >= .6 * n.width), key=lambda n: n.cell)
    if not up: continue
    m, (left, w) = tap.tick / 384, span(tap.cell, tap.width)
    right = left + w
    e.c.notes = [n for n in e.c.notes if n.tick != tap.tick or n.cell + n.width / 2 < left or n.cell + n.width / 2 > right or n.air]
    end = next((l for l in e.c.longs if l.last == tap.tick and l.points[-1][1:3] == span(up[0].cell, up[0].width)), None)
    if end: end.air = AIRS[up[0].flick]; a = sum(end.points[-1][1:3]); e.add('TAP', m, a, right - a); continue   # the slide's hand
    for l in e.c.longs:   # the other hand is there
        for q in (l.points[0], l.points[-1]):
            if abs(q[0] - tap.tick) <= 2:
                if q[1] <= left < sum(q[1:3]) < right: left = sum(q[1:3])
                elif left < q[1] < right <= sum(q[1:3]): right = q[1]
    kind, air = 'CHR' if up[0].crit else 'TAP', '' if m in MIDDLE else AIRS[up[0].flick]
    if right - left <= 8: e.add(kind, m, left, right - left, air); continue
    if len(up) == 2: e.add(kind, m, left, 8 - left, air); e.add(kind, m, 8, right - 8, AIRS[up[1].flick]); continue
    a, w = span(up[0].cell, up[0].width); b = a + w
    if a - left < 3: a = left
    if right - b < 3: b = right
    e.add(kind, m, a, b - a, air)
    if a > left: e.add('TAP', m, left, a - left)
    if right > b: e.add('TAP', m, b, right - b)
# 71.5: the flicked part (5-11) and what is left of the broad tap on either side of it, 2 keys each
e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(71.5) and 3 <= n.cell < 13)]
e.add('CHR', 71.5, 5, 6, 'AIR'); e.add('TAP', 71.5, 3, 2); e.add('TAP', 71.5, 11, 2)
# 72: the same on the head of a slide that is as broad as the field for a moment, like 7 the other way round
l = e.long(72, 8); l.points = [(l.tick, 6, 5, True)] + [q for q in l.points[1:] if q[0] > l.tick + 4]
e.cut(72, 1); e.add('CHR', 72, 0, 6, 'AIR'); e.add('TAP', 72, 11, 5)
# 60.25, 61.25: two held notes whose edges shake: an effect, kept as PJSK draws it.

# 16 and 18: carry the left-hand flicks to the next holds while the
# right hand takes the offbeats.
for m in (16.25, 18.25):
    e.line(m, 0, m+0.25, 4)
# 44: sustain the central flick over the rest and land on the tap.
e.line(44, 0, 44.25, 0)
save(e, 561, 34)
