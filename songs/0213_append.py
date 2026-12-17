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
save(e, 213, 27)
