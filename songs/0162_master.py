"""エンドマークに希望と涙を添えて MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides; the swinging slides (arcs and zigzags with a note on each
# turn, 54-57 and 120-123) are moves a hand follows, kept as they are. What shakes is straightened:
# 24-25: the left slide jumps between lanes 0 and 3.7 every 16 ticks (0.04 s) while the right hand plays
# the beats: an effect. A HOLD where it starts and ends (1-5), its flick up at 25 kept.
l = e.long(24, 2); l.kind, l.points = 'HLD', [(l.tick, 1, 4, True), (l.last, 1, 4, True)]
# 89-89.5: two wide slides that shake by a key every 12 ticks, flicked out at the end: two HOLDs, one a hand.
for key, cell in ((2, 0), (12, 9)):
    l = e.long(89, key); l.kind, l.points = 'HLD', [(l.tick, cell, 7, True), (l.last, cell, 7, True)]
# AIRs the draft took off because it splits hands at key 8 (two hands on one side, or one hand across):
# 27: the left hand flicks up off 5-9 while the right one's slide comes in to the same keys; its next AIR
# is 0.47 s later.
e.air(27, 6, 'AIR')
# 101, 105: the beat at the edge is flicked out by the hand that strikes the middle key 0.35 s later
# (the other hand is on the slide).
e.air(101, 1, 'AUL'); e.air(105, 13, 'AUR')
# 130.75-131.5: the two wide slides end flicked up, then pairs of side flicks 0.23 s apart crossing over.
# Each hand's run of AIRs closer than 0.25 s keeps only its last: the right hand's at 131.25 (12-16), the
# left hand's at 131.5 (0-8). The draft kept the slide end, both of 131 and the left one of 131.25.
e.long(130.75, 14, end=True).air = ''
for key in (1, 5): e.air(131, key, '')
e.air(131.25, 9, '')
# 138-139.25: six pairs of side flicks over both halves, 0.12 s apart: each hand keeps the last of its
# run. The left hand's at 138.875 and 139.25 (draft), the right hand's at 139.125 (the draft counted that
# middle key as the left hand's).
e.air(139.125, 8, 'AUR')
# 124-127.75, 65-65.5: runs of flicks one hand makes every 0.233 s keep only their last AIR (draft).
save(e, 162, 36)
