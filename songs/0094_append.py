"""とても痛い痛がりたい APPEND"""
from song import *
e = start()
# 0-8: long notes whose edges swell and shrink every few ticks: an effect, kept as PJSK draws it.
# 20: two slides close in from both edges and open again while keys zigzag between them every 0.107 s:
# each hand holds its slide and strikes the keys on its side (PJSK's own; the draft keeps the keys off
# the slides where it can).
# 26.25-26.4375: four traces flicked up in one place 0.107 s apart: FLKs, a rub (no AIR line with plates:
# a key follows 0.107 s after the last).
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
save(e, 94, 30)
