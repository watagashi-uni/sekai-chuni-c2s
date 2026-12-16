"""プロセカULTIMATE楽曲メドレー APPEND"""
from song import *
e = start()


def still(m, key, m2=None):
    """The long note at (m, key) shakes in place, an effect: a hold where it starts, up to m2 (else its end)."""
    l = e.long(m, key); e.c.longs.remove(l)
    t, cell, w = l.points[0][:3]
    e.c.longs.append(Long('HLD', [(t, cell, w, True), (e.t(m2) if m2 else l.last, cell, w, True)], ex=l.ex, air='' if m2 else l.air))


# 68, 75.75-77, 115.6, 279.75: AIRs of one hand closer than 0.25 s that the draft keeps because another
# note of that hand flicks at the same tick (thin_airs only looks at its neighbour). As the rule wants:
# of a run that close, only the last flick up stays.
e.air(68, 8, '')
e.air(115.625, 1, '')
e.air(279.75, 8, '')
# 75.75-77: but here PJSK flicks up from the same two keys (0-4 and 5-9, one hand) eight times, with
# only the other hand's notes (12-16, 9-13 and the wide ones) between: one AIR line from the first of
# them to the last, a plate where each of the others was (docs/charting.md 4.1).
e.cut(75.75, 6); e.place(75.75, 0, 0, 9)
for m in (75.875, 76.125, 76.375, 76.625, 76.75, 76.875, 77):
    e.cut(m, 1); e.cut(m, 6)
e.line(75.75, 0, 77)
e.plates(*((m, 0, 9, 5.0) for m in (75.875, 76.125, 76.375, 76.625, 76.75, 76.875)))
# 88.5-89: a hold over the whole field, flicked up from on top of it every 1/8 (a critical tap and three
# traces): one hand holds it (the left half), the other goes up from the right half once and stays up,
# a plate for each flick after the first. The hold's own flick at its end stays.
l = e.long(88.5, 0); l.points = [(q[0], 0, 8, q[3]) for q in l.points]
for m in (88.5, 88.625, 88.75, 88.875): e.place(m, 12, 8, 8)
e.bounce(88.5, 12, 88.9)
# 122-128: slides at the edges and in the middle that shake by a key and a half every few ticks, an effect: holds.
for m, keys in ((122, (1, 13)), (122.375, (1, 13)), (125.375, (1, 13)), (126, (1, 14)), (126.25, (6, 9)), (126.5, (3, 12))):
    for key in keys: still(m, key)
# 126.75-128: two holds at the edges while a 1/16 stair runs between them for a whole measure, half of
# its keys far from either: two hands that hold cannot play it (MarbleBlue. 93). The holds let go
# where the stair starts.
for key in (1, 14): still(126.75, key, 127)
# 137: a slide that narrows from the whole field to the middle, shaking from full width to less every 6 ticks: its outline.
l = e.long(137, 8); l.points = [l.points[0], (l.last, 7, 3, True)]
# 139.5: the middle slide's width shakes every few ticks: a hold, its flick up at the end kept.
still(139.5, 8)
# 148: two slides side by side that shake: holds.
for key in (6, 9): still(148, key)
# 259.6-260: the zigzag slide shakes from 2 to 10 every 6 ticks for a third of a measure: one more
# zag like the others (the left hand's tap at 259.75 stays clear of it).
l = e.long(256.75, 8)
l.points = [q for q in l.points if not e.t(259.625) < q[0] < e.t(260)]
l.points.insert(next(i for i, q in enumerate(l.points) if q[0] >= e.t(260)), (e.t(259.8125), 6, 5, False))
# 49.35: rounded to whole keys, the slide's head would share a key with the tap just before it, which PJSK's does not: a key further left.
l = e.long(49.354, 4); l.points[0] = (l.tick, 3, 2, True)
# Left as PJSK has them (check.py lists them):
# 14-16.75: a slide at one edge that swells and shrinks every 3/8, the other hand's notes run over it.
# 45.5-53.5: two wavy walls, one a hand, the notes between them near the wall of their side
# (46.6-47.3 alternate sides 0.079 s apart, a third of them two keys or more from the wall). The pairs of
# slides between them are one each for the same hands, each in its hand's half.
# 81-83, 266.75-268.5: one hand holds a wide slide in the middle while the other plays over it.
# 268.9-270.25: a count of short slides shaped as digits; 272.25, 280.25: two slides, one a hand, with a
# lightning bolt between them.
save(e, 675, 37)
