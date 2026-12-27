"""フラジール APPEND"""
from song import *
e = start()
# 38-38.75: slides at both edges, swelling in and out, while the keys between are struck: PJSK's own,
# kept as drawn (each palm holds its edge and strikes inwards).
# 39: three slides close from the whole width into the middle (a vase). The middle one has no judged
# head in PJSK, a critical TAP lies on it: the TAP is its head (ExTAP), not a CHR on top of it (as 0100 36).
e.cut(39, 7)
e.long(39, 7).ex = True
# 41, 45: each hand holds a slide in the middle and strikes its own edge every 1/8 (thumb on the slide,
# outer fingers on the edge), then the slides open to the edges and lift: kept.
# 48, 48.5, 52, 52.5: a slide swings across under the other hand and back, ending with a side flick
# (AUR / AUL), the keys struck around it are ExTAPs (guard()): PJSK's design.
# 55: three slide heads over the whole width close into one point: both palms, kept.
# 63.625: two slides shaking at one side are an effect, kept as PJSK draws them.

# 8-10 and 56-58: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((8, 0, 4), (8.6875, 12, 8), (10, 11, 8), (10.6875, 0, 4), (56, 0, 4), (58, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 41 and 45: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((41.4375, 0, 4), (41.4375, 12, None), (45.4375, 4, None), (45.4375, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 42, 46 and 50: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((42.4375, 12, 8), (46.4375, 0, 4), (50.4375, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 56-59: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((56.75, 0, 3), (57.75, 0, 3), (58.75, 12, 9), (59.75, 12, 9)):
    e.line(m, x, m+0.1875, y)
save(e, 69, 28)
