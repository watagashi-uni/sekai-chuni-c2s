"""嬢王 APPEND"""
from song import *
e = start()
# 1.875: two taps, each with a trace on the same keys every 1/32 after it: PJSK's fingers stay there.
# Rubbed FLKs 0.04 s apart in place are not that: two short HOLDs.
e.clear(1.9, 2.01, ('FLK',))
for key, cell in ((1, 0), (10, 9)): e.cut(1.875, key); e.hold(1.875, 2, cell, 3)
# 24-26: the right hand holds the middle for two bars and switches between short holds on either
# side of it; PJSK puts a trace flick over the middle and the side just let go (1 tick after that
# hold's end) on each switch. As a FLK it is a rub on held keys and on a tail, at the same instant
# as the next hold's head: the switch is that motion. The last one is a flick up as the holds end
# at 26: those two ends lift instead.
assert e.clear(24.2, 25.9, ('FLK',)) == 11
e.cut(26, 13)
for key in (12, 15): e.long(25.9974, key, end=True).air = 'AIR'
# 27.5: one tap whose slides fan out over the right side, shaking a key back and forth every 1/32
# (one a headless twin on the head, another starting under the held one), and lift at 28. Left: a
# slide out of the tap to 4-8. Right: the tap at 12-16 widens over the lanes the other two reach.
e.drop(27.5, 1); e.drop(27.5, 1); e.drop(27.7526, 1); e.cut(27.5, 13)
e.slide((27.5, 0, 4), (27.78125, 4, 4), (28, 4, 4), air='AIR')
e.slide((27.5, 12, 4), (27.78125, 8, 8), (28, 8, 8), air='AIR')
# 43: the edges are held (short holds with a trace on them every 1/16) while the middle is struck
# every 1/16: two HOLDs, the middle for the fingers next to the right one (folern 48), not 28 FLKs.
for key in (1, 13): e.drop(43, key); e.hold(43, 43.9375, key - key % 12, 4)
assert e.clear(43.1, 43.95, ('FLK',)) == 28
# 53.75-56.5: each hold lies under the two keys struck right after it, which a held key cannot
# take in chuni: the hold keeps the part of it the other hand does not strike.
for m, cell, w in ((53.75, 13, 3), (54, 5, 3), (54.25, 13, 3), (54.5, 11, 2), (54.75, 0, 3), (55, 8, 3),
                   (55.25, 0, 3), (55.5, 3, 2), (55.75, 11, 5), (56, 0, 5), (56.25, 11, 5), (56.5, 0, 5)):
    l = e.long(m, cell); l.points = [(q[0], cell, w, *q[3:]) for q in l.points]
# 56.75-59.7: a full-width hold with the keys and shorter holds on top stays: whichever hand is not
# striking holds it on keys left free (check.py lists these keys on it).
# 66.83-67.75: two narrow traces 4 keys apart walking left and back, a key and a third every 0.1 s
# (a short hold under each step): two narrow SLIDEs, lifted where the full-width trace flicks up.
assert e.clear(66.83, 67.76, ('FLK',)) == 44
e.slide((66 + 10/12, 8, 3), (67 + 4/12, 0, 3, False), (67 + 8/12, 5.333, 3, False), (67.75, 5, 3), air='AIR')
e.slide((66.875, 12, 3), (67.375, 4, 3, False), (67.7083, 9.333, 3, False), (67.75, 9, 3), air='AIR')
# 77: three taps, each with a guide and traces creeping right together a key and a third every
# 1/16, then flicked up. Not AIR lines (they start on plain taps): three narrow SLIDEs (the left
# hand two of them, as it held two at 76.75), each lifted at the end.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(77)]
for key in (1, 5, 9): e.cut(77, key)
for key in (14, 6, 10): e.cut(77.25, key)
for cell in (0, 4, 8): e.slide((77, cell, 3), (77.25, cell + 5, 3), air='AIR')
# 80.4-80.6: the right hand's zigzag rub dips into 3-7 around 80.5, where the left hand strikes 0-11
# and flicks up: the rub turns back at 7-11 there (two hands cannot be on the same keys).
assert e.clear(80.4, 80.6, ('FLK',)) == 6
# 88-89: a tap swept along into a hold: the rub reaches the hold's keys before its head.
for m, key in ((88.0625, 1), (88.3125, 13), (88.5625, 1), (88.8125, 13)): e.long(m, key).ex = True
# 104.75-105.5: guides that carry the last holds on after their ends: a line behind a note.
e.c.crushes = [z for z in e.c.crushes if not e.t(104.7) <= z.tick < e.t(105.6)]
save(e, 465, 36)
