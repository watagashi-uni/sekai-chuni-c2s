"""マンハッタン MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])


def traces(a, b):
    return [n for n in source.notes if n.trace and e.t(a) < n.tick <= e.t(b)]


# m0-1.75. Keep the separate centre pulses. The guides flicker
# around them without a lift. Both hands briefly shake at the
# edges, then the pulses resume on the ground in the middle.
# m34-35 and 74. Carry all the jumps through the scroll changes,
# including the final unjudged one after the last two-key hit.
e.c.lines.clear()
e.clear(.875, 1.01)
for g in source.longs:
    if g.kind != 'GUIDE':
        continue
    if g.tick == e.t(.75):
        pts = [(t, *span(x, w), t in (e.t(.875), e.t(1))) for t, x, w, _ in g.points[1:]]
        e.c.longs.append(Long('SLD', pts, ex=True))
        e.draw((.75, 8), (.875, pts[0][1] + pts[0][2]/2), color='YEL')
    elif g.tick in (0, e.t(1), e.t(74)):
        e.c.crushes.extend(trail(g))
e.c.crushes = [q for q in e.c.crushes if not e.t(34) <= q.tick < e.t(36)]
for g in source.longs:
    if g.kind == 'GUIDE' and e.t(34) <= g.tick < e.t(36):
        e.c.crushes.extend(trail(g, color='BLK'))

# m34-36: every pulse between the two pairs of curves is a
# stationary trace. Both hands stay down through the jumps.
# Keep the zigzags in the guides as line art and use the
# original pulse times for the slide nodes.
e.clear(34.125, 35.75)
e.c.longs[:] = [l for l in e.c.longs if not e.t(34.125) < l.tick < e.t(35.75)]
for key, x in ((4, 0), (10, 8)):
    l = e.long(34, key)
    tip = e.long(35.75, x)
    for n in traces(34.125, 35.75):
        if span(n.cell, n.width) == (x, 8):
            # Show only the outside beats of the six 48ths
            # so the flashing guide between them stays legible.
            show = not e.t(35.5) < n.tick < e.t(35.625)
            l.points.append((n.tick, x, 8, show))
    l.points.extend(tip.points)
    l.air = tip.air
    e.c.longs.remove(tip)
e.long(1.75, 7).ex = True

# m6-9 and 25. Point each pair of close swipes along the little
# step between its two traces. The left rub at 25.875 finishes
# with a wide up, not another rub in the other direction.
for a, b in ((6, 10), (25, 25.875)):
    group = [n for n in e.c.notes if e.t(a) <= n.tick < e.t(b) and n.kind == 'FLK']
    for first, second in zip(group[::2], group[1::2]):
        if second.tick - first.tick == 4:
            first.flick = second.flick = 'R' if second.cell > first.cell else 'L'
for n in e.c.notes:
    if e.t(25.875) <= n.tick < e.t(26) and n.kind == 'FLK':
        n.flick = 'L' if n.cell == 3 else 'R'
n = e.note(26, 7)
n.kind, n.flick, n.air = 'CHR', '', 'AIR'

# m20, 52-55. Unjudged pulses and sawteeth beside the wide
# accents have no heads of their own. Draw their outlines. The
# two real shaking slides at 53.208 and 53.625 keep all the taps
# above them. Restore the separate gold head at 55.75, which was
# swallowed by the decorative taper preceding it. Compare's early release at 53
# is the unjudged sawtooth, now drawn as a trail.
for l in e.c.longs[:]:
    if l.tick in {e.t(m) for m in (20.25, 52, 52.25, 52.5, 52.75, 53, 54.25, 55.5)}:
        e.c.longs.remove(l)
for g in source.longs:
    if g.kind != 'GUIDE' and not g.head and not g.end and g.tick <= e.t(55.625):
        e.c.crushes.extend(trail(g))
e.long(55.75, 8).ex = True

# m56-59. Each sweep leads straight off a hold or a moving
# slide. Keep every step even when it crosses the other hand.
# The fresh heads 8 ticks after each sweep are gold. The second
# sweep ends in a right flick instead of another slide head.
e.drop(58 + 296/384, 10)
for m, key, end in ((56.875, 2, 57), (57.375, 1, 57.5), (57.875, 1, 58), (58.75, 13, 58.875)):
    l = e.long(m, key, end=True)
    l.kind = 'SLD'
    ns = traces(m, end)
    e.clear(m, end + 1/384, ('FLK',))
    l.points.extend((n.tick, *span(n.cell, n.width), n == ns[-1]) for n in ns)
    if end == 57.5:
        l.air = 'AUR'
    else:
        e.long(end, l.points[-1][1]).ex = True
e.note(59 + 248/384, 8).flick = 'L'
e.note(59 + 344/384, 7).flick = 'R'

# m60-63. All eighteen critical taps start the matching headless
# curves. Keep the opposite taps and the three swipes off the tails.
for l in e.c.longs:
    if e.t(60) <= l.tick <= e.t(63.5):
        e.cut(l.tick/384, l.points[0][1])
        l.ex = True

# m68-71. Each side flick fans out over two more flick traces
# in just 36 ms. Follow both steps and lift once on the outside.
# Keep the taps on the other side of the accents.
for i in range(14):
    m = 68.125 + i/4
    tap = next(n for n in e.c.notes if n.tick == e.t(m) and n.air)
    ns = traces(m, m + 8/384)
    e.c.notes.remove(tap)
    e.clear(m, m + .03, ('FLK',))
    e.slide((m, tap.cell, tap.width),
            *((n.tick/384, *span(n.cell, n.width), n == ns[-1]) for n in ns),
            ex=tap.kind == 'CHR', air=tap.air)

# 23: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(23.875, 3, 24.125, 5)
# 28: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(28.875, 0, 29.25, 0)
# 39: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(39.75, 11, 39+23/24, 11)
# 56: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(56.5, 0, 56.75, 0)
# 71: open out from the paired slide releases to the next chord.
e.line(71.75, 3, 72, 1)
e.line(71.75, 9, 72, 12)

# 43.375: left takes the new broad taper off the right tip.
# Leave the right hand clear for the next two-key tap.
e.handoff(43.375, 0, 13)

# 59: the brush just before the bar line crosses the middle of the
# next strike. Leave the beat before 60 distinct.
e.kind(59 + 23/24, 5, 'CHR')
save(e, 590, 32)
