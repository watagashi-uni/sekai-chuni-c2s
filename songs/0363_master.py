"""UNDERWATER MASTER"""
from song import *
e = start()
# 10-23: follow each lifted hand back to its next narrow
# attack. At 10 it stays up beyond the partner's release.
for m, x, b, y in ((10.5, 3, 11.5, 0), (14.5, 11, 15, 8),
                   (17.5, 0, 18, 5), (18.5, 13, 18.75, 8),
                   (19.5, 13, 19.75, 8), (21.5, 0, 21.75, 5),
                   (22.5, 8, 22.75, 13), (23.5, 0, 23.75, 5)):
    if b in (15, 22.75):
        e.long(b, y).ex = True
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)
e.line(15.5, 11, 15.75, 8)

# 47: the last short up is on the left. Keep it above the
# empty field while the right hand starts the next wave.
e.long(49, 0).ex = True
e.line(47.75, 4, 49, 0)

# 80-87: alternate raised arms over the partner's arcs.
# Each left half returns to a slide, each right to a tap.
for m in (80.5, 84.5):
    e.kind(m, 0, 'CHR')
    e.long(m+.5, 0).ex = True
    e.line(m, 0, m+.5, 0)
    e.kind(m+1, 8, 'CHR')
    e.line(m+1, 8, m+1.5, 11)
    e.kind(m+2, 0, 'CHR')
    e.line(m+2, 0, m+2.25, 0)
for m, b in ((83.5, 84), (87.5, 87.75)):
    e.kind(m, 8, 'CHR')
    e.line(m, 8, b, 11)

# 23: a broad touch near the end of the inward arc can brush
# the left head. 81-87: the moving arm can likewise graze the
# right half a little early. Keep each original hand and timing.
e.long(23, 5).ex = True
for m in (81.25, 83.25, 85.25, 87.25):
    e.kind(m, 8, 'CHR')

# 8 and 12: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((8.5, 3, 5), (12.5, 11, 8)):
    e.line(m, x, m+0.25, y)
# 9 and 13: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((9.5, 3, 5), (13.5, 11, 8)):
    e.line(m, x, m+0.25, y)
# 32-37: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((32, 4, 4), (33, 12, 8), (34, 0, 0), (35, 8, 12), (36, 4, 4), (36.5, 12, 8),
                (37, 0, 4), (37.5, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 47: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(47, 12, 47+1/6, 12)
# 47: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((47+1/6, 4, 0), (47+1/3, 8, 12), (47.5, 4, 0)):
    e.line(m, x, m+1/6, y)
save(e, 363, 29)
