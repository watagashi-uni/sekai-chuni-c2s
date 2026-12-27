"""Iなんです APPEND"""
from song import *
e = start()
def drop(m, *cells):
    """The long notes that start at m, by the cell they start on."""
    for cell in cells: e.c.longs.remove(next(l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1] == cell))
# 17.625, 17.75: two long notes side by side that change places every 8 ticks: an effect, kept.
# 32.125-32.8125: a key every 0.08 s, twelve of them, most away from the notes held at the edges
# (MarbleBlue. 93): those let go before it
for key in (1, 14): l = e.long(31.375, key); l.points[-1] = (e.t(32.0625), *l.points[-1][1:]); l.air = ''
# 41: an I in brackets. Each bracket is two long notes, one hand's: one, as wide as both where they start
drop(41, 3, 13)
for key, cell in ((0, 0), (10, 9)):
    l = e.long(41, key); l.points[0] = (l.tick, cell, 7, True); l.points[-1] = (l.last, cell, 7, True)
# 49.375-53.375: four HOLDs on the same keys either side, that end one after the other, and traces
# across the field: one SLIDE a hand, with a node for each of them
for cell in (0, 12):
    stack = [l for l in e.c.longs if abs(l.tick - e.t(49.375)) <= 2 and l.points[0][1] == cell]
    assert len(stack) == 4
    e.c.longs = [l for l in e.c.longs if not any(l is x for x in stack)]
    e.slide(*((m, cell, 4) for m in (49.375, 49.625, 50.125, 50.25, 50.625, 51.125, 51.25, 51.625, 52.125, 52.25, 52.625, 53.125, 53.375)), ex=True)
# 66: 愛 on a HOLD over the whole field, in broad strokes: by hand, a line each
e.c.crushes = [z for z in e.c.crushes if not e.t(66) <= z.tick < e.t(66.25)]
for line in ([(13.3, .237), (2.7, .211)], [(4, .211), (5.3, .193)], [(8, .211), (9.3, .193)], [(13.3, .211), (12, .193)],
             [(1, .159), (1, .185)], [(1, .185), (15, .185)], [(15, .185), (15, .159)],
             [(4, .151), (2.7, .128)], [(5.3, .161), (5.9, .149), (7.3, .139), (10.7, .128)], [(9.3, .177), (8, .156)], [(12, .151), (14.6, .128)],
             [(8, .115), (1.3, .07)], [(5, .09), (14, .09)], [(13.3, .08), (1.3, .013)], [(5.3, .08), (14.6, .013)]):
    e.draw(*((66 + y, x) for x, y in line), color='BLK')
# 34-38: the hand opposite the HOLD taps at the edge and swipes
# across it in one direction. At 73 the four narrow traces need no tap.
for m in (34.625, 36.625): e.swipe(m, 1, 'R', head='TAP')
for m in (35.625, 38.625): e.swipe(m, 13, 'L', head='TAP')
e.swipe(73, 12, 'L')

# 19: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(19.625, 4, 20)
e.line(19.625, 8, 20, 12)
# 23: both hands rise on the chord. Land the left on the hold and let
# the right finish in the air.
e.line(23.625, 4, 23.875, 0)
e.line(23.625, 8, 23.875)

# 69.875: one hand leaves the left gold hit through all three traces.
# The right hit stays separate.
e.flicks(69 + 29/32, 1/32, 'RRR')
save(e, 304, 34)
