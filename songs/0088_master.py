"""チュルリラ・チュルリラ・ダッダッダ！ MASTER"""
from song import *
e = start()
# m38.75 and 46.75. One hand stays on the long wave, the
# other takes four flicks at 273 ms intervals. At m55 and
# 57 keep the short holds beside the long arcs separate.

# m110. Both hands can lift on the opening pair. Leave the
# first centre left down 182 ms later. Then right, left,
# right with 273 ms between the two right-hand lifts.
e.air(110, 14, 'AUR')
e.air(110.25, 8, 'AUR')
e.air(110+5/12, 8, 'AUL')

# 2-8 and 27: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((2.75, 4, 0), (2.75, 8, 11), (4.75, 4, 0), (4.75, 8, 8), (6.75, 0, 0), (6.75, 12, 8),
                (8.75, 0, 0), (8.75, 12, 8), (27.5, 0, 1), (27.5, 12, 9)):
    e.line(m, x, m+0.25, y)
# 15, 18, 23, 25 and 45: sustain the flicks over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((15, 13, 11), (18.5, 11, 8), (23, 0, 3), (25, 0, 0), (45, 0, 0)):
    e.line(m, x, m+0.25, y)
# 15 and 16: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((15.25, 1, 0), (16, 13, 9), (16.25, 3, 0), (16.5, 13, 8)):
    e.line(m, x, m+0.25, y)
# 23 and 24: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((23.25, 12, 13), (24, 0, 4), (24.25, 11, 13)):
    e.line(m, x, m+0.25, y)
# 36, 98, 120 and 122: keep both hands up from the lifts to the next
# pair of hits.
for m, x, y in ((36.5, 3, 0), (36.5, 8, 11), (98.5, 3, 0), (98.5, 8, 11), (120.75, 0, 0),
                (120.75, 11, 8), (122.75, 0, 0), (122.75, 11, 9)):
    e.line(m, x, m+0.25, y)
save(e, 88, 31)
