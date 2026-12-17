"""RAD DOGS APPEND"""
from song import *
e = start()
# 41.78: a hold that starts on a trace between two swipes outwards: an ExTAP, the hands are there.
e.long(41.78125, 8).ex = True
# 57.75-59.5: a slide that shakes a key and a half to either side every 1/32, under six little stairs of
# critical traces: an effect, kept as PJSK draws it; the traces on it are its nodes.
# The end: narrow traces on a guide that creeps from edge to edge, a key every 0.2 to 1 s: the hand stays on it.
way = [(119, 0), (179, 0), (227, 1), (275, 2), (323, 4), (371, 5), (419, 7), (503, 8), (615, 9), (783, 11), (975, 12), (1205, 13)]
for t, cell in way: e.cut(74 + (t + 1) / 384, cell + 1)
# 74-77: the traces pause on the left, cross the centre, then slow
# down. Keep the irregular beats and ease the pace between them.
cells = (0, 0, 1, 2, 3, 5, 7, 9, 10, 11, 12, 13)
e.glide(3, *((74 + (t + 1)/384, x) for (t, _), x in zip(way, cells, strict=True)), ex=True)
save(e, 101, 32)
