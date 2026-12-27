"""ビバハピ APPEND"""
from song import *
e = start()
# 0.375-2.75: one long slide that flashes out to the full width, then shakes, then glitches wide: an
# effect, kept as PJSK draws it (draft).
# 3.75-4: a slide with no head that zigzags between 8-13 and 11-16 every 1/16, with a trace flicked up
# each time it turns. The draft has a FLK and the slide's head on the same keys at 3.75: two touches no
# hand can part. The first trace is the head: an ExTAP, the hand is there. The other three stay FLKs on
# the slide as the hand rubs along with it, each pointing the way the slide goes next.
e.cut(3.75, 8)
e.long(3.75, 8).ex = True
for m in (3.8125, 3.9375): e.note(m, 12).flick = 'L'
# 8.875: the two slides end where PJSK doesn't judge them, on critical traces of the same keys: those
# are their ends, not keys to strike again as the hands let go.
e.cut(8.875, 0); e.cut(8.875, 8)
# 11.5-11.75: diagonal flicks paired on alternate sides every 1/16 before the full-width flick: PJSK's
# own play. The draft leaves each hand an AIR every 1/8; hands.py finds it through.
# 19.5-20, 28-29: slides that cross over the middle and swap sides (an hourglass, an X): effects, kept.
# 19.5, 34.75-34.875, 39.375, 41.375: slide heads beside or over slides held then: PJSK's own (check.py's
# notes on long notes). 51: three notes across the field (0-4, a slide 4-12, 12-16): two hands, each palm an
# outer note and half of the slide's head.
# 37.25-37.7: each slide ends in a guide that shivers on its last keys: drawn as trails (draft), but PJSK
# has every guide twice and the draft draws each twice. Once is enough.
from dataclasses import astuple
seen = set()
def first(z):
    if astuple(z) in seen: return False
    seen.add(astuple(z)); return True
e.c.crushes = [z for z in e.c.crushes if not e.t(37.2) <= z.tick < e.t(37.75) or first(z)]
# 39.125, 41.125: a tap swept 1/64 on to where a slide starts: the hand is on the head's keys before
# it comes, so the head is an ExTAP.
e.long(39.1406, 0).ex = True
e.long(41.1406, 12).ex = True
# 42-44: slides that end on a trace flicked sideways 1/64 later: the FLK just after each end (draft).
# 53.125-53.625: five taps in the middle, each wider, each flicked up 1/8 apart. The draft keeps only the
# last AIR (one hand, by the side), but the two hands take them in turn, an AIR each 0.4 s: all five.
for m, key in ((53.125, 8), (53.25, 8), (53.375, 8), (53.5, 8)): e.air(m, key)

# 9: the gold grip sends one hand out on two traces while
# the other lifts. Keep both steps of each brush.
e.flick(9+9/64, 3, 'L')
e.flick(9+25/64, 11, 'R')

# 21 and 25: carry the centre flicks across the gaps to the next taps.
for m in (21.75, 25.75):
    e.line(m, 4, m+0.25, 7)
# 33: hold both lifts up to the next chord.
e.line(33, 0, 33.25, 0)
e.line(33, 8, 33.25, 11)
# 34: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(34.375, 8, 34.75, 7)
# 35: carry the right slide release straight up to the next slide.
e.line(35.375, 12, 35.625, 11)
save(e, 11, 30)
