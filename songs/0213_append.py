"""ヴァンパイア APPEND"""
from song import *
from draft import drawing
e = start()
# 8.5-9: the five little hearts in the gap are already yellow
# trails. Keep their timing and the chords on either side.
# 78.75-79.75: two five-stroke stars follow each pair of taps.
# None of the forty strokes has a judged head or end. The draft
# keeps only the long diagonals as playable slides. Restore the
# whole stars in yellow and leave just the alternating tap pairs.
stars = [l for l in load_pjsk(sys.argv[1]).longs if l.kind != 'GUIDE'
         and e.t(78.75) < l.tick < e.t(79.75)]
assert len(stars) == 40 and all(not l.head and not l.end for l in stars)
extra = [l for l in e.c.longs if e.t(78.75) < l.tick < e.t(79.75)]
assert len(extra) == 16
for l in extra:
    e.c.longs.remove(l)
e.c.crushes.extend(drawing(stars, color='YEL'))

# 26: carry the right flick inwards to the next tap.
e.line(26.625, 12, 26.875, 8)
# 33, 39 and 69: keep both hands up from the hold releases to the next
# pair of hits.
for m, x, y in ((33, 4, 0), (33, 8, 12), (39.6875, 4, 4), (39.6875, 8, 8), (69.6875, 0, 0),
                (69.6875, 12, 12)):
    e.line(m, x, m+0.1875, y)
# 40 and 70: hold both hold releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((40.6875, 0, 0), (40.6875, 12, None), (70.6875, 4, None), (70.6875, 8, 12)):
    e.line(m, x, m+0.1875, y)
# 52 and 82: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((52.5, 0, 4), (52.5, 12, None), (82.5, 0, None), (82.5, 12, 8)):
    e.line(m, x, m+0.25, y)
save(e, 213, 27)
