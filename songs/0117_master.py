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
save(e, 117, 29)
