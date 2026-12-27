"""イフ APPEND"""
from song import *
e = start()
# Everywhere (26, 48, 48.25, 48.625-49.25, 52, 52.25, 64.375, 65.375, 66.375, 68.375, 69.375, 70.375):
# PJSK writes each critical long note's head as a critical tap on a long note with no head of its own.
# The draft keeps both, a CHR stacked on the long note's head: the tap is the head, an ExTAP.
heads = 0
for l in e.c.longs:
    t, a, w = l.points[0][:3]
    for n in [n for n in e.c.notes if n.tick == t and n.kind == 'CHR' and not n.air]:
        if (n.cell, n.width) != (a, w): continue
        e.c.notes.remove(n); l.ex = True; heads += 1
assert heads == 17, heads
# 1.375-4.75: both edges held by long slides while the keys between are struck: each hand holds its
# edge and strikes its own half (check.py's "3 long notes" at 3.5, 4.5: two of them in one hand).
# 6.75-12.5, 64-70.5: slides that bow out and back (the left hand), with the other hand's keys near
# their bulge (check.py's notes on a long note at 10.875, 12.875): PJSK's own, as drawn.
# 26-29: the full-width critical slide closes into the middle and parts into two that cross and go
# out to the edges; the second (headless in PJSK, a critical trace on it) starts at 27 where the hand
# already is, holding the first: an ExTAP head (check.py's note on a long note at 27).
e.long(27, 7).ex = True
# 29: both slides end at the edges flicked up, and a critical trace flicked up between them (4-12):
# together a full-width flick up. Both hands lift off the ends; as a FLK the middle would need a rub
# from hands that are leaving the edges at that instant (as 0171 115.5).
e.cut(29, 8)
# 48-48.375, 52-52.375: two critical slides cross (one goes there and back); each hand stays on
# its own side and takes whichever is there, as PJSK.
# 54-61.75: a critical tap, then 2 ticks later a critical trace flicked outwards next to it: the
# hand strikes and swipes out, CHR and FLK (draft).

# 29: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(29, 0, 29.625, 0)
e.line(29, 12, 29.625)
# 37: hold both flicks up to the next chord.
e.line(37.375, 0, 37.625, 0)
e.line(37.375, 12, 37.625, 11)
# 40: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(40.5, 0, 40.6875, 0)
# 41: the paired flicks lead to a single wide hit. Keep both hands up
# to that beat.
e.land_pair(41, 0, 9, 41.1875, 4)
# 64-70: alternate the slide releases, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((64, 11, 11), (66, 0, 0), (68, 11, 9), (70, 0, 0)):
    e.line(m, x, m+0.25, y)
# 65 and 69: carry the left-hand flicks to the next slides while the
# right hand takes the offbeats.
for m in (65, 69):
    e.line(m, 0, m+0.25, 0)
save(e, 211, 29)
