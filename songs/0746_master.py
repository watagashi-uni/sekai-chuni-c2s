"""Masquerade MASTER"""
from song import *
e = start()
# Pickup: the four traces climb right on the floor to the only up.
e.c.lines.clear()
e.clear(.625, 1)
e.slide((.625, 1, 6), (2/3, 4, 5), (17/24, 7, 5), (.75, 9, 6), ex=True, air='AIR')

# 1, 4, 8, 17, 50: let each gold strike supply its headless figure.
for m, key in ((1, 1), (4.5, 4), (8, 12), (8.25, 2),
               (17.25, 8), (17.75, 10), (50, 2), (50.25, 10)):
    e.cut(m, key)
    e.long(m, key).ex = True

# 1-4: the raised hand has a full beat until the next gold attack.
# Alternate hands, leaving the other side free for the short notes.
for i, (x, y) in enumerate(((0, 2), (8, 10), (5, 2), (13, 8),
                             (0, 4), (10, 12), (2, 4))):
    t = 1.25 + i/2
    e.line(t, x, t + .25, y)

# 12: the left slide slows down over the next tap 78 ms later.
e.kind(12 + 7/24, 5, 'CHR')

# 19: the first trace overlaps the tap. Use the two exposed keys
# for the rightward flick. The later pair travels left.
e.place(19 + 1/48, 10, 11, 2)
for m in (19.46875, 19.5):
    e.note(m, 10 if m < 19.5 else 7).flick = 'L'

# 30, 38, 62: the free hand lifts twice on each side of a slow
# inward guide. Meet the other slide at its centre step without a rub.
for m, a, b, c, first, last in ((30, 9, 7, 4, 'AUR', 'AUL'),
                                 (38, 0, 3, 5, 'AUL', 'AUR'),
                                 (62, 9, 7, 4, 'AUR', 'AUL')):
    e.air(m + .125, 9 if a else 4, first)
    e.air(m + .625, 4 if a else 9, last)
    e.cut(m + .375, a)
    e.clear(m + .375, m + .5, ('FLK',))
    e.glide(7, (m + .375, a), (m + .4375, b), (m + .5, c))

# 46: both tips expand in place to the next trace. The following
# left tip stays pressed through two identical traces as well.
e.cut(46.375, 3)
e.cut(46.875, 1)
for x, w in ((3, 1), (11, 9)):
    e.cut(46.4375, w)
    e.long(46.375, x, end=True).points.append((e.t(46.4375), w, 6, True))
e.drop(46 + 11/12, 0)
e.long(46.5, 7).points.extend([(e.t(46 + 11/12), 0, 4, True),
                                (e.t(46 + 23/24), 0, 4, True)])

# 56: the three ups go right to left, nearly a quarter-second apart.
e.air(56.5, 11)

# 5 and 6: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((5.25, 0, 3), (6.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 7: keep the left hand up from the slide release to the next tap while
# the right takes the intervening tap.
e.line(7.25, 0, 7.4375, 4)
# 7: carry the right slide release straight up to the next slide.
e.line(7.75, 11, 8, 11)
# 9, 21, 24 and 56: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((9.25, 3, 5), (21.25, 8, 9), (24.75, 9, 8), (56.75, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 9, 23 and 47: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((9.75, 11, 13), (23.75, 9, 8), (47.75, 4, 0)):
    e.line(m, x, m+0.25, y)
# 26, 48 and 58: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((26.75, 0, 4), (26.75, 8, 11), (48.75, 0, 0), (48.75, 8, 13), (58.75, 0, 4),
                (58.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 34 and 53: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((34.75, 0, 1), (53, 11, 13)):
    e.line(m, x, m+0.1875, y)
save(e, 746, 30)
