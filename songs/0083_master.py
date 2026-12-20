"""Gimme×Gimme MASTER"""
from song import *
e = start()
# 7: land the broad up on the left part of the next chord.
# 14: the diagonal tip lifts into the next full-width slide.
e.kind(7.25, 1, 'CHR')
e.line(7.25, 1, 7.5, 1)
e.line(14+17/24, 6, 15)
e.long(15, 6).ex = True

# 23 and 39: one side stays up until its outside tap as the other
# hand lifts. Keep the real second ups and full width accents.
e.line(23.5, 9, 23.75, 13)
e.line(39.5, 3, 39.75, 1)

# 31: right, left, left, right on the two pairs of lifts.
# The middle two are 190 ms apart and both wide keys can alternate.
e.air(31+11/24, 9)
save(e, 83, 29)
