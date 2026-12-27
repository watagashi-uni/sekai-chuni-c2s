"""インタビュア MASTER"""
from song import *
e = start()

# m21.875: Keep the source lifts on the original hits and releases.
e.air(21.875, 5, 'AUR')

# m23.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(23.5, 0, 23.75, 4)
e.line(23.5, 12, 23.75, 9)
e.line(29.5, 0, 29.75, 5)
e.line(29.5, 7, 29.75, 12)
e.line(33.5, 0, 33.75, 5)
e.line(33.5, 7, 33.75, 12)
e.line(71.5, 5, 71.75, 0)
e.line(71.5, 11, 71.75)

# 0, 1, 15, 27, 37 and 54: sustain the flicks over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((0.75, 12, 12), (1.75, 0, 0), (15.75, 0, 4), (27.25, 12, 8), (37.5, 13, 8),
                (54.25, 0, 5)):
    e.line(m, x, m+0.25, y)
# 2: keep the right hand up from the slide release to the next slide
# while the left takes the intervening tap.
e.line(2.75, 12, 3, 12)
# 40 and 42: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((40.875, 12), (42.875, 0)):
    e.line(m, x, m+0.25, x)
# 55 and 59: carry the left-hand flicks to the next hits while the
# right hand takes the offbeats.
for m in (55.5, 59):
    e.line(m, 0, m+0.25, 0)
save(e, 330, 26)
