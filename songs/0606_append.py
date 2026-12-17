"""スーサイドパレヱド APPEND"""
from song import *
e = start()
# 9-11, 13-15: a held critical note in the middle with critical traces on it every 1/16 (nodes), while
# the other hand swings slides from side to side, each flicked up: as PJSK has them.
# 41-44: keys struck on both sides of the wide slide in the middle, overlapping it by a key or two:
# PJSK's own (one hand on the slide, the other striking); check.py lists them.
# 72.625, 72.75: a critical TAP flicked right (then left) with four critical traces flicked the same
# way 3 ticks apart, spreading to the edge: one fling of the hand, 0.03 s in all. sweeps() makes it one
# slide from the TAP, flicked up at its end (AUR, then AUL); the head is critical: an ExTAP. The left
# hand flicked at 72.5 over 0-8, so the right takes 72.625 and each hand has 0.34 s between two AIRs.
for m, key in ((72.625, 7), (72.75, 5)): e.long(m, key).ex = True
save(e, 606, 32)
