"""カゲロウデイズ APPEND"""
from song import *
e = start()
# 1.25-1.625: wide trace flicks up every 1/8 over a held slide that ends flicking up: FLKs over it (draft),
# the free hand rubs them; the slide's end lifts.
# 3.5: check.py's 3 hands are two: a key 8 wide between two edge keys, each hand takes a side and half of it.
# 38-39.5: four critical taps over the whole width, in pairs 1/8 (0.15 s) apart, with a flick on one half
# or the other. From 38.75 PJSK puts those flicks on zero-length slide ends without heads over the taps,
# which the draft drops: they are put back. A hand flicks up once a pair, on the second tap (AIRs of one
# hand at least 0.25 s apart); the draft's AIRs on the first taps of 38 and 38.375 go too.
e.air(38, 1, ''); e.air(38.375, 9, '')
for m, keys, air in ((38.875, (1, 5), 'AUL'), (39.25, (9, 13), 'AUR'), (39.5, (1, 5), 'AUL'), (39.5, (9, 13), 'AUR')):
    for key in keys: e.air(m, key, air)
# 81-81.5: three times a critical flick left on the right, critical traces swept on 1/128 apart into a
# slide (a hold at the end) that opens to the left. A flick to the side that runs into a long note is a
# swipe along the floor, not a lift: no AIR on the flicks, the swept traces flick left with the hand.
# 81.5: the hold on the keys the two slides already hold is PJSK's own (check.py: a HOLD on a SLIDE's
# stationary part); the hand that swept in takes it.
for m, key in ((81, 14), (81.25, 13), (81.5, 12)): e.air(m, key, '')
for m, key in ((81.015625, 9), (81.265625, 7)): e.note(m, key).flick = 'L'
# 115.5: the last note is a full-width critical trace flicked up where the two edge holds end: both hands
# lift off their holds. Not a FLK on the two ends.
e.cut(115.5, 8)
for key in (1, 14): e.long(115.5, key, end=True).air = 'AIR'
save(e, 171, 33)
