"""泡沫未来 APPEND"""
from song import *
e = start()
# 7-7.6, 47.5, 55.5, 63.9-64, 65.9-66, 67.9-68, 72.75: taps followed by two or three traces creeping
# along (a key or two every 1/32-1/48), too few for a sweep SLIDE: FLKs (draft), whose arrows point the way
# the hand goes (the draft points them by the side of the field they are on).
for m, key, way in ((7.0312, 2, 'R'), (7.0625, 4, 'R'), (7.0938, 5, 'R'), (7.2812, 12, 'L'), (7.3125, 10, 'L'),
                    (7.3438, 9, 'L'), (7.5312, 2, 'R'), (7.5625, 4, 'R'), (7.5938, 5, 'R'), (47.5312, 4, 'R'),
                    (47.5625, 6, 'R'), (55.5312, 10, 'L'), (55.5625, 8, 'L'), (63.9375, 9, 'L'), (63.9583, 7, 'L'),
                    (65.9375, 9, 'L'), (65.9583, 7, 'L'), (67.9375, 4, 'R'), (72.7656, 4, 'R')):
    e.note(m, key).flick = way
# 63.9167-64, 65.9167-66, 67.9167-68: a critical tap at one side, then three traces 1/48 apart sweeping
# across into a critical hold at the other: the hand is swept into the hold's keys 0.03 s before its head,
# which is an ExTAP.
for m, key in ((64, 2), (66, 2), (68, 13)): e.long(m, key).ex = True
# 67.25: the two side holds end flicked inwards and two critical traces 1/64 later lead both hands into
# the middle hold 1/64 after them: a slide sideways onto it, not a lift. No AIRs on the ends; the hold's
# head, under hands just arriving, is an ExTAP.
for key in (2, 13): e.long(67.25, key, end=True).air = ''
e.long(67.2812, 8).ex = True
# 72.75: the slide down to the left edge ends flicked right and three critical traces 1/64 apart carry the
# same hand across into the last slide (to 76), nothing else around: a sweep, not a lift. No AIR on the
# end; the last slide's head, swept into, is an ExTAP.
e.long(72.75, 2, end=True).air = ''
e.long(72.8125, 13).ex = True
# 14.25-14.5: a critical trace stair over the right hand's slide: the two on it are its nodes (draft); the
# hand on the slide's right edge strikes 12-16 with its outer fingers, the free one 0-4.
# 60-61: a middle hold with taps on both sides of it (check.py's notes on a long note): PJSK's own.
# 23-23.5: the full-width lattice of crossing slides, 42.75, 46.5-47.25, 51.5, 54.5-55.25: the drawings on
# the wide slide and holds (a star, bubbles), drawn in black (draft).

# 22: carry the right slide release inwards to the next tap.
e.line(22, 11, 22.1875, 8)
# 22: carry the left flick straight up to the next tap.
e.line(22.5, 0, 22.6875, 0)
# 31: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(31, 11, 31.25, 8)
# 31: bring both hands in from the outer slide releases to the narrower
# chord.
e.line(31.75, 3, 32, 5)
e.line(31.75, 8, 32, 8)
save(e, 151, 30)
