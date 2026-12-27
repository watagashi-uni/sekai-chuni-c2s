"""生命性シンドロウム MASTER"""
from song import *
from draft import span, path
e = start()
source = load_pjsk(sys.argv[1])
# 12.75-13.25 and 66.25-66.75: two successive rightward sweeps
# and their mirrors. Each starts with a tap, no lift. Keep all the
# traces 67 ms apart as strokes, with the next pickup on the far side.
e.c.lines.clear()
for m, side in ((12.75, 'R'), (13, 'R'), (66.25, 'L'), (66.5, 'L')):
    e.kind(m, 1 if side == 'R' else 13, 'TAP')
    e.cut(m + .25, 13 if side == 'R' else 1)
    for n in source.notes:
        if n.trace and e.t(m) < n.tick <= e.t(m + .25):
            e.add('FLK', n.tick / 384, *span(n.cell, n.width), flick=side)

# 29.75-30.25: both hands alternate through the two groups of
# sixteenths. Lift at the end on the full accent.
for m in (29.75, 30): e.air(m, 1, '')
# 31-36: the headless links already join their neighbours. Keep
# every curve and the separate attacks between the pairs.
# 37-38: each short sweep starts on a gold tap beside its partner.
for m, k, way in ((37.25, 7, 'L'), (37.5, 8, 'R'), (38.25, 14, 'L')):
    e.swipe(m, k, way, head='CHR')

# 43.25 and 43.375 need the right hand twice in 133 ms. Keep the
# second lift. At 58.75 the left can lift before the right at 58.875.
e.air(58.75, 6)
# 51-52: the two traces from the outside tap move inwards.
for m, side in ((51.75, 'L'), (52, 'R'), (52.25, 'L')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m + 1/32) and n.kind == 'FLK': n.flick = side

# 73.875: take the two centre lifts with alternating hands. At 74
# the triples repeat on one side and lift on the last strike.
# 80.75: the right can join the left lift, then stay grounded on
# 80.9375 until it rises again at 81.125, 400 ms after the pair.
e.air(80.75, 12)
# 95: four inward traces just three ticks apart. A single motion
# from the gold tap on that side. Keep the opposite tap each time.
for m, k in ((95.25, 1), (95.5, 13), (95.75, 1)):

    e.clear(m, m + .04, ('FLK',))
    for n in source.notes:
        if n.trace and e.t(m) < n.tick <= e.t(m)+12:
            e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='R' if k == 1 else 'L')
# 109-112: true taps over the alternating short strips at the tempo
# changes. Each strip keeps its own head, width and release.
# 114.5: a real full tap and two headless, tailless flashes through
# the scroll jump. Draw both into the existing outlines at 120.75.
# No fresh holds or midair actions after the last tap.
for l in source.longs:
    if l.kind == 'SLD' and e.t(114.5) <= l.tick <= e.t(114.5) + 1:
        e.drop(114.5, 8)
        for side in (0, 1):
            e.draw(*((t / 384, x + .5 + side * (w - 1)) for t, x, w, _ in path(l)))

# 28, 29, 45 and 88: alternate the flicks, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((28.75, 0, 3), (29, 11, 8), (29.25, 0, 3), (45.25, 11, 11), (88.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 48, 60, 92 and 103: bring each raised hand back on its next tap after
# the gap.
for m, x, y in ((48.75, 11, 12), (60.25, 11, 9), (92.25, 0, 0), (103.75, 0, 3)):
    e.line(m, x, m+0.25, y)
# 73: alternate the flicks over the rests, starting on the left.
for m, x, y in ((73.4375, 0, 4), (73.9375, 4, 8)):
    e.line(m, x, m+0.3125, y)
# 75: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(75.875, 1, 76.375, 1)
# 79: carry the left slide release straight up to the next slide.
e.line(79, 1, 79.25, 1)

# 51-52: the final key of the inward flick leads straight into the
# next pickup. At 71.5 the stroke meets the outer edge of the tap in
# the same way.
for m, x in ((51.875, 4), (52.125, 8), (71.5, 0)): e.kind(m, x, 'CHR')
save(e, 543, 33)
