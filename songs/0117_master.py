"""ODDS＆ENDS MASTER"""
from song import *
e = start()
# 13 and 21: the centre up returns on the nearer part of each
# chord. 15: both hands wait in the air until their own return
# hits, right first. 59: the outside chord returns in unison.
for a, x, b, y in ((13, 7, 13.375, 6), (21, 7, 21.375, 8),
                   (15.375, 8, 15.75, 8), (59.5, 1, 59.875, 1),
                   (59.5, 8, 59.875, 8)):
    e.kind(a, x, 'CHR')
    e.line(a, x, b, y)
e.line(15.375, 1, 15.8125, 1)

# 23: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(23.375, 12, 23.625, 12)
# 42: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((42.25, 0, 4), (42.5, 12, 8), (42.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 45: hold both flicks up to the next chord.
e.line(45.625, 4, 45.875, 0)
e.line(45.625, 8, 45.875, 7)
# 57: keep both hands up from the slide releases to the next pair of
# hits.
e.line(57.5, 4, 57.875, 0)
e.line(57.5, 8, 57.875, 7)
save(e, 117, 29)
