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
# 74: both hands move in over the gold pair, meet, then separate
# into the short holds. Let the left hand take five keys of the
# central trace at the turn so the two swipes do not cancel.
e.note(74 + 6/384, 3).flick = 'R'
e.note(74 + 6/384, 8).flick = 'L'
e.cut(74 + 9/384, 4)
e.add('FLK', 74 + 12/384, 5, 5, flick='R')
# 74.25: the central trace flicks up with the two outside tips.
# Brush it with a thumb on the way up, without a horizontal rub.
e.cut(74.25, 5)
e.add('CHR', 74.25, 5, 6, air='AIR')
# 84-85.75: a slide opening to the full width with keys and full-width flicks up on it: the hand that
# holds it plays the keys beside it, the free one the rest and the AIRs.

# m44-53: a fresh gold key on the opposite side starts the
# next swipe. These short holds are separate landings. Follow
# the whole brush, including the first trace across the centre.
for m, way in ((44, 'L'), (45, 'R'), (48, 'R'), (49, 'L'), (52, 'R'), (53, 'L')):
    for t in (m, m+.25):
        for n in e.c.notes:
            if e.t(t) < n.tick < e.t(t+1/16) and n.kind == 'FLK':
                n.flick = way
        e.long(t+1/16, 1 if way == 'L' else 14).ex = True

# m52/53: the four alternating trace heads are reached from
# the other half of the surface in 30 ms. Keep both traces
# of each crossing. They were hidden by the adjacent holds.
for m in (52, 53):
    for t, way in zip((m+.5, m+77/128, m+.75, m+109/128), 'RLRL' if m == 52 else 'LRLR'):
        for i, x in enumerate((3, 5) if way == 'R' else (5, 3), 1):
            e.add('FLK', t+i/128, x, 8, flick=way)
        e.long(t+3/128, 14 if way == 'R' else 1).ex = True

# m68/69 and 72/73: keep the outer lift. Each run of three critical
# traces shrinks towards one side every 20 ms. Follow it into the
# gold head on gold taps without rubbing. The free hand still
# strikes the ordinary middle tap on each offbeat.
for m, x, other in ((68, 1, 14), (69, 14, 1), (72, 14, 1), (73, 1, 14)):
    e.air(m, other, '')
    l = e.long(m+1/16, x)
    l.ex, l.air = True, ''
    e.long(m+5/16, other).ex = True
    for t, key in ((m, x), (m + 1/4, other)):
        for i in (1, 2, 3):
            n = e.note(t + i/64, key, ('FLK',), slack=0)
            n.kind, n.flick = 'CHR', ''

# 14.25: open the paired slide releases back out to the gold
# edges of the four-key hit. Keep the red inner taps in both rows.
e.line(14.25, 3, 14.5, 0)
e.line(14.25, 8, 14.5, 12)

# 51.75: the fast zigzag ends on a right-half up trace. Lift there and
# return for the next chord 316 ms later.
e.air(51.75, 8)
save(e, 499, 33)
