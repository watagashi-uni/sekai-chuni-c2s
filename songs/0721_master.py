"""あいしていたのに MASTER"""
from song import *
e = start()

# m13-15: the overlaid traces belong to the short holds.
for m, x in ((13.25, 0), (14.25, 9), (15.25, 1)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'
for m, x in ((15.125, 13), (15.375, 7), (15.5, 4)):
    e.cut(m, x)
# m16: strike both halves and follow their narrowing edges.
for x in (0, 8):
    e.follow(16.75, x)

# m28.25: carry the lifts across the gap to the next keys.
e.kind(28.25, 0, 'CHR')
e.line(28.25, 0, 28.375, 0)
e.kind(28.75, 0, 'CHR')
e.line(28.75, 0, 28.875, 4)
e.kind(29.25, 0, 'CHR')
e.line(29.25, 0, 29.375, 0)
e.line(29.75, 0, 30, 0)

# 3: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(3.25, 0, 3.5, 0)
# 5-10: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((5.25, 8, 13), (6.25, 8, 13), (7.25, 0, 0), (8.25, 0, 0), (9.25, 8, 11),
                (10.25, 8, 11)):
    e.line(m, x, m+0.125, y)
# 5, 7 and 9: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((5.75, 0, 5), (7.75, 8, 8), (9.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 11: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x in ((11.25, 0), (11.75, 8)):
    e.line(m, x, m+0.25, x)
# 35: hold both flicks up to the next chord.
e.line(35.75, 1, 36, 0)
e.line(35.75, 8, 36, 8)

# 26-27: five contracting shapes, each with its own attack.
# Trade hands at the tips. Right takes the last gold head while
# left plays the three taps up to the paired release.
e.long(26, 0).ex = True
for m, x, w in ((26.5, 0, 11), (27, 5, 11), (27.25, 0, 13), (27.5, 3, 13)):
    e.handoff(m, x, w)

# 13.5 and 14.5: on either side the broad tap leads into
# the swelling strip. Keep its initial width on the attack.
e.taper(13.5, 13)
e.taper(14.5, 0)
save(e, 721, 27)
