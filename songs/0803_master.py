"""空に免じて MASTER"""
from song import *
e = start()
# m5.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m12: the right hold ends beside a separate centre tap.
# Start the curving guide on that tap and lift at the left
# edge while the other hand plays the rising staircase.
h = e.long(12.25, 9)
bend = [p for p in h.points if p[0] > e.t(13)]
h.points = h.points[:2]
e.cut(12.5, 7)
e.c.longs.append(Long('SLD', [(e.t(12.5), 7, 2, True),
                              (e.t(13), 7, 2, True)] + bend, air='AIR'))
save(e, 803, 25)
