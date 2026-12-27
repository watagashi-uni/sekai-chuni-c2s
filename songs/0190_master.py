"""悪ノ娘 MASTER"""
from song import *
e = start()

# m29.5: carry the lifts across the gap to the next keys.
e.line(29.5, 3, 29.75, 0)
e.line(29.5, 8, 29.75, 7)

# 9: keep the left hand up from the hold release to the next tap while
# the right takes the intervening tap.
e.line(9.75, 0, 10, 0)
# 19 and 21: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((19.5, 12), (21.5, 0)):
    e.line(m, x, m+0.25, x)
# 40: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(40.75, 0, 41, 0)
save(e, 190, 27)
