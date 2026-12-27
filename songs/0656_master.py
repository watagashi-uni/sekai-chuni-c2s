"""ブラッドドール MASTER"""
from song import *
from draft import span, trail
e = start()
e.c.lines.clear()

# 8, 12: let the single up flicks span the rests. The two unjudged
# crossing guides at 11.5 surround the hold without requiring two swipes.
for a, k in ((8.5, 2), (12.5, 13)):
    e.kind(a, k, 'CHR')
    e.line(a, k, a + .5, k)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(11.5): e.c.crushes.extend(trail(g))

# 14.5-15: the two fans are actual repeated up flicks. Carry each hand
# up once and follow the changing widths with four original pulses.
for a, k, edge in ((14.5, 13, 12), (14.75, 1, 0)):
    e.kind(a, k, 'CHR')
    e.clear(a, a + .26, ('FLK',), (7, 16) if edge else (0, 7))
    pulses = [(n.tick/384, *span(n.cell, n.width), 5) for n in e.source.notes
              if e.t(a) < n.tick <= e.t(a + .25) and n.trace and n.flick == 'U']
    e.line(a, k, a + .25, via=pulses[:-1])
    e.plates(*pulses)

# 20, 60, 65: the hand releasing the short strip can lift with the
# tap. At 65.375 the other hand takes the following right flick.
e.long(20.875, 5, end=True).air = 'AIR'
e.long(60.125, 7, end=True).air = 'AIR'
e.air(65.375, 5, 'AUL')

# 21-27: both hands follow ground guides. One zigzags on the beat
# through each set of gold traces. Its partner lifts from shorter real
# strokes on the other side. Keep all the independent attacks between.
e.clear(21, 27)
e.cut(27, 5)
for a, x, dx, n in ((21, 13, -4, 8), (23, 0, 4, 8),
                     (25, 9, 4, 4), (26, 4, -4, 4)):
    e.glide(3, *((a + i/4, x + dx*(i % 2)) for i in range(n + 1)),
            ex=True, air='AIR' if a in (23, 25) else '')
for a, x, y in ((21.5, 0, 4), (22.5, 4, 0), (25.5, 0, 4), (26.5, 8, 12)):
    e.glide(4, (a, x), (a + .25, y), air='AIR')
e.glide(4, (23.5, 12), (23.75, 8), (24, 12), air='AIR')
for a, x in ((21, 0), (21.25, 4), (22, 4), (22.25, 0), (25.25, 4), (26.25, 12)):
    e.add('TAP', a, x, 4, air='AIR')
e.add('TAP', 23.25, 8, 4)
for a, x in ((24 + 1/6, 11), (24 + 1/3, 9), (24.5, 8)):
    e.add('TAP', a, x, 16 - x, air='AIR')

# 29, 33, 58, 62: these four sweeps go inwards from the outer tap.
for a, d in ((29.25, 'L'), (33.25, 'R'), (58.25, 'R'), (62.25, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and n.tick == e.t(a) + 6: n.flick = d

# 45-48: each short hold and central strike feed two parallel swipes.
# The tiny gold traces at the first two ends are not independent taps.
# Keep every short hold, and point both hands in the same direction.
for a, d in ((45.125, 'L'), (45.5, 'R'), (45.875, 'L'), (46.25, 'R'),
             (47.125, 'R'), (47.5, 'L'), (47.875, 'R'), (48.25, 'L')):
    for n in e.c.notes:
        if e.t(a) < n.tick <= e.t(a) + 6:
            n.kind, n.flick = 'FLK', d

# 45.125 and 45.5: the first narrow trace is still under the hand on
# the tip. Use the second one to score the exit as a single flick.
e.cut(45.125 + 1/128, 13)
e.cut(45.5 + 1/128, 2)

# 48.5: the next pair travels only four keys in 200 ms and finishes
# beside the trill. Move from the real taps without rubbing into it.
e.clear(48.5, 48.751, ('FLK',))
for a, x, d in ((48.5, 0, 2), (48.625, 12, -2)):
    e.cut(a, x)
    e.glide(4, (a, x), (a + .0625, x+d), (a + .125, x+2*d))
e.kind(48.8125, 9, 'CHR')

# 55: the three gold pickups start short out-and-back ground strokes.
# Leave the first and last independent right accents alone.
for a, x, turn in ((55, 0, 4), (55.25, 11, 7), (55.5, 5, 1)):
    e.cut(a, x)
    if a != 55.25: e.cut(a + .25, x)
    e.glide(5, (a, x), (a + .125, turn), (a + .25, x), ex=True)

# 56: preserve the first silent flash in the speed jump as well.
e.c.crushes.extend(trail(next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(56))))

# 70-71: two quick guides run left, into and out of the vibrating
# centre strip. Its visible steps already catch the inner contacts.
e.note(70.4375, 11).flick = 'L'
# 72.5: the final tap leaves a silent curve towards the centre hold.
e.c.crushes.extend(trail(next(g for g in e.source.longs if g.tick == e.t(72.5))))

# 21-26: sustain the flicks over the long notes on the other side. Land
# on the next slide for that hand.
for m, x, y in ((21.25, 4, 0), (22.25, 0, 4), (25.25, 4, 0), (26.25, 12, 8)):
    e.line(m, x, m+0.25, y)
# 22 and 25: carry the left-hand slide releases to the next slides
# while the right hand takes the long notes.
for m, x in ((22.75, 0), (25.75, 4)):
    e.line(m, x, m+0.25, x)
# 24: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(24.5, 8, 25, 9)
# 34 and 43: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m in (34.375, 43.6875):
    e.line(m, 8, m+0.1875, 8)
save(e, 656, 30)
