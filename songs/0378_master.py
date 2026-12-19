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
save(e, 378, 30)
