"""生きる MASTER"""
from song import *
e = start()
e.flow()

# m6.5: carry the lifts across the gap to the next keys.
e.line(6.5, 5, 6.75, 4)
e.kind(6.5, 8, 'CHR')
e.line(6.5, 8, 6.75, 9)

# 9 and 28: carry the right-hand flicks to the next taps while the left
# hand takes the long notes.
for m, x in ((9.75, 12), (28.75, 8)):
    e.line(m, x, m+0.25, x)
# 23 and 31: carry the left-hand slide releases to the next taps while
# the right hand takes the long notes.
for m in (23, 31):
    e.line(m, 0, m+0.125, 5)
# 38: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(38.75, 3, 39, 0)
save(e, 644, 27)
