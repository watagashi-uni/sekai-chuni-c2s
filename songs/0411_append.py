"""世界を照らすテトラッド APPEND"""
from song import *
from draft import span
e = start()
pjsk = load_pjsk(sys.argv[1])
# 4.75: the slide from 0-5 and the hold on 11-16 both end (unjudged) on 11-16; a critical trace on those
# keys 1 tick later, one on 8-13, and a critical slide head on 5-11 0.012 s after it: the hand swipes off
# the ends to the left onto the new slide. The trace on the ends is their end (a FLK there is a rub as the
# hand lets go); the one on 8-13 is the swipe, to the left (the draft has it going right); the head it
# reaches 0.012 s later is touched early: ExTAP.
e.cut(4.75, 12)
e.note(4.7578, 9).flick = 'L'
e.long(4.7656, 6).ex = True
# 9.65-9.88: the right hand's traces sweep left over the left hand's two holds: a SLIDE to where the
# 4-8 hold ends, then a FLK on to the left (the last trace is on the 0-4 hold, a node of it). As the
# hand does in PJSK.
# 10.75: a critical tap on 5-11 flicked left while the right hand strikes 11-16, then 1/8 later one
# flicked right while the left strikes 0-5: the hands take turns on the middle. thin_airs() put both
# on the right hand (the middle of 5-11 is 8) and dropped the first AIR; it is the left hand's.
e.air(10.75, 6, 'AUL')
# 11.5-12: a plain TAP on 11-16 with a guide to 0-5 a quarter later and a trace on it every 1/16, twice.
# The draft makes AIR lines of them, but the hand starts on a plain TAP and is carried along the floor
# over the traces, not lifted (as 0127 26.25): a SLIDE along each guide. The second ends where PJSK's
# last trace flicks up, with the critical tap on 11-16 (the other hand).
e.c.lines = [l for l in e.c.lines if l.points[0][0] not in (e.t(11.5), e.t(11.75))]
for m, key in ((11.5, 12), (11.75, 1), (11.75, 12), (12, 1)): e.cut(m, key)
e.slide((11.5, 11, 5), (11.75, 0, 5))
e.slide((11.75, 11, 5), (12, 0, 5), air='AIR')
# 15, 23 (every quarter): a critical tap with a guide across the field and two critical traces on it,
# 0.024 s apart, into a critical slide head 0.024 s after the last: one swipe onto the slide. The FLKs
# go the way the hand does (the draft has them by the side of the field), and the head, swept 0.024 s
# before, is an ExTAP. 24.25: the same from a plain tap on 0-4, one trace, into the slide on 5-9.
for k in range(4):
    for m, keys, head, way in ((15 + k / 4, (9, 6), 4, 'L'), (23 + k / 4, (4, 7), 10, 'R')):
        for i, key in enumerate(keys): e.note(m + (i + 1) / 64, key, ('FLK',)).flick = way
        e.long(m + 3 / 64, head).ex = True
e.note(24.2656, 4, ('FLK',)).flick = 'R'
e.long(24.2812, 6).ex = True
# 29.125: a hold on 5-11 starts as the two slides that met there part to the edges: each hand keeps its
# slide and half of the hold (PJSK's own; check.py's notes on long notes).
# 34: the two slides part to the edges and flick up, and a critical trace between them flicks up too: the
# hands lifting off both ends are that flick. As a FLK in the middle it is a rub nobody's hand is on.
# (compare.py lists it as not hit.)
e.cut(34, 7)
# 43: both hands let go of their holds and swipe outwards, two critical traces each 0.012 s apart (a real
# swipe: FLKs). The right one's second step is two keys wide and the draft made it a TAP; it is the same
# swipe as on the left: FLK.
e.kind(43.0312, 12, 'FLK'); e.note(43.0312, 12).flick = 'R'
# 45, 45.5, 49.875, 50.25, 66-66.75: a critical tap, a critical trace 1/64 (or 1/128) on and a critical
# slide head as far again, each moved a little towards the slide's way, on shared keys. Three touches in
# 0.05 s nobody can part: one slide from the tap (an ExTAP head), through the trace, on along PJSK's.
# (compare.py lists these heads as not hit: they are on the tap now, 1/32 or 1/64 earlier.)
for m in (45, 45.5, 49.875, 50.25, 66, 66.25, 66.5, 66.75):
    t = e.t(m)
    l = next(l for l in e.c.longs if 0 < l.tick - t <= 12 and l.kind == 'SLD')
    tap = next(n for n in e.c.notes if n.tick == t and n.kind == 'CHR' and n.cell < sum(l.points[0][1:3]) and l.points[0][1] < n.cell + n.width)
    trace = next(n for n in pjsk.notes if n.trace and t < n.tick < l.tick)
    e.c.notes = [n for n in e.c.notes if n is not tap and not (t < n.tick < l.tick and n.kind in ('CHR', 'FLK'))]
    # Keep the guide straight up to the original slide head. Mark that
    # head as a step instead of widening and pinching at the trace.
    entry = Long('SLD', [(t, tap.cell, tap.width, True), l.points[0]])
    l.points[:1] = [entry.points[0], (trace.tick, *entry.at(trace.tick), False), l.points[0]]
    l.ex = True
# 48.75-49: a tap on 13-16 swept left along a guide by four traces to 8-11, and as it gets there a tap on
# 5-8 swept on to 0-3 the same way: two hands, one after the other (the right one then strikes 8-11 and
# 12-15 at 49). The draft runs both into one SLIDE from 13-16 to 0-3 and leaves the tap on 5-8 under it
# for the other hand. A SLIDE each, from its tap through its traces.
e.drop(48.75, 14)
e.cut(48.875, 6)
for a, b, lo, hi in ((48.75, 48.875, 8, 16), (48.875, 49, 0, 8)):
    run = sorted((n for n in pjsk.notes if e.t(a) <= n.tick <= e.t(b) and lo <= n.cell < hi and n.trace == (n.tick > e.t(a))), key=lambda n: n.tick)
    assert len(run) == 5, run
    e.slide(*((n.tick / 384, *span(n.cell, n.width), n is run[0] or n is run[-1]) for n in run))
# 59.625-59.875: both hands flick up every 1/8 three times: only the last keeps its AIRs (draft, AIR_GAP).
# 62.75: two wide slides meet on 5-11 (one flicks up at its end), then critical traces fan out from there
# to both edges within 0.02 s: both hands spread out along the floor (the FLKs), which is the flick. An
# AIR on the end as well would lift the right hand as it sweeps right.
for l in e.c.longs:
    if abs(l.last - e.t(62.75)) <= 2: l.air = ''
# 67: the right hand's slide end flicks right and the critical tap on 4-12 flicks up 1/8 later, the same
# hand: only the second keeps its AIR (draft).
# 70.75: the slide that widened to 8-16 swipes back left off its end (critical traces): FLKs (draft).
# 72: the first wide trace follows the previous release by a tick.
# Swipe to the left from just beside that tail. The following groups
# have real taps, each followed by its own three flicks.
e.swipe(72, 7, 'L')
e.place(72, 7, 4, 4)

# 5.5: three traces start just outside the middle release.
# Brush out to the right edge in a single movement.
e.flick(5.5, 11, 'R')

# 1 and 3: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((1.5, 0, 4), (3.5, 11, 8)):
    e.line(m, x, m+0.1875, y)
save(e, 411, 30)
