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
from draft import span
pjsk = load_pjsk(sys.argv[1])
for m, m2 in ((49.75, 49.96), (75.5, 75.66), (75.6719, 75.83)):
    traces = [n for n in pjsk.notes if n.trace and e.t(m) <= n.tick <= e.t(m2)]
    run = [max((n for n in traces if n.tick == t), key=lambda n: n.cell) for t in sorted({n.tick for n in traces})]
    e.clear(m, m2 + .001, ('FLK', 'CHR', 'TAP'), keys=(0, 16))
    e.slide(*((n.tick / 384, *span(n.cell, n.width), n is run[0] or n is run[-1]) for n in run))
save(e, 745, 36)
