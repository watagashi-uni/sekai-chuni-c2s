"""フェレス APPEND"""
from song import *
e = start()
# 57.25-58, 91.25-92: one hand holds the middle while the other switches between short holds on
# either side, swiping three traces across the middle (1/48 apart) on each switch. As MarbleBlue.
# 25-29: each held one it swipes onto gets an ExTAP head (the swipe is on its keys just before), and
# the one FLK left of each swipe points to the next hold (the draft's points by the side it is on).
for m, key in ((57.5, 1), (57.75, 12), (91.5, 12), (91.75, 1)): e.long(m, key).ex = True
e.note(57.4375, 9).flick = 'L'
e.note(91.4375, 4).flick = 'R'
# 66-79 (every 3/4), 100-113 (every 3/4): a key, then three traces 1/48 apart swiping on to the head of
# a long note: the swipe reaches its keys before the head, so the head is an ExTAP (as 0465 88-89).
for m, key in ((66.25, 6), (67, 6), (70.25, 13), (71, 13), (74.25, 8), (75, 8), (78.25, 1), (79, 1),
               (100.25, 12), (101, 12), (104.25, 12), (105, 12), (108.25, 1), (109, 1), (112.25, 1), (113, 1)):
    e.long(m, key).ex = True
# 103, 111: the free hand swipes back and forth across the long note the other holds, between keys on
# either side: keys on top of a long note, kept (the traces on it are its nodes).
# 65, 99: two slides that cross and swap sides: an effect, kept as PJSK draws it.
save(e, 291, 32)
