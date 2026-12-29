"""初音ミクの消失−劇場版− APPEND"""
from song import *
e = start()


def at(m, m2):
    """The long note that starts at m and ends at m2."""
    return next(l for l in e.c.longs if l.tick == e.t(m) and l.last == e.t(m2))


# 4.625: the stair runs over the middle slide, which has held keys 8-9 all along: the hand that takes over
# strikes keys that are down already.
e.kind(4.625, 9, 'CHR')
# 9-12, 35-37.5, 39-41.75, 49-49.75, 52-52.875, 54-58, 75-75.75, 103-107: slides that shake, jitter, twitch,
# swap places, swell or jump from side to side every few ticks: effects, kept as PJSK draws them.
# 25-25.5: three slides, the edges and the middle: one hand spreads over the left edge and the middle one
# (0-3 and 6-11, PJSK's own), the other has the right edge. Kept as they are.
# 35: the full-width tap is the heads of the two full-width slides that open from it.
e.cut(35, 8)
# 49.5: the critical trace on the ends of the two that swap is their end, not a key.
e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(49.5) and n.cell <= 5 < n.cell + n.width and n.kind != 'TAP')]
# 83: a glitch: traces at random places 1/24 apart with a judged head every 1/8, then 1/48 with a short
# slide every 1/16, then two at a time 1/64 apart. The first half stays a 1/24 stream of FLKs (0.05 s);
# the heads, holds of 1/48 whose ends are not judged, are taps, and ExTAPs: the hands rub over them.
for m, key in ((83, 9), (83.125, 1), (83.25, 5), (83.375, 13)): e.unhold(m, key, 'CHR')
# The rest is a rub too fast to read: 1/16 FLKs, the first four where the short slides start and the way
# they go, then a half at a time.
for m, key in ((83.5, 5), (83.5625, 13), (83.625, 9), (83.6875, 1)): e.drop(m, key)
e.clear(83.5, 84, ('FLK',)); e.c.longs = [l for l in e.c.longs if not (e.t(83.5) < l.tick < e.t(84) and l.kind == 'SLD')]
for i, (cell, w, way) in enumerate(((4, 4, 'L'), (12, 4, 'L'), (8, 4, 'R'), (0, 4, 'R'), (0, 8, 'L'), (8, 8, 'R'), (0, 8, 'L'), (8, 8, 'R'))):
    e.add('FLK', 83.5 + i / 16, cell, w, flick=way)
# 84: the full-width hold right after that rub: an ExTAP head, the hands are on its keys already.
e.long(84, 8).ex = True
# 88, 96: a critical tap on the head of a hold without a head of its own: one ExTAP head.
for m, key in ((88, 13), (88.25, 1), (96, 13), (96.25, 1)):
    e.cut(m, key); e.long(m, key).ex = True

# 6: sustain the central flick over the rest and land on the tap.
e.line(6+11/12, 4, 7+1/6, 5)
# 15: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(15.75, 0, 16, 1)
# 37.5: stay up from the slide releases to the next chord.
for x in (1, 9):
    e.line(37.5, x, 37.75, x)
# 73.125: keep both original upward flicks as single lifts. Even
# without the ACTION bars, two flat lines mask the gold pair at
# 73.375, just 150 ms before the three outward lifts at 73.5.
for m, left in ((73.125, 3), (73.375, 4)):
    for x in (left, 8): e.kind(m, x, 'CHR')

# 83: keep the scattered flashes and their separate gold heads. The two
# runs of three within them each travel inwards from one edge.
e.flicks(83, 1/24, 'RRR')
e.flicks(83.25, 1/24, 'LLL')
save(e, 709, 36)
