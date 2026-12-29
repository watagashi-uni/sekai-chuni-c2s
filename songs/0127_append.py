"""トンデモワンダーズ APPEND"""
from song import *
e = start()
# 6: the five full-width critical traces all flick up. Keep the
# hand up for one beat. Put the final gesture on the right half
# so the first left double is already visible.
e.up_run(6, 6.25, 5)
e.action_span(6.25, 8, 8)
# 8.75-9: PJSK marks each beat with a trace and starts the short holds 6 ticks after it, ending them
# 6 ticks before the next. Where the trace is on the hold's own keys (4-8 at 8.75, 8-12 at 8.875) the
# draft has a FLK / ExTAP and the hold's head 6 ticks (0.013 s) later on the same keys: two touches
# no hand can part. The trace is the head: the hold starts there, an ExTAP. The trace on 4-8 at 8.875,
# 6 ticks after that hold ends, is its end: the hold runs to it. (compare.py lists the two heads as not
# hit: they are 6 ticks earlier than PJSK's, on the trace.)
for m, key, head in ((8.75, 4, 8.7656), (8.875, 8, 8.8906)):
    e.cut(m, key); l = e.long(head, key)
    l.points[0] = (e.t(m), *l.points[0][1:]); l.ex = True
l = e.long(8.75, 4); l.points[-1] = (e.t(8.875), *l.points[-1][1:])
# 8.75: the right slide also releases six ticks before a critical
# trace on its own keys. Carry the held hand to it, as at 8.875.
l = e.long(8 + 47/64, 8, end=True)
l.points[-1] = (e.t(8.75), *l.points[-1][1:])
# 26.25-28: a plain TAP at 0-5 with a guide to 11-16 a quarter later, three traces on the way
# every 1/16 and one at its end, while the other hand keeps striking 1/16 apart. The draft makes
# AIR lines of them, but the hand starts on a plain TAP and is carried along the floor over the
# traces, not lifted: a SLIDE along each guide, ending on the last trace. (27.25: the draft's line
# also landed on the other hand's TAP at 5-11, losing the trace at 11-16; that TAP stays an ExTAP,
# as the slide passes over its keys just before.)
for m in (26.25, 26.75, 27.25, 27.75):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(m)]
    e.cut(m, 0)
    if m != 27.25: e.cut(m + .25, 12)
    e.slide((m, 0, 5), (m + .25, 11, 5))
# 29.5, 65.5: dense traces jittering right (a slide, draft sweeps()); 57.25-57.75: two stairs of
# critical traces (the same). The last trace of each flicks up and nothing else is struck there for
# 0.35 s: the slide ends with AIR, as PJSK has it (57.75: with the other hand's AIR on 0-5).
for m in (29.75, 57.75, 65.75): e.long(m, 13, end=True).air = 'AIR'
# 37.125, 37.375: three notes across the whole field (0-4, 4-12, 12-16). check.py counts 3 hands;
# they are two: each palm takes an outer note and half of the 8-key middle one.

# 0.625: each outer flick returns as the opposite hand plays
# the next chord. The left lands on the hold, the right on a tap.
e.line(.625, 0, .875, 0)
e.line(.875, 11, 1.125, 13)
# 9.75: the two right releases lead to two of the four short
# holds. Open the grip slightly on the way down.
e.line(9.75, 11, 10, 8)
e.line(9.75, 13, 10, 13)

# 15: the three wide traces run left after each double. Lift on the
# left half and keep the right hand down for the sweep 44 ms later.
for m, x in ((15, 11), (15.25, 9), (15.5, 8), (15.75, 8)):
    e.air(m, x, '')
    e.flicks(m + 1/32, 1/32, 'LLL')
save(e, 127, 34)
