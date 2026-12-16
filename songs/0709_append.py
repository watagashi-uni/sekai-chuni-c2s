"""初音ミクの消失−劇場版− APPEND"""
from song import *
e = start()


def at(m, m2):
    """The long note that starts at m and ends at m2."""
    return next(l for l in e.c.longs if l.tick == e.t(m) and l.last == e.t(m2))


# 4.625: the stair runs over the middle slide, which has held keys 8-9 all along: the hand that takes over
# strikes keys that are down already.
e.kind(4.625, 9, 'CHR')
# 9-12: slides that shake from side to side every 1/64, an effect: held still where they start and end.
# The left hand holds the middle one and plays the keys beside it, the right hand the other side.
e.drop(9, 5); e.hold(9, 11, 4, 4, air='AIR')
e.drop(11, 9); e.hold(11, 11.5, 8, 4)
e.drop(11.5, 13); e.hold(11.5, 12, 12, 4, air='AIR')
# 25-25.5: three slides, the edges and the middle: one hand spreads over the left edge and the middle one
# (0-3 and 6-11, PJSK's own), the other has the right edge. Kept as they are.
# 35-37.5: a full-width tap that opens into two full-width slides without heads, and two more at 36 and 37
# on full-width traces; each shrinks to one edge and swells back, with a jitter of a few ticks. A hand a
# side: each slide keeps to its half, the jitter goes, and the tap at 35 is the two heads.
e.cut(35, 8)
for (m, m2), points in {(35, 36.5): ((35, 8, 8), (35.25, 12, 4), (36, 8, 8), (36.25, 12, 4), (36.5, 7, 8)),
                        (35, 35.5): ((35, 0, 8), (35.25, 0, 4), (35.5, 1, 8)),
                        (36, 37.5): ((36, 0, 8), (36.25, 0, 4), (37, 0, 8), (37.25, 0, 4), (37.5, 1, 5)),
                        (37, 37.5): ((37, 8, 8), (37.25, 12, 4), (37.5, 10, 5))}.items():
    l = at(m, m2); n = len(points)
    l.points = [(e.t(q), c, w, i in (0, n - 1)) for i, (q, c, w) in enumerate(points)]
# 39-41.75: slides that hold still between their nodes but twitch over the whole field for a tick or two
# now and then: the way they go and their nodes, without the twitches.
for m in (39, 39.875, 41):
    l = e.long(m, 9 if m != 39.875 else 5)
    l.points = [q for q in l.points if q[3] or q[0] == e.t(m + 1/16)]
# 49: a slide that shakes by a key every 1/64: straight. 49.25: two slides that swap places every few
# ticks, an effect: two holds side by side, a hand each; the critical trace at 49.5 is their end, not a key.
# 49.5: a hold that swells by a key every 1/64: held still.
e.drop(49, 12); e.slide((49, 11, 5), (49.25, 12, 4))
e.drop(49.25, 5); e.drop(49.25, 9)
e.hold(49.25, 49.5, 4, 4); e.hold(49.25, 49.5, 8, 4)
e.cut(49.5, 5)
e.drop(49.5, 1); e.hold(49.5, 49.75, 0, 4)
# 52-52.875: slides that run left to right and twitch on the way: straight from head to end.
for m, key in ((52, 1), (52.25, 2), (52.5, 4)):
    l = e.long(m, key); l.points = [l.points[0], l.points[-1]]
e.drop(52.75, 1); e.hold(52.75, 52.875, 0, 5)
# 54-58: a full-width slide that changes its shape, held with both hands. Kept, but where it jumps from
# side to side every 1/64 (54.625, 54.875) it holds still under its critical traces (nodes), and at 57
# it is full width again with a node every 1/8 instead of narrowing for 3/32 at each.
shape = [(54, 0, 16, True), (54.625, 0, 16, True), (54.625 + 2/384, 7, 7, False)]
shape += [(54.625 + k/384, 7, 7, True) for k in (6, 12, 18, 24)]
shape += [(54.875 + k/384, 7, 7, True) for k in (0, 6, 12, 18)]
shape += [(55.125, 7, 7, True), (55.125 + 2/384, 0, 16, False), (55.5, 0, 16, True), (55.5 + 2/384, 7, 7, False),
          (55.75, 7, 7, True), (55.75 + 2/384, 6, 9, False), (55.875, 6, 9, True), (55.875 + 2/384, 8, 4, False),
          (56, 8, 4, True), (56 + 2/384, 0, 16, False), (56.625, 0, 16, True), (56.625 + 2/384, 1, 9, False),
          (56.6875, 1, 9, True), (56.6875 + 2/384, 2, 7, False), (56.75, 2, 7, True), (56.75 + 2/384, 4, 4, False),
          (56.875, 4, 4, True), (56.875 + 2/384, 0, 16, False)]
shape += [(57 + i/8, 0, 16, True) for i in range(9)]
l = e.long(54, 8); l.points = [(e.t(m), c, w, s) for m, c, w, s in shape]
# 75-75.75: slides that twitch over several keys for a tick here and there: holds. At 75.5-75.75 each hand
# holds an edge and its thumb plays the middle notes, 1/16 apart (one hand a hold, as PJSK has it).
e.drop(75, 9); e.hold(75, 75.25, 8, 4, air='AIR')
e.drop(75.25, 5); e.hold(75.25, 75.5, 4, 4)
e.drop(75.5, 1); e.hold(75.5, 75.75, 0, 4)
e.drop(75.5, 13); e.hold(75.5, 75.75, 12, 4)
# 83: a glitch: traces at random places 1/24 apart with a judged head every 1/8, then 1/48 with a short
# slide every 1/16, then two at a time 1/64 apart. The first half stays a 1/24 stream of FLKs (0.05 s);
# the heads, holds of 1/48 whose ends are not judged, are taps, and ExTAPs: the hands rub over them.
for m, key in ((83, 9), (83.125, 1), (83.25, 5), (83.375, 13)): e.unhold(m, key, 'CHR')
# The rest is a rub too fast to read: 1/16 FLKs, the first four where the short slides start and the way
# they go, then a half at a time.
for m, key in ((83.5, 5), (83.5625, 13), (83.625, 9), (83.6875, 1)): e.drop(m, key)
e.clear(83.5, 84, ('FLK',))
for i, (cell, w, way) in enumerate(((4, 4, 'L'), (12, 4, 'L'), (8, 4, 'R'), (0, 4, 'R'), (0, 8, 'L'), (8, 8, 'R'), (0, 8, 'L'), (8, 8, 'R'))):
    e.add('FLK', 83.5 + i / 16, cell, w, flick=way)
# 84: the full-width hold right after that rub: an ExTAP head, the hands are on its keys already.
e.long(84, 8).ex = True
# 88, 96: a critical tap on the head of a hold without a head of its own: one ExTAP head.
for m, key in ((88, 13), (88.25, 1), (96, 13), (96.25, 1)):
    e.cut(m, key); e.long(m, key).ex = True
# 103-107: the last slide shakes over more and more of the field, an effect: one hold to the end.
e.drop(103, 8); e.hold(103, 107, 7, 3, air='AIR')
save(e, 709, 36)
