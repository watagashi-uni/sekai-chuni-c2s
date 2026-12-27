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
# 74.95-75.5: two held notes that swell and swap a key or two between the taps: an effect, kept.
# 49.75-50, 75.5-75.83: sweeps of traces 0.02-0.05 s apart from right to left, as wide as the field half
# way (a wave along a guide): dense flicks are hard to hit, so each is one SLIDE through the traces, as
# wide as they are. 50: the full-width flick up after it stays.
# (draft: sweeps()). 75.5: the critical trace on the ends of the two held ones is their end, not a key.
e.cut(75.5, 8)

# 16: carry the left flick outwards to the next tap.
e.line(16.25, 3, 16.5, 0)

# 55 and 57: one gold tap leads into fifteen traces a few keys apart.
# Follow all four waves on the floor, showing the original turns.
# Strike the separate taps with the free hand.
for m, key, turns in ((55, 11, (2, 4, 6, 8, 10, 12, 14)), (57, 5, (1, 3, 5, 7, 9, 11, 13))):
    head = e.note(m, key)
    dots = sorted((n for n in e.c.notes if n.kind == 'FLK' and e.t(m) < n.tick < e.t(m+1)),
                  key=lambda n: n.tick)
    assert [n.tick for n in dots] == [e.t(m + i/16) for i in range(1, 16)]
    e.cut(m, key)
    e.clear(m, m+1, ('FLK',))
    e.slide(*((m + i/16, n.cell, n.width, i in (0, 15) or i in turns)
              for i, n in enumerate([head, *dots])), ex=True)
# 56: the first wave lands between the two inner keys. Keep
# their new attacks clear of the returning finger 82 ms later.
for key in (4, 8): e.long(56, key).ex = True
save(e, 745, 36)
