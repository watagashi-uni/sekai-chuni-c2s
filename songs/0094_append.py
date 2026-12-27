"""とても痛い痛がりたい APPEND"""
from song import *
e = start()
# 0-8: long notes whose edges swell and shrink every few ticks: an effect, kept as PJSK draws it.
# 20: two slides close in from both edges and open again while keys zigzag between them every 0.107 s:
# each hand holds its slide and strikes the keys on its side (PJSK's own; the draft keeps the keys off
# the slides where it can).
# 26.25: keep the right hand up through the four rises on the same
# keys. Leave the first left hit 107 ms later clear of plates.
e.up_run(26.25, 26.4375, 4)
# 28.5625, 28.8125: a key, and a trace a lane further out 1/96 after it on a guide between them: a
# swipe off the key. The draft takes the trace for the key's own (it overlaps it) and drops it; a guide
# that short is a swipe, a TAP and a FLK (docs/charting.md 0.8).
e.add('FLK', 28.5729, 0, 4, flick='L')
e.add('FLK', 28.8229, 12, 4, flick='R')
# 30-31: the same four keys four times over, as holds, as taps, as traces and last as guides that only
# flash (nothing to strike): HOLDs, TAPs, FLKs and trails, as the draft has them.
# 32, 32.5: a slide over the left half starts on the one held at the left edge, then a full-width one
# over both, and all three end at 32.75 flicked up in thirds: PJSK's own (check.py's notes on long notes;
# the left hand holds the two, the right strikes its half of the wide heads).
# 41-49.25: a slide starts every measure and drifts into one bundle with the others; from 48 they open
# to the full width and leave one by one, flicked up on alternate halves: all kept, the traces across
# them their nodes. One hand holds the bundle while the other lifts (47.5-47.75: the keys at the left
# edge are struck by the hand not on it).

# 5, 6 and 31: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((5.75, 4, 4), (6.75, 9, 13), (31.75, 11, 8)):
    e.line(m, x, m+0.25, y)
# 7: alternate the flicks, starting on the right. Leave the offbeats to
# the opposite hand.
for m, x, y in ((7.25, 13, 8), (7.75, 0, 5)):
    e.line(m, x, m+0.375, y)
# 15: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(15.75, 0, 16, 3)
e.line(15.75, 11, 16)
# 23 and 24: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((23.25, 8, 8), (23.75, 0, 4), (24, 9, 8)):
    e.line(m, x, m+0.25, y)
# 24: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((24.25, 0, 4), (24.5, 9, 8)):
    e.line(m, x, m+0.1875, y)
# 24 and 49: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((24.75, 0, 0), (24.75, 11, 9), (49.75, 4, 3), (49.75, 8, 7)):
    e.line(m, x, m+0.25, y)
save(e, 94, 30)
