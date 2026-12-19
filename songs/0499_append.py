"""混沌ブギ APPEND"""
from song import *
e = start()
# m8-13/56-57: the held hand continues through the close
# same-side joins. The free hand still swipes from the opposite
# tap. Keep the whole sweep pointing in that direction, including
# the shorter returns off a release, and protect the heads it hits.
for m, way in [(8, 'L'), (8.25, 'L'), (9, 'R'), (9.25, 'R'),
               (10, 'L'), (10.25, 'L'), (10.875, 'R'), (11.125, 'R'),
               (12, 'R'), (12.25, 'R'), (13, 'L'), (13.25, 'L'),
               (56, 'L'), (56.25, 'R'), (57, 'R'), (57.25, 'L')]:
    head = m + (3 if m < 14 else 4)/64
    for n in e.c.notes:
        if e.t(m) < n.tick < e.t(head) and n.kind == 'FLK':
            n.flick = way
    e.long(head, 1 if way == 'L' else 14).ex = True
# m13/57/73: the zigzags rising from the paired taps are
# unjudged. Draw the three sets of little Vs without any heads.
for m in (13.5, 57.5, 73.5):
    for i, x in enumerate((0, 7, 0, 7)):
        t = m + i/8
        e.draw((t+1/16, x), (t, x+2), (t+1/16, x+4),
               (t, x+6), (t+1/16, x+8))
# 16-19: a slide swinging from one side to the middle and back every 1/4 while the other hand strikes
# beside it: kept as PJSK draws it; the keys it swings into are ExTAPs (draft).
# 43-43.6: a slide that opens to the full width, then held on as a chain of full-width holds without
# heads, each a different colour (a flashing effect while the scroll leaps): one hold for the hand.
# The draft gives every link a head of its own, eight full-width heads 1/32 apart on held keys. One
# SLIDE instead, with a shown point where each link was.
links = (43.1875, 43.3125, 43.40625, 43.4375, 43.46875, 43.5, 43.53125, 43.5625)
e.drop(43, 0)
for m in links: e.drop(m, 0)
e.slide((43, 0, 4), (43 + 1/384, 0, 16, False), *((m, 0, 16) for m in links), (43.59375, 0, 16))
# 51.5-51.75: critical flick-up traces 1/96 apart rubbing to and fro over half the field, six steps
# each way: one SLIDE along them (draft, sweeps()).
# 70-71.75: a full-width slide without a head, under four taps: the taps are its head, as official
# charts stack a tap and a slide head.
# 83.25, 83.75: a full-width flick up, then three keys 1/16 apart across the field: check.py lists
# them; either hand takes the AIR and the other starts the run (PJSK has it so).
# 84-85.75: a slide opening to the full width with keys and full-width flicks up on it: the hand that
# holds it plays the keys beside it, the free one the rest and the AIRs.
save(e, 499, 33)
