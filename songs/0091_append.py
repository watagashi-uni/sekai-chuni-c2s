"""ドラマツルギー APPEND"""
from song import *
from draft import path
e = start()
pjsk = load_pjsk(sys.argv[1])
# 1-7.875, every half measure: a bell. A wide key, a guide narrowing from it to a three-lane trace
# 0.3 s later, and on from that trace narrowing to a one-lane trace 0.3 s after (then a thin tail).
# No flick anywhere: the finger stays down along the guide. The draft slides from the key to the first
# trace, but takes the second piece (from a trace) for a line in the air, lifting the hand off a plain
# trace onto an ExTAP. One SLIDE instead, on along the guide to the narrow trace, its end (the first
# trace a node). 7.5: the last bell narrows to where the full-width critical flick up is: the SLIDE
# ends under it, and that hand flicks up off it with the other.
assert len(e.c.lines) == 11
for line in list(e.c.lines):
    t, cell, w = line.points[0][:3]
    s = next(l for l in e.c.longs if l.kind == 'SLD' and l.points[-1][:3] == (t, cell, w))
    g = next(g for g in pjsk.longs if g.kind == 'GUIDE' and g.tick == t)
    way = path(Long('SLD', [(*q[:3], True) for q in g.points], ease=g.ease))
    assert way[0][1:3] == (cell, w), (t, way[0])
    tip = way[-1]
    narrow = [n for n in e.c.notes if n.tick == tip[0] and n.kind == 'CHR' and n.width <= 3]
    assert len(narrow) == (0 if tip[0] == e.t(7.875) else 1) and all(n.cell == tip[1] for n in narrow), (t, narrow)
    for n in narrow: e.c.notes.remove(n)
    s.points += way[1:]
    e.c.lines.remove(line)
# 39, 47: a critical key swept on over two critical traces 1/64 apart: the FLKs point the way it goes.
for m, key in ((39.0156, 4), (39.0312, 6)): e.note(m, key).flick = 'R'
for m, key in ((47.0156, 10), (47.0312, 8)): e.note(m, key).flick = 'L'
# 52.375-52.625: a ring of two slides from a critical key, out to both sides and back, between the two
# outer slides that cross; where the ring closes PJSK has a critical trace flicked up, with the outer
# ends flicked up beside it. Both hands lift there: the trace's flick is an AIR on the ring's end, not
# a FLK rubbed on it at the same moment.
e.cut(52.625, 7)
e.long(52.625, 7, end=True).air = 'AIR'
# 33.0625, 33.5625: two slides from the edge keys of a struck triple cross and close in on a critical
# trace; 54.5-55: six slides criss-cross over the whole width under full-width critical traces;
# 55.375-57.25: five slides start a step apart and each widens to the left edge. All PJSK's own, as it
# draws them: each hand holds what is in its half.
# 33-34: the wide critical traces mark the two converging tips.
# Both tips already reach the trace. Only the opposite tap is struck.
for m, key in ((33.375, 3), (33.875, 11), (34.375, 5), (34.875, 8)):
    e.cut(m, key)

# 9: keep the right hand up from the slide release to the next tap
# while the left takes the two taps.
e.line(9, 8, 9.25, 8)
# 11: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(11, 0, 11.25, 3)
# 25: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(25, 8, 25.1875, 8)
# 42: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(42.6875, 0, 42.875, 3)
save(e, 91, 30)
