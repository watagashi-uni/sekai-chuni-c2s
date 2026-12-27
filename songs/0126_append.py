"""シネマ APPEND"""
from song import *
from c2s import RES
from draft import span, trail
e = start()
pjsk = load_pjsk(sys.argv[1])
AIRS = {'U': 'AIR', 'L': 'AUL', 'R': 'AUR'}


def along(m, cells):
    """The TAP at m and the guide from it, with a trace every 1/16 on it: a SLIDE from the TAP with
    a node on each trace, ending on the last one (with its flick as AIR)."""
    t = e.t(m)
    g = next(l for l in pjsk.longs if l.kind == 'GUIDE' and l.tick == t)
    head = next(n for n in pjsk.notes if n.tick == t and not n.trace and abs(n.cell - g.points[0][1]) < 0.1)
    on = [n for n in pjsk.notes if n.trace and t < n.tick <= g.last and abs(n.cell - g.at(n.tick)[0]) < 0.1]
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != t]
    cell, w = span(head.cell, head.width)
    e.cut(m, cell + w // 2)
    for n in on:
        c, v = span(n.cell, n.width)
        e.c.notes = [x for x in e.c.notes if not (abs(x.tick - n.tick) <= 2 and x.cell < c + v and c < x.cell + x.width)]
    e.slide(*((n.tick / RES, x, w) for n, x in zip([head, *on], cells, strict=True)),
            air=AIRS.get(on[-1].flick, ''))


# 12.25, 34, 36: a plain TAP with a guide from it and a trace every 1/16 (0.12 s) on it, a key or two a
# step (12.25: across to 4-8; 34, 36: out to the middle and back, ending flicked outwards), while the
# other hand plays its own side. The draft lifts them into AIR lines with the traces between dropped,
# but the hand starts on a plain TAP and is led along the floor (as 0450 75-78): a SLIDE from the TAP,
# a node on each trace; 34.375, 36.375: the last trace's sideways flick is AIR on its end.
# Keep the taps and the sixteenths. Put the turns on the same straight
# three-key stride out and back, without alternating two and three.
along(12.25, [0, 1, 2, 3])
along(34, [12, 9, 6, 3, 6, 9, 12])
along(36, [0, 3, 6, 9, 6, 3, 0])
# 12.4375: the critical TAP's two critical traces run left (12 to 6.67): the FLKs point that way.
for m in (12 + 29 / 64, 12 + 30 / 64): e.note(m, 9, ('FLK',)).flick = 'L'
# 39.3125, 39.4375: a pair of sideways flicks (a critical and a plain one side by side) left, then a
# pair right 1/8 later: one hand each, as the pairs at 25, 29, 33 and 35. The draft took the plain one
# in the middle for the right hand's and dropped its AIR as too close to that hand's next.
e.air(39.3125, 7, 'AUL')
# 42-42.39: four times a 1/8, critical traces whip right (0.015 s apart) from the left onto the head of a
# short hold further right each time (the last a slide that opens to the full width and lifts). The
# draft points the FLKs by the side of the field (left) and leaves the first lone trace a TAP 0.015 s
# before the head: they point right, the first a FLK too, and the heads the whip lands on are ExTAPs.
# (check.py: the whip at 42.133 passes over the keys the last hold has just let go of.)
e.note(42 + 3 / 384, 4).kind = 'FLK'
for m, key in ((42 + 3 / 384, 4), (42.125, 2), (42 + 51 / 384, 6), (42.25, 4), (42 + 99 / 384, 8), (42.375, 5), (42 + 147 / 384, 10)):
    e.note(m, key, ('FLK',)).flick = 'R'
for m, key in ((42 + 6 / 384, 6), (42 + 54 / 384, 9), (42 + 102 / 384, 11), (42 + 150 / 384, 14)): e.long(m, key).ex = True
# 42.625-44.19: guides down both edges, narrowing every 1/16 for a moment (a film strip and its sprocket
# holes), each drawn twice 1 tick apart; nothing to play under them. The draft leaves them out (they
# start where the slide before ends): drawn once each in grey, by their two edges.
for key in (0, 12):
    e.c.crushes += trail(next(l for l in pjsk.longs if l.kind == 'GUIDE' and l.tick == e.t(42.625) and l.points[0][1] == key))

# 17 and 19: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((17.125, 0, 4), (19.125, 8, 8)):
    e.line(m, x, m+0.25, y)
# 20: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(20.625, 0, 20.8125, 0)
e.line(20.625, 12, 20.8125)
save(e, 126, 29)
