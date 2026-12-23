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
save(e, 326, 28)
