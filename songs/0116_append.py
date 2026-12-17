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
save(e, 116, 25)
