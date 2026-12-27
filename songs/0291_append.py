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

# 27, 62 and 96: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((27+5/12, 0, 0), (27+5/12, 11, 12), (62, 0, 0), (62, 8, 12), (96, 4, 0), (96, 8, 12)):
    e.line(m, x, m+0.25, y)
# 27, 53, 73 and 87: hold both releases up to the next chord.
for m, x, y in ((27+11/12, 4, 0), (27+11/12, 8, 12), (53+1/6, 4, 0), (53+1/6, 8, 12), (73+2/3, 0, 0),
                (73+2/3, 12, 12), (87+1/6, 4, 0), (87+1/6, 8, 12)):
    e.line(m, x, m+1/3, y)

# 66, 74, 100 and 104: keep the three traces pointing from the tap into
# the gold head. At 103 and 111 the middle trace already belongs to the
# hold. Keep the same direction on both sides of it, also on the short
# left returns at 108 and 112.
for m, way in ((66, 'R'), (74, 'L'), (100, 'R'), (104, 'R')):
    for start in (m + 3/16, m + 15/16):
        e.flicks(start, 1/48, way * 3)
for m, ways in ((103, 'RLR'), (111, 'LRL')):
    for i, way in enumerate(ways):
        e.flick(m + 3/16 + i/4, 3 if way == 'R' else 8, way)
for m in (108, 112):
    for start in (m + 3/16, m + 15/16):
        e.flick(start, 8, 'L')
save(e, 291, 32)
