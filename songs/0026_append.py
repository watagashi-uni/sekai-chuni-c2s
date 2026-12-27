"""劣等上等 APPEND"""
from song import *
e = start()
# 4.25-4.5: the letters PJSK lays on the wide slide are drawn on it in black (draft).
# 9.125, 33.5: a tap then traces swept leftwards 1/96-1/48 apart: the first FLK after the tap points the
# way the hand goes (the draft points it by the side of the field it is on).
e.note(9.1406, 8).flick = 'L'
e.note(33.5156, 8).flick = 'L'
# 28.25-28.75: a critical guide arcs from the right edge to the left one and back, with a critical trace
# on it every 1/24, while the left hand holds a slide at 0-5. Where the arc is on that slide its traces are
# the slide's nodes (draft); the rest are the right hand's FLKs, swept left then back right: arrows that way.
e.note(28.2917, 8).flick = 'L'
e.note(28.6667, 5).flick = 'R'
# 25-32: the right hand taps 4-12 (flicked up) on the beats while the left holds the slide snaking from
# edge to edge under them (check.py's notes on a long note): PJSK's own.
# 32.75-34.75: the right hand flicks up and loops over the left hand's slide back to the other side, each
# time along a coiled guide of PJSK's: AIR lines from the flicks to the next critical tap (draft). At 33
# and 33.5 the other hand's slide ends where the sweep after the landing starts (check.py: FLK on the end
# of a long note): that hand runs on from its end in the sweep's way, the FLK is in its path. 34-34.75: the
# taps and sweeps on the widening slide are PJSK's own.
# 40, 41: two long notes end and four traces 1/192 apart continue
# the sideways flick. Stay in motion instead of striking a new head.
# Offset the second flick toward the exit, clear of the exact middle tail.
for m, key, way in ((40, 4, 'R'), (41, 11, 'L')):
    e.swipe(m + 2/384, key, way)
    e.place(m + 4/384, 8, 6 if way == 'R' else 5, 5)
# 40.25, 41.25: a flicked tap and three traces (one more is on the held slide): AIR and FLKs.
# 40.5-41: wide critical slides 1/8 long alternate sides, each over the held middle slide: the hand on the
# middle one spreads to catch the left-going ones, the other hand takes the right-going ones (hands.py).
# 52-52.03: the two slides end at the edges and both hands slide inwards along guides (a trace on each
# side) onto the narrow slide that widens to the whole field: the FLKs point inwards, and the slide's
# head, which both hands sweep into 0.03 s after them, is an ExTAP.
e.note(52.0104, 4).flick = 'R'
e.note(52.0104, 11).flick = 'L'
e.long(52.0312, 8).ex = True
# 60.625-61: the left hand holds its slide and flicks up on it nine times: it cannot lift, so FLKs rubbed
# on the slide (draft), not an AIR line.
# 61.75: both slides end in the middle and the hands sweep out to the edges, 1/96 apart (hands.py: tight).
# The one end flicked up goes on the floor with the rest (playtest): a hand that lifts there cannot
# strike the FLKs 0.012 s on. All flicks, no lift.
for l in e.c.longs:
    if l.last == e.t(61.75) and l.air: l.air = ''

# 8: four alternating diagonal flings. 51: the paired answer is
# narrower. Each starts on a real gold hit before four moving traces.
for m, k, way in ((8, 12, 'L'), (8.125, 1, 'R'), (8.25, 9, 'L'),
                  (8.375, 1, 'R'), (51.25, 14, 'L'), (51.375, 1, 'R')):
    e.swipe(m, k, way, head='CHR')

# 1 and 3: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((1, 0, None), (1, 8, 8), (3, 0, 0), (3, 8, None)):
    e.line(m, x, m+0.25, y)

# 8.5: the second sweep crosses the critical head all the way
# to the right wall. Mark the broad pickup in gold.
e.long(8.5, 5).ex = True

# 40.5-41: while the middle is held, the right hit runs left over a
# trace. Keep all four alternating returns as one stroke and lift
# only on the last outward flick.
e.lead_in(40.5, 12, 8, 1)
for m, x, y in ((40.625, 0, 5), (40.75, 11, 0), (40.875, 0, 5)):
    e.lead_in(m, x, 8, y, tail=True)
save(e, 26, 30)
