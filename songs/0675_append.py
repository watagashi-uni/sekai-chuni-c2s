"""プロセカULTIMATE楽曲メドレー APPEND"""
from song import *
e = start()


def until(m, key, m2):
    """The long note at (m, key), let go of at m2, as it is up to there."""
    l = e.long(m, key); t = e.t(m2)
    l.points = [q for q in l.points if q[0] < t] + [(t, *(round(v) for v in l.at(t)), True)]; l.air = ''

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
# 122-128, 137, 139.5, 148, 259.6-260: slides that shake by a key and a half, or from full width to less,
# every few ticks: effects, kept as PJSK draws them.
# 126.75-128: two holds at the edges while a 1/16 stair runs between them for a whole measure, half of
# its keys far from either: two hands that hold cannot play it (MarbleBlue. 93). The holds let go
# where the stair starts.
for key in (1, 14): until(126.75, key, 127)
# 49.35: the slide's head would share a key with the tap just before it, which PJSK's does not: a key further left.
l = e.long(49.354, 4); l.points[0] = (l.tick, 3, 2, True)
# Left as PJSK has them (check.py lists them):
# 14-16.75: a slide at one edge that swells and shrinks every 3/8, the other hand's notes run over it.
# 45.5-53.5: two wavy walls, one a hand, the notes between them near the wall of their side
# (46.6-47.3 alternate sides 0.079 s apart, a third of them two keys or more from the wall). The pairs of
# slides between them are one each for the same hands, each in its hand's half.
# 81-83, 266.75-268.5: one hand holds a wide slide in the middle while the other plays over it.
# 268.9-270.25: a count of short slides shaped as digits; 272.25, 280.25: two slides, one a hand, with a
# lightning bolt between them.
# m136-137: two real half-width presses enter the skip.
# Their ends are unjudged. The full-width trace starts the
# closing zigzag under the same hands. Carry the left hand
# into it and let the right go, with no fresh attack.
l = e.long(136, 3)
tail = e.long(137, 7)
l.kind = 'SLD'
l.points[-1] = (tail.tick-1, 0, 8, False)
l.points.extend(tail.points)
e.c.longs.remove(tail)
# 214.25: the same fan as 0488 m86.5 starts on a real gold tap.
# Release the centre slide just before the tap, then spread.
e.restrike(214.25, 7)

# 44: as in 0487 m80.5, flick left across both rightward slides.
# 110: as in 0486 m82, flick between the four holds and back.
for m in (44.03125, 44.28125): e.swipe(m, 10, 'L')
e.long(44.25, 2).ex = True
e.swipe(110.28125, 10, 'L')
e.swipe(110.78125, 2, 'R')
for x in (1, 5): e.long(110.5, x).ex = True

# 213.125: the same short guide as メモリア 85.375.
# Follow both traces to the right, clear of the other curve.
e.carry(213.125, 1, (213.1875, 3, 2), (213.25, 4, 3))

# 41, 42 and 43: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((41.5, 11), (42, 0), (42.5, 8), (43, 0)):
    e.line(m, x, m+0.25, x)
# 104, 106 and 112: bring each raised hand back on its next tap after
# the gap.
for m, x in ((104.25, 12), (106.25, 0), (112.25, 0)):
    e.line(m, x, m+0.25, x)
# 150, 166 and 167: hold both lifts up to the next chord.
for m, x, y in ((150.25, 4, 0), (150.25, 8, 12), (166.5, 3, 1), (166.5, 11, 9), (166.875, 1, 0),
                (166.875, 9, 8), (167.25, 0, 0), (167.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 170: sustain the central flick over the rest and land on the tap.
e.line(170.25, 7, 170.5, 8)

# 68.9375 and 85.5: as in the original song, finish the shrinking pulse
# on the left and the outward sweep on the right with a lift on each
# tip.
e.air(68.9375, 0)
e.air(85.5, 13, 'AUR')

# 110.5: the seven leftward traces brush the third of four holds.
# Protect it as well as the two trace starts. Keep the far right
# hold independent and preserve all four release times.
e.long(110.5, 8).ex = True
save(e, 675, 37)
