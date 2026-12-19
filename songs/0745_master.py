"""ANiMA MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m8. The four heads converge within reach before the single full
# lift. Keep the four independent curves. At m39.5 the two short
# swipes are the inward answer to the outward pair at m35.5.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(39.5) < n.tick < e.t(40):
        n.flick = 'R' if n.tick < e.t(39.75) else 'L'

# m42-48. Right follows each short guide out and back while the left
# hits the accents. Point the return swipe back along the guide.
# On the last guide of each phrase both hands lift together.
for g in source.longs:
    if g.kind != 'GUIDE' or not e.t(42.875) <= g.tick < e.t(48):
        continue
    x, w = span(*g.points[0][1:3])
    traces = [n for n in source.notes if g.tick < n.tick <= g.last and n.trace]
    if traces[-1].flick == 'U':
        e.cut(g.tick/384, x)
        e.clear(g.tick/384, g.last/384 + .01, ('FLK',))
        e.slide((g.tick/384, x, w), *((n.tick/384, *span(n.cell, n.width), n == traces[-1])
                                        for n in traces), ex=True, air='AIR')
    else:
        middle = x + w/2
        for n in traces:
            x, w = span(n.cell, n.width)
            e.note(n.tick/384, x, ('FLK',)).flick = 'R' if x + w/2 > middle else 'L'
            middle = x + w/2

# m49.75, 75.5 and 84.625. Each fast sweep starts on a trace.
# The alternating tile widths sample a straight guide. Follow it to
# the edge and keep the opposite hand's separate start at 75.75.
for m, k, end in ((49.75, 13, 49.917), (75.5, 13, 75.75), (75.75, 14, 76), (84.625, 14, 84.834)):
    rail = e.long(m, k)
    run = [n for n in source.notes if n.trace and e.t(m) <= n.tick <= e.t(end)
           and (n.tick != e.t(75.75) or (n.cell < 8) == (m == 75.5))]
    rail.ex = True
    rail.points = [(n.tick, *span(n.cell, n.width), n in (run[0], run[-1])) for n in run]
    if m == 75.75:
        # The guide tapers only after reaching the edge. The last trace
        # is five ticks before the guide ends, so finish on that trace.
        rail.points = [(n.tick, 12 * (1-i/18), 4, i % 6 == 0) for i, n in enumerate(run[:-1])] + rail.points[-1:]

# m54-57, 66-68 and 76-77. The guides start on gold taps without
# flicks. Keep contact through each trace. Preserve the opposite
# taps and the two curved returns ending in actual up flicks.
for line in e.c.lines[:]:
    t, x, w = line.points[0][:3]
    last, x2 = line.points[-1][:2]
    e.cut(t/384, x)
    e.cut(last/384, x2)
    if t >= e.t(76):
        pts = [(a, b, c, a in (t, last)) for a, b, c, _, _ in line.points]
        e.c.longs.append(Long('SLD', pts, ex=True, air='AIR'))
    else:
        run = [n for n in source.notes if n.trace and t < n.tick <= last]
        e.slide((t/384, x, w), *((n.tick/384, *span(n.cell, n.width), n.tick == last)
                                  for n in run), ex=True)
    e.c.lines.remove(line)

# m69.5. Both halves of the gold fork start together and separate.
# m70-73. Retain the second up in each fast pair. At 78.5 the centre
# belongs to the left hand, opposite the lift two thirds of a beat later.
for l in e.c.longs:
    if l.tick == e.t(69.5):
        l.ex = True
e.air(78.5, 7)

# m83-84. The left hand repeats ups within the same seven keys.
# Use its two alternating positions on one line. The right chords
# stay entirely outside the plates. Left returns 0.33 s later.
ups = [n for n in source.notes if n.trace and n.flick == 'U' and e.t(83) <= n.tick <= e.t(84)]
e.clear(83, 84.01, ('FLK',))
e.add('CHR', 83, *span(ups[0].cell, ups[0].width))
e.line(83, 1, 84, via=[(n.tick/384, *span(n.cell, n.width), 5) for n in ups[1:-1]])
e.plates(*((n.tick/384, *span(n.cell, n.width), 5) for n in ups[1:]))

# m85. The two gold taps start the unheaded tapering slides.
for key in (2, 13):
    e.cut(85, key)
    e.long(85, key).ex = True
save(e, 745, 33)
