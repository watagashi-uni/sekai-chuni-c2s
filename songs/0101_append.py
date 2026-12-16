"""RAD DOGS APPEND"""
from song import *
e = start()
# 41.78: a hold that starts on a trace between two swipes outwards: an ExTAP, the hands are there.
e.long(41.78125, 8).ex = True
# 57.75-59.5: a slide that shakes a key and a half to either side every 1/32, under six little
# stairs of critical traces: held still over the whole field, a node where each trace is, and the
# stairs drawn on it.
e.drop(57.75, 8)
steps = [58 + i / 16 for i in range(24)]
e.slide((57.75, 0, 16), *((m, 0, 16) for m in steps), (59.5, 0, 16), air='AIR')
for i in range(6): e.draw((58 + i / 4, 2.67 + 1.33 * i), (58.1875 + i / 4, 6.67 + 1.33 * i), color='BLK')
# The end: narrow traces on a guide that creeps from edge to edge, a key every 0.2 to 1 s: the hand stays on it.
way = [(119, 0), (179, 0), (227, 1), (275, 2), (323, 4), (371, 5), (419, 7), (503, 8), (615, 9), (783, 11), (975, 12), (1205, 13)]
for t, cell in way: e.cut(74 + (t + 1) / 384, cell + 1)
e.slide(*((74 + (t + 1) / 384, cell, 3) for t, cell in way), ex=True)
save(e, 101, 32)
