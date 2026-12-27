"""とうほう☆ワンダーランド APPEND"""
from song import *
e = start()
# 7: two hits at the edges and, 8 ticks later, two long notes in the middle that the hands are swept
# into over traces: one SLIDE a hand, from the hit in to the middle and back out to its own side
for key, way in ((0, -1), (11, 1)):
    l = next(l for l in e.c.longs if e.t(7) < l.tick < e.t(7.03) and (l.at(e.t(7.5))[0] - 6) * way > 0)
    e.cut(7, key)
    l.points = [(e.t(7), key, 5, True), (e.t(7)+8, 6, 5, True)] + [q for q in l.points[1:] if q[0] > e.t(7)+16]
    l.ex = True
# 45: the scroll stops on a word, made of long notes nobody judges a tick or two long. Not drawn: a row is
# one tick there, at 16 times the speed, and a ribbon across is never less than a tick, so it would lean
# 56: eighths that only narrow in their last tick, for the look: an effect, kept.
# 87: critical traces a lane or two apart along a guide from the hit: the hand stays down and goes
# with them, a narrow SLIDE, no AIR line (nothing is flicked)
e.c.lines = []; e.cut(87, 5); e.cut(87.75, 8)
e.slide((87, 4, 4), (87.125, 7, 3, False), (87.25, 7, 3), (87.3125, 8, 3), (87.375, 7, 3), (87.4375, 5, 3), (87.5, 7, 3), (87.625, 7, 3), (87.75, 7, 3), ex=True)

# 1 and 2: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((1, 0, 3), (2, 11, 8)):
    e.line(m, x, m+0.25, y)
# 3: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(3, 11, 3.5, 11)
# 22 and 23: alternate the hold releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((22.25, 11, 8), (22.75, 3, 0), (23.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 33: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(33.5, 0, 34, 0)

# 50, 54 and 58: the five-key edge stroke is repeated on the next
# chord. Keep those repeats in gold and the last outward lift intact.
for m, x in ((50.625, 11), (54.625, 0), (58.625, 0)): e.kind(m, x, 'CHR')
save(e, 623, 32)
