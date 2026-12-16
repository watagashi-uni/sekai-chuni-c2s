"""ノンブレス・オブリージュ APPEND"""
from song import *
e = start()
def cat(m, x, high=.12):
    """The cat PJSK draws on a held note in a darker blue: the cheeks run up from the chin, an ear on
    either side. The draft kept a dash for each ear. Black lines, a little larger than there."""
    e.draw((m, x + 4), (m + high / 2, x + .6), (m + high, x + 1.8), (m + high / 2, x + 4), (m + high, x + 6.2), (m + high / 2, x + 7.4), (m, x + 4), color='BLK')
# 3: the wide note shakes at its edges, slower and slower. Its middle stands still, so it stays as it is.
# 20.5, 21.75, 22.5, 23.75: the narrow note in the middle is thrown about the field every three ticks
# while the other hand has a slide or a swipe beside it. As a SLIDE that is a tangle: it stays in its place.
for m, m2, key in ((20.5, 20.75, 7), (21.75, 22, 8), (22.5, 22.75, 5), (23.75, 24, 7)):
    l = next(l for l in e.c.longs if l.tick <= e.t(m) and l.last >= e.t(m2) and l.at(e.t(m))[0] == key)
    l.points = [q for q in l.points if q[3] or not e.t(m) < q[0] < e.t(m2)]
# 40: the cut in the note is the cat's chin: the whole note, and the cat on it.
e.c.crushes = []
l = e.long(40, 0); l.points = [l.points[0]] + [q for q in l.points if q[0] >= e.t(40.125)]
cat(40.012, 0, .1)
# 44.77: a swipe from the ExTAP over the held note to the left edge: the two of it past the note are
# 0.008 s apart on the same keys, one FLK.
e.cut(44.7656, 3); e.place(44.7708, 0, 0, 6)
# 68-72: three notes lie on each other from 69 on. The right hand follows the one that goes on to the end;
# the left has the other until it strikes the wide one at 69. At 68 they change sides every 6 ticks, a comb
# of spikes: here the two close in from the whole width as their edges do there. (The head at 68 was there twice.)
e.cut(68, 0)
right = e.long(68, 8); right.points = [(e.t(68), 8, 8, True), (e.t(68.75), 4, 8, False)] + [q for q in right.points if q[0] >= e.t(69)]
e.drop(68, 0); e.slide((68, 0, 8), (68.75, 4, 8, False), (69, 4, 8), ex=True)
l = e.long(69, 1); l.points = [q for q in l.points if q[0] < e.t(71.8)] + [(e.t(71.86), 6, 5, True)]; l.ex = True
# 71.875: two wide ones a quarter bar long with a cat on each. Their ends were struck once more as ExTAPs.
for key in (0, 8): e.drop(71.875, key); e.cut(72.125, key); e.hold(71.875, 72.125, key, 8, ex=True); cat(71.94, key)
save(e, 268, 32)
