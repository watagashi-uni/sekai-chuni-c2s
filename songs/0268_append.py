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

# 5-6 and 9-10: the grouped tips release at the wall.
# Swipe the trace beside each group back towards the centre.
for m in (5.5, 6.5, 9.5, 10.5):
    e.flow(m, m+1/64)

# 13: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(13, 11, 13.375, 10)
# 33: alternate the slide releases, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((33, 0, 4), (33.5, 12, 9)):
    e.line(m, x, m+0.25, y)
# 42: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(42, 11, 42.375, 11)
# 42: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(42.375, 0, 42.875, 0)

# 35: the right releases the edge hold as the left flicks out of the
# middle. Switch hands on the next pair.
e.air(35, 5, 'AUL')

# 74-75: the two wide attacks reach past the six keys held in
# the middle. Take the free five on the left and then the right.
e.handoff(74, 0, 5)
e.handoff(75, 11, 5)

# 17-19: the tap becomes the outside branch six ticks later. Keep the
# inside curve and both releases.
for m, x, y in ((17.5, 7, 9), (18.5, 5, 3), (19.5, 0, 3)):
    e.lead_in(m, x, 6, y)
save(e, 268, 32)
