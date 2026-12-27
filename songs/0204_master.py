"""うっせぇわ MASTER"""
from song import *
e = start()
# 0-3: the opening. Each short hold ends in a lift with three empty beats
# after it. That hand stays up and strikes the start of the next line.
e.line(.25, 4, 1, 3)
e.line(1.25, 8, 2, 8)
e.line(2.25, 0, 3, 0)

# 15.5 and 88.5: a double flick and half a bar of rest before the next
# section. Up with both hands, down on its first pair.
e.line(15.5, 0, 16, 0)
e.line(15.5, 8, 16, 11)
e.line(88.5, 5, 89, 0)
e.line(88.5, 11, 89, 7)

# 70: the trill stops on a flick and a whole bar is empty.
e.line(70, 8, 71, 12)

# 0, 1 and 2: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((0, 8), (1, 3), (2, 8)):
    e.line(m, x, m+0.25, x)
# 12 and 16: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((12, 11, 9), (16, 0, 3)):
    e.line(m, x, m+0.375, y)
# 20 and 21: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((20, 0), (21, 12)):
    e.line(m, x, m+0.25, x)
# 23 and 90: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((23, 11, 12), (90.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 42 and 75: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x in ((42.25, 11), (42.75, 11), (75.25, 0), (75.75, 0)):
    e.line(m, x, m+0.25, x)
# 86: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x in ((86, 11), (86.5, 0)):
    e.line(m, x, m+0.25, x)
save(e, 204, 28)
