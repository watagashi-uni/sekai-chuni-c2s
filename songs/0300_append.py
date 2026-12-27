"""ザムザ APPEND"""
from song import *
from draft import span
e = start()
pjsk = load_pjsk(sys.argv[1])
# 2.5-4, 13.5, 49.5, 53.5: long notes that jump aside for a moment (at 3.5-3.7 in the scroll's leap) or
# shake: an effect, kept as PJSK draws it.
# 4.25-10.75, every half measure: a key with a guide to a trace two lanes aside 1/192 after it, while
# the other hand steps through holds: a swipe off the key. The draft takes the trace for the key's own
# (it overlaps it) and drops it; a guide that short is a swipe, a TAP and a FLK the way it goes
# (docs/charting.md 0.8). (11.5, 12, 37, 45: the swipe's second trace is a FLK already.)
taps = [n for n in pjsk.notes if not n.trace]
added = 0
for n in pjsk.notes:
    if not n.trace or n.flick or not e.t(4) <= n.tick < e.t(11): continue
    m = next((m for m in taps if 0 < n.tick - m.tick <= 4 and min(n.cell + n.width, m.cell + m.width) - max(n.cell, m.cell) > 0.3), None)
    if not m or abs(n.cell - m.cell) < 1: continue
    e.c.notes.append(Note('FLK', n.tick, *span(n.cell, n.width), flick='R' if n.cell > m.cell else 'L')); added += 1
assert added == 14, added
# 5.75, 9.75: that key reaches over the edge of the other hand's hold by a lane, as in PJSK (check.py's
# notes on long notes).
# 25.5625-25.9375: a plain TAP at the left edge with a guide out to the right edge and back, a trace on
# it every 1/16, while the other hand strikes the right half twice, then the left half twice. The draft
# lifts the hand off the TAP into an AIR SLIDE along the guide, the traces gone; but the keys left under
# it span the whole field with a leap between the halves, no hand's work, and the line rises off a plain
# TAP (docs/charting.md 3). On the floor, the TAP and a FLK on each trace, as PJSK strikes them: each
# hand takes the traces on its own side.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(25.5625)]
e.kind(25.5625, 1, 'TAP')
e.cut(25.9375, 1)
for m, cell, way in ((25.625, 4, 'R'), (25.6875, 8, 'R'), (25.75, 12, 'R'), (25.8125, 8, 'L'), (25.875, 4, 'L'), (25.9375, 0, 'L')):
    e.add('FLK', m, cell, 4, flick=way)
# 27.75-28.8125: a full-width critical key, a full-width guide standing on it, and on the guide ten
# critical traces flicked up, in pairs 1/16 apart every 1/8: both hands flick up again and again in one
# place. As 0120 and 0554 do it: from the first flick up an AIR line over the whole width to the last,
# a plate where each of the others is (the hands stay up and beat). The scroll is even there (its leap
# is at 27.75, before the first), and nothing follows for 0.37 s.
e.kind(28, 8, 'CHR')
assert e.bounce(28, 8, 28.8125) == 9
# 29.125-29.4375: both hands let go of the edge holds, swipe in over a trace each to meet on a short hold
# in the middle (PJSK: traces at its two ends, a long note without head or end between), swipe out to the
# edge holds and in again. The FLKs point the way the hands go; the middle hold is a short HOLD as PJSK
# has it, an ExTAP (the draft drops a long note that short without head or end and leaves its two traces
# as FLKs); and each hold the hands swipe onto is an ExTAP.
for m, key, way in ((29.1328, 4, 'R'), (29.1328, 10, 'L'), (29.3203, 4, 'R'), (29.3203, 10, 'L')):
    e.note(m, key).flick = way
for m in (29.1406, 29.1875): e.cut(m, 7)
e.hold(29.1406, 29.1875, 5, 6, ex=True)
for m, key in ((29.2031, 1), (29.2031, 13), (29.3281, 7)): e.long(m, key).ex = True
# 46.25, 46.75, 47.25: full-width keys over the short holds stepping in the middle: PJSK's own (check.py's
# notes on long notes): the holding hand strikes its half of it.
# 55.9375: a key over 0-13 with a critical trace flicked left over its left third. The draft parts them,
# but leaves the key one key wide (0-1): the key is what the FLK does not cover.
n = e.note(55.9375, 0, ('TAP',)); n.cell, n.width = 5, 8

# 33: carry the paired flicks over the gap to the two new heads.
e.line(33.4375, 0, 33.625, 1)
e.line(33.4375, 9, 33.625, 11)
# 43: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(43.5, 9, 43.8125, 8)
# 48 and 52: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((48, 0, 4), (52, 11, 12)):
    e.line(m, x, m+0.125, y)
save(e, 300, 30)
