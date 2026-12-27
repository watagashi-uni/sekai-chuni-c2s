"""カナデトモスソラ APPEND"""
from song import *
e = start()
# 28-29: catch the middle head with a second finger on the first hand,
# leaving the other hand for the outside. The wide chords at 52 take
# two fingers per side. Keep each short hold over the long one at 64-68.

# 71: the zero-length holds give the two staircases their starts. The
# slide heads already play them, so remove the two duplicate taps.
for x in (1, 14):
    e.cut(71, x)

# 71.63-72.38: four pairs of gold flashes close the gap between the
# held strips. Follow their edges at the original ticks. End each trail
# before the jump in scroll speed, even the final zero-length glint.
flashes = [l for l in load_pjsk(sys.argv[1]).longs if l.tick > e.t(71)]
assert len(flashes) == 8
for l in flashes:
    if l.tick == l.last:
        x = l.points[0][1] + l.points[0][2] / 2
        e.draw(((l.tick - 1)/384, x), (l.tick/384, x), color='YEL')
        continue
    frames = {}
    for t, x, w, _ in l.points:
        if t not in frames or w > frames[t][1]:
            frames[t] = x, w
    for side in ((0, 1) if max(w for x, w in frames.values()) > 2 else (.5,)):
        e.draw(*((t/384, x + side*w) for t, (x, w) in frames.items()), color='YEL')

# 38: sustain the central slide release over the rest and land on the
# tap.
e.line(38, 7, 38.5, 7)
# 46: sustain the central slide release over the rest and land on the
# hold.
e.line(46, 7, 46.25, 5)
save(e, 149, 24)
