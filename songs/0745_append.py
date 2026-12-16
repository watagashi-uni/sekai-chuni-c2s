"""ANiMA APPEND"""
from song import *
e = start()
# 10: three heads rolled from the left to the right, one hand: no key of one on the next.
l = e.long(10 + 8/384, 11); t, cell, w, shown = l.points[0]; l.points[0] = (t, 11, 2, shown)
# 17: a held shape without a head of its own, under a critical tap: the tap is its head.
e.cut(17, 8); e.long(17, 8).ex = True
# 31, 32: the free hand brushes in over the held note and flicks back out. Not on the end of the held one.
e.cut(31, 2); e.cut(32, 13)
# 35, 39, 42.75, 44.75: a tap, then traces close together along a guide that crosses the other hand's slide. No
# flick, so no AIR line: the hand stays down and goes there, a second slide the other way.
for m, *way in ((35, (0, 11, 5), (.125, 12, 4), (.25, 0, 4)), (39, (0, 0, 5), (.125, 0, 4), (.25, 12, 4))):
    a, b = way[0], way[-1]
    e.c.lines = [x for x in e.c.lines if x.points[0][0] != e.t(m)]
    e.cut(m, a[1] + 1); e.cut(m + .25, b[1] + 1); e.slide(*((m + t, c, w) for t, c, w in way), air='AUR' if b[1] else 'AUL')
for m, first, to in ((42.75, (0, 7), 8), (44.75, (9, 7), 0)):
    for t in (0, .125, .25):
        for n in [n for n in e.c.notes if n.tick == e.t(m + t) and n.kind in ('CHR', 'FLK')]: e.c.notes.remove(n)
    e.slide((m, *first), (m + .125, 8 - to, 8), (m + .25, to, 8), ex=True, air='AUR' if to else 'AUL')
# 74.95-75.5: two held notes that swell and swap a key or two, in the middle between the taps: one a hand, still.
for m, key, cell in ((74.953125, 6, 5), (75, 9, 8)): e.drop(m, key); e.hold(m, 75.5, cell, 3)
# 75.5-75.83: two sweeps from right to left, eleven traces 0.02 s apart that are as wide as the field half way:
# as many keys, each 4 wide and in a place of its own.
e.clear(75.5, 75.84, ('FLK',))
for m in (75.5, 75 + 43/64):
    for i in range(11): e.add('FLK', m + i / 64, round(12 * (1 - i / 10)), 4, flick='L')
save(e, 745, 36)
