"""at APPEND"""
from song import *
e = start()
# 5-9: a glitch out of 58 guides and slides of one lane that jump about, none of them judged: what is
# played is the four slides under it. And 52: pieces of a frame that opens at the edges, nothing to read alone.
e.c.crushes = []
for m, key in ((7.5026, 14), (7.6406, 2), (7.875, 11), (8, 5), (8.15625, 14)): e.drop(m, key)
# A critical trace that only marks the end of a long note: PJSK gives it to the hand that is there. An
# ExTAP would have to be struck on the keys that are still held.
for m, *keys in ((9, 1, 4, 6, 12), (14.6875, 14), (16.125, 3), (19.125, 14), (21.125, 14), (21.625, 1), (26.5, 1, 14), (33, 1), (33.6875, 1), (34.5, 14),
                 (35.375, 1, 14), (45.75, 14), (57.3125, 2), (58.875, 3), (85.25, 14), (102.5, 8)):
    for key in keys: e.cut(m, key)
# 35.75: four keys, and four traces on them 0.07 s later, where what hangs on them ends: one hit
for key in (1, 5, 10, 14): e.cut(35.7995, key)
# 19, 34.75: slides that shake every tick: an effect. Two holds, and two slides that get narrower
for key, cell in ((9, 8), (14, 13)): e.drop(19, key); e.hold(19, 19.125, cell, 3)
for key, a, b in ((1, 0, 0), (14, 11, 13)): e.drop(34.75, key); e.slide((34.75, a, 5), (35.375, b, 3))
# 44.69: one hand flicks off the slide that has grown over the whole field, the other is on the next one
l = e.long(44.6875, 1, end=True); l.points[-1] = (l.last, 0, 7, True)
# 85, 86: a key across the two slides that one hand holds, for the other hand: two keys of it clear of them
e.place(85, 11, 5, 10); e.place(86, 5, 1, 11)
save(e, 813, 36)
