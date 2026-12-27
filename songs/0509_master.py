"""ライアーダンサー MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m9, 62, 66, 68, 72 and 78-83: opposite hands alternate
# on the wide flicks and the slide releases. Keep both short
# scattered flicks after each lift in m62.
for m, x, direction in ((9.625, 7, 'R'), (62.625, 8, 'R'),
                        (68.5, 7, 'L'), (72.5, 7, 'L'),
                        (78.75, 7, 'R'), (78.875, 7, 'L')):
    e.air(m, x, 'AU' + direction)
for m, direction in ((66.625, 'R'), (78.625, 'L'), (83.625, 'R')):
    e.long(m, 8, end=True).air = 'AU' + direction

# m16: swipes reach the short holds within 22 ms.
# m19: the gold tap itself starts the right arm.
for m, x in ((16.53125, 1), (16.71875, 12), (16.90625, 1)):
    e.long(m, x).ex = True
e.cut(19.5, 9)
e.long(19.5, 9).ex = True

# m29: the three traces in each 33 ms swipe start on a tap.
# Follow every step outwards, leaving the other hand's ups alone.

for m, way in ((29.25, 'L'), (29.5, 'R'), (29.75, 'L')):
    e.clear(m, m+.03, ('FLK',))
    for n in source.notes:
        if n.trace and e.t(m) < n.tick <= e.t(m)+9:
            e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way)
# m34: one gold tap spreads into two trace guides without
# any up flick. Both fingers stay down through the split.
e.c.lines.clear()
e.clear(34, 34.26)
for x, mid, end in ((4, 3, 0), (8, 9, 13)):
    e.slide((34, 7, 2), (34 + 2/384, x, 4, False),
            (34 + 4/384, mid, 4, False), (34.25, end, 3), ex=True)

# m38-39: both swipes head inwards. m39.875 and 63.875:
# the circle and the split have just one actual strike each.
# Keep both curves, with the extra branch on a shared gold head.
e.note(38 + 33/64, 4).flick = 'R'
for d in (1, 2):
    e.note(39 + d/64, 9 if d == 1 else 7).flick = 'L'
e.cut(63.875, 8)
for l in e.c.longs:
    if (l.tick == e.t(39.875) and l.points[1][1] > 5 or
            l.tick == e.t(63.875) and l.points[-1][1] == 0):
        l.ex = True

# m57: two rows of tiny unjudged lettering on the held pair
# during the 8x flash. Keep even the flat bars within the ten
# ticks before the jump, using the original order and spacing.
lower = [
    [(0, 3), (3, 3)], [(1.5, 4), (1.5, 3), (1, 1), (.1, 0)], [(1.5, 3), (2, 1), (2.9, 0)],
    [(3.1, 0), (3.5, 2), (3.5, 3), (6.8, 3)], [(3.5, 2), (4.6, 2), (4.3, 1)],
    [(5, 4), (5.6, 1), (6.6, 0), (6.8, 1)], [(4.7, 0), (6.4, 2)], [(6, 4), (6.5, 3)],
    [(7.1, 3), (9.5, 3)], [(8.3, 3), (8.3, 1)], [(7.1, 1), (9.3, 1)],
    [(9.4, 3), (11.6, 3), (11.5, 0), (11, 0)], [(10.6, 4), (10.2, 1), (9.4, 0)]]
upper = [
    [(.5, 0), (.5, 4)], [(.5, 3), (2.6, 1)], [(1.6, 4), (2.1, 3)], [(2.5, 4), (3, 3)],
    [(3.5, 2), (3.8, 1)], [(4.4, 2), (4.6, 1)], [(5.6, 2), (5, 1), (3.7, 0)],
    [(6.3, 3), (8.6, 3)], [(6.1, 2), (8.9, 2)], [(7.2, 4), (7.8, 0)],
    [(9.5, 4), (9.5, 2)], [(11.4, 4), (11.4, 2), (11, 1), (10, 0)]]
for off, strokes in ((-10, lower), (-5, upper)):
    for stroke in strokes:
        e.draw(*((58 + (off+y)/384, x*4/3) for x, y in stroke), color='BLK')

# m65-66: the wide accents across the centre really are on
# the slide. m70: both hands swipe the same way on each beat.
# Give the arriving shaking slide a gold head under that swipe.
for i in range(4):
    m = 70 + i/4
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m)+12 and n.kind == 'FLK':
            n.flick = 'LR'[i % 2]
    e.long(m + 1/32, 8 if i % 2 == 0 else 6).ex = True

# m67-68 and 71-72: the two parallel four-trace swipes run
# from the flicks to the edges in 88 ms. Lift at their tips
# instead of dropping straight back onto two fresh heads.
# The first left sweep in m71 comes off the last shaking tail.
for bar in (67, 71):
    e.clear(bar, bar + 1.4)
    e.c.longs = [l for l in e.c.longs if not e.t(bar) <= l.tick < e.t(bar + 1.4)]
    for i in range(6):
        a = e.t(bar) + i*96
        paths = [[], []]
        for t in range(a, a+25, 6):
            row = sorted(span(n.cell, n.width) for n in source.notes if n.tick == t)
            if bar == 71 and t == e.t(71):
                row.insert(0, (5, 6))
            for hand, (x, w) in enumerate(row):
                paths[hand].append((t, x, w, t == a or t == a+24))
        for hand, pts in enumerate(paths):
            direction = 'AU' + 'LR'[i % 2]
            if bar == 71 and i == 0 and hand == 0:
                l = e.long(70.78125, 6)
                l.points.extend(pts[1:])
                l.air = direction
            else:
                e.c.longs.append(Long('SLD', pts, ex=True, air=direction))

# m4 and 50: the four short blocks each have trace starts
# and trace ends. Keep a single contact through all four,
# showing the colour changes as flat bars on the held slide.
# m53.5: the trace head widens the left strip without a tap.
for m in (4, 50):
    l = e.long(m+.5, 7, end=True)
    for i in range(4):
        part = e.long(m+.5+i/16, 7)
        t, x, w, _ = part.points[0]
        e.draw((t/384, x+.5), (t/384, x+w-.5), color='BLK')
        l.points.append(part.points[-1])
        e.c.longs.remove(part)
    if m == 50:
        l.points[-1] = (l.last-1, 4, 8, False)
        tail = e.long(50.75, 7)
        l.points.extend(tail.points)
        e.c.longs.remove(tail)
left = e.long(53, 1)
left.points[-1] = (e.t(53.5)-1, 0, 3, False)
tail = e.long(53.5, 1)
left.points.extend(tail.points)
left.air = tail.air
e.c.longs.remove(tail)

# m4.75 and 74.75: a string of alternating wide and narrow
# traces connects to a full-width trace head. Keep every
# wobble and the real lift without a new hit during the warp.
for m in (4, 74):
    stem = e.long(m+.75, 8, end=True)
    run = e.long(m+49/64, 7)
    tip = e.long(m+1, 6)
    stem.points.extend(run.points + tip.points)
    stem.air = tip.air
    e.c.longs.remove(run)
    e.c.longs.remove(tip)

# 6, 7 and 48: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((6.75, 0, 0), (7.25, 11, 11), (7.75, 0, 4), (48.625, 0, 4)):
    e.line(m, x, m+0.25, y)
# 32: hold both flicks up to the next chord.
e.line(32, 0, 32.25, 0)
e.line(32, 8, 32.25, 8)
# 43 and 44: carry the left-hand flicks to the next holds while the
# right hand takes the ground notes.
for m in (43, 44):
    e.line(m, 0, m+0.25, 0)
# 69: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((69, 8, 11), (69.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 73: alternate the flicks over the rests, starting on the left.
for m, x, y in ((73.5, 0, 0), (73.6875, 9, 8)):
    e.line(m, x, m+0.1875, y)

# 17: bring the left hold and the right tap together over the broad
# trace. Each feeds its own half of the opening fan. Keep both
# outward flicks and the earlier rubs.
left, right = sorted((l for l in e.c.longs if l.tick == e.t(17)+6),
                     key=lambda l: l.points[-1][1])
tip = e.long(17, 0, end=True)
e.c.longs.remove(tip)
e.cut(17, 12)
left.points[:0] = tip.points + [(e.t(17)+3, 3, 5, True)]
left.ex = tip.ex
right.points[:0] = [(e.t(17), 11, 5, True), (e.t(17)+3, 8, 5, True)]
right.ex = False
save(e, 509, 31)
