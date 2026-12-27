"""スロウダウナー MASTER"""
from song import *
from draft import stroke

e = start()
# m17-25: keep the rapid width pulses on the held side.
# m71.992 and 100.484: two pairs of unjudged flashes open
# inside the wide strips. The speed jumps make even a few
# ticks visible. Allow one tick for the width jump on the right
# at m100. At 16x speed the diagonals face the playfield.
for flash in e.source.longs:
    if flash.tick not in (e.t(72) - 3, e.t(100.5) - 6):
        continue
    for side in (0, 1):
        edge = [(t, x + side*w) for t, x, w, _ in flash.points]
        t, x = edge[0]
        for u, y in edge[1:]:
            if (t, x) == (u, y): continue
            u = max(t + 1, u)
            piece = stroke(t, x, u, y, 'YEL')
            piece.shape = 'DEF'
            if piece not in e.c.crushes:
                e.c.crushes.append(piece)
            t, x = u, y

# m69-82: one continuous slide. Keep the centre steps for
# all twelve traces in m77-80 and the taps on the free side.

# 4 and 8: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((4.125, 12), (8.125, 0)):
    e.line(m, x, m+0.5, x)
# 9: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(9, 11, 9.25, 11)
# 31 and 35: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((31.875, 12), (35.875, 0)):
    e.line(m, x, m+0.25, x)
# 54: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((54.375, 8, 12), (54.625, 0, 0), (54.875, 8, 12)):
    e.line(m, x, m+0.25, y)
# 62 and 66: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((62.375, 0, 0), (62.625, 8, 12), (62.875, 0, 0), (66.75, 12, 11)):
    e.line(m, x, m+0.25, y)
# 106-111: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x in ((106.25, 0), (106.75, 0), (107.25, 12), (107.75, 12), (108.25, 0), (110.25, 12),
             (110.75, 12), (111.25, 0)):
    e.line(m, x, m+0.25, x)
# 111: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(111.75, 0, 112, 0)
save(e, 378, 30)
