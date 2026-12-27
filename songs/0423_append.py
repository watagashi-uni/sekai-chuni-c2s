"""レグルス APPEND"""
from song import *
e = start()
# 2-2.75: a critical slide that opens over the whole field under a full-width critical trace flicked
# right (the hand on it sweeps right) and then shakes at the right edge: an effect, kept as PJSK draws it.
# 4.8125, 15.39-15.41, 17.39: a tap swept along by traces 1/64 apart (15.42, 17.42: into the head of a
# slide). The draft points a FLK by the half of the field it is in; these go the way the hand moves.
e.note(4.8125, 4, ('FLK',)).flick = 'R'
for m in (15.3906, 15.4062): e.note(m, 8, ('FLK',)).flick = 'L'
e.note(17.3906, 4, ('FLK',)).flick = 'R'
# ... and the slide heads they sweep into 0.026 s later, like the holds struck after a critical tap and
# a critical trace 1/64 apart that lead the hand onto them (37-38.5, 66-67.5): the hand slides in, so
# these heads are ExTAPs (guard() does not see a run of notes as a slide).
for m, key in ((15.4219, 4), (17.4219, 9), (37.0312, 13), (37.5312, 1), (38.0312, 13), (38.5312, 1),
               (66.0312, 6), (66.5312, 5), (67.0312, 6), (67.5312, 5)):
    e.long(m, key).ex = True
# 10.5: two critical slides start between the edge slides, on keys the edge slides have just widened
# over (a hand on each edge strikes them with its thumb, as at 10.19 and 10.375): ExTAP heads.
for key in (5, 9): e.long(10.5, key).ex = True
# 13.4375: a tap whose guide carries the hand right onto the head of a hold 0.1 s later: ExTAP head.
e.long(13.5, 12).ex = True
# 24.25, 52.25: a critical hold in the middle ends, unjudged, under a critical trace of the same keys:
# that is its end, not a FLK on the tail. Then both hands fling out (traces flicked left and right) onto
# the heads of the two crossing slides 1/96 later: those heads are ExTAPs.
for m in (24, 52):
    e.cut(m + .25, 8)
    for key in (1, 13): e.long(m + .2708, key).ex = True
# 32, 61: two narrow holds held while the keys between them are struck, then two more start between:
# a hand on each side, its free fingers on the middle (check.py's three long notes at 32.625, 61.625).
# 54: a full-width critical tap flicked up, then sparks of guides falling over the field while the scroll
# slows down: drawn as trails (draft).
# 56-56.5: four slides, the outer two shaking, the inner two moving out onto them: kept (a hand on each
# half); the shaking is an effect, kept as PJSK draws it.
# 69.25: three slides drawing a vase; the middle one has no head in PJSK and starts under the other two:
# an ExTAP head.
next(l for l in e.c.longs if l.tick == e.t(69.25) and l.points[0][2] == 10).ex = True

# 55.5: sweep left through the two intermediate flicks and lift
# at the edge. Keep the gold attack and the final directional AIR.
e.swipe(55.5, 12, 'L', head='CHR')

# 11: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(11.75, 12, 12, 12)
# 12: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(12.75, 0, 13, 4)
# 44: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(44.25, 0, 44.4375)
e.line(44.25, 8, 44.4375, 8)
# 48: open out from the paired flicks to the next chord.
e.line(48+2/3, 1, 49, 0)
e.line(48+2/3, 9, 49, 12)
save(e, 423, 30)
