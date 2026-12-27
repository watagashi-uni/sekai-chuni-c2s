"""天使の翼。 MASTER"""
from song import *
e = start()
# 7: two strips end in a double lift and a second one follows 0.24 s
# later. Both count, each hand has time to come down in between.
e.long(7, 0, end=True).air = 'AIR'
e.long(7, 8, end=True).air = 'AIR'
# 68.5-68.875: four lifts 0.24 s apart that walk from left to right,
# one hand after the other. The draft kept every second one.
e.air(68.5, 0)
e.air(68.75, 6)
# 72.5-73: one hand holds the strip while the other one is flicked up
# twice, then the hands change. Bring back the first of each two.
e.air(72.5, 8)
e.long(72.75, 6, end=True).air = 'AIR'
# 82.5-82.875: the right hand goes up on each of the wide keys, 0.24 s
# apart. The left one has the small steps in between.
for m, x in ((82.5, 12), (82.625, 12), (82.75, 12)):
    e.air(m, x)

# 59: the quiet part ends in a double lift over a bar and a half of
# nothing. Both hands stay up and open the next part on 60.5.
e.line(59, 0, 60.5, 5)
e.line(59, 14, 60.5, 8)

# 23: hold both lifts up to the next chord.
e.line(23.3125, 0, 23.5, 0)
e.line(23.3125, 11, 23.5, 12)
# 39 and 77: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((39.875, 13, 12), (77.875, 0, 0)):
    e.line(m, x, m+0.25, y)
# 51 and 55: keep both hands up from the flicks to the next pair of
# hits.
for m in (51, 55):
    e.line(m, 0, m+0.125, 0)
    e.line(m, 12, m+0.125, 12)
# 72: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x, y in ((72.625, 9, 12), (72.875, 3, 0)):
    e.line(m, x, m+0.125, y)
# 80: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(80, 0, 80.25, 0)
save(e, 326, 28)
