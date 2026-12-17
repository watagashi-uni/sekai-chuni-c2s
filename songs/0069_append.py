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
save(e, 69, 28)
