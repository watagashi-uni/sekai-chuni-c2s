"""アイディスマイル APPEND"""
from song import *
from draft import span
e = start()
# 7.875: the last pair of guides stays on the middle keys and
# ends on two upward traces. Hold through the eighth and lift both
# hands, keeping the two preceding pairs of moving slides separate.
for key in (4, 8):
    e.cut(7.875, key)
    e.cut(8, key)
    e.hold(7.875, 8, key, 4, air='AIR')
# 61.875, 63.75: a two-lane trace moves one lane back and forth
# every 1/24, continuing without a break after the guide stops.
# Each pair shares a lane. Keep the finger there through the final
# critical trace, following all turns on a grounded yellow slide.
pjsk = load_pjsk(sys.argv[1])
assert len(e.c.lines) == 2
e.c.lines.clear()
for m, end in ((61.875, 62.5), (63.75, 64.25)):
    run = [n for n in pjsk.notes if n.trace and e.t(m) <= n.tick <= e.t(end)]
    assert run[-1].crit and all(b.tick - a.tick == 16 for a, b in zip(run, run[1:]))
    e.clear(m, end + 1/384)
    e.slide(*((n.tick/384, *span(n.cell, n.width), i in (0, len(run)-1))
              for i, n in enumerate(run)), ex=True)
# 68.75: four fingers, two per side. All the wide traces are on
# the held keys. Keep the staggered releases and no extra rubs.

# 8: open out from the paired hold releases to the next chord.
e.line(8, 4, 8.25, 0)
e.line(8, 8, 8.25, 12)
# 27 and 32: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((27.5, 4, 0), (27.5, 8, 8), (32, 0, 0), (32, 8, 8), (32.5, 0, 4), (32.5, 8, 12)):
    e.line(m, x, m+0.25, y)
# 38 and 85: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((38.375, 0, 4), (85.625, 12, 8)):
    e.line(m, x, m+0.25, y)
# 40: bring both hands in from the outer flicks to the narrower chord.
e.line(40.625, 0, 40.875, 4)
e.line(40.625, 12, 40.875, 8)
# 74 and 79: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((74.75, 4, 4), (74.75, 8, 12), (79.25, 4, 4), (79.25, 12, 12), (79.75, 4, 0),
                (79.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 87: bring both hands in from the outer flicks to the narrower chord.
e.line(87.875, 0, 88.125, 4)
e.line(87.875, 12, 88.125, 8)
save(e, 116, 25)
