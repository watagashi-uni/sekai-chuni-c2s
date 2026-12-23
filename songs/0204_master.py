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
save(e, 204, 28)
