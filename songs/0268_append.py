"""ノンブレス・オブリージュ APPEND"""
from song import *
e = start()
def cat(m, x, high=.12):
    """The cat PJSK draws on a held note in a darker blue: the cheeks run up from the chin, an ear on
    either side. The draft kept a dash for each ear. Black lines, a little larger than there."""
    e.draw((m, x + 4), (m + high / 2, x + .6), (m + high, x + 1.8), (m + high / 2, x + 4), (m + high, x + 6.2), (m + high / 2, x + 7.4), (m, x + 4), color='BLK')
# 3: the wide note shakes at its edges, slower and slower. Its middle stands still, so it stays as it is.
# 20.5, 21.75, 22.5, 23.75: the narrow note in the middle is thrown about the field every three ticks:
# an effect, kept as PJSK draws it.
# 40: the cut in the note is the cat's chin: the whole note, and the cat on it.
e.c.crushes = []
l = e.long(40, 0); l.points = [l.points[0]] + [q for q in l.points if q[0] >= e.t(40.125)]
cat(40.012, 0, .1)
# 44.77: a swipe from the ExTAP over the held note to the left edge: the two of it past the note are
# 0.008 s apart on the same keys, one FLK.
e.cut(44.7656, 3); e.place(44.7708, 0, 0, 6)
# 68-69: two slides swap sides every six ticks. Keep the comb on both paths.
# The left tap is the first slide's head. Release it at 69 to strike the wide one.
e.cut(68, 0)
left = e.long(68, 0)
left.ex = True
left.points = [q for q in left.points if q[0] < e.t(69)] + [(e.t(69), 4, 8, True)]
# 71.86: release the middle to take the cats, still at its full six keys.
l = e.long(69, 1)
l.points = [q for q in l.points if q[0] < e.t(71.86)] + [(e.t(71.86), 5, 6, True)]
l.ex = True
# 71.875: the sides notch inward under the cats. Keep both notches and
# the outlines. The end traces pass under the fingers already holding them.
for key in (0, 8):
    e.long(71.875, key).ex = True
    e.cut(72.125, key)
    cat(71.94, key)
save(e, 268, 32)
