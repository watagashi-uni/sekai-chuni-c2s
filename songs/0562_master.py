"""アンヘル MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m31-36 and 83: the scattered traces answer a side flick with
# no further guide. Swipe them in the same direction, including
# the narrow gold ones. With one hand holding in m34-36, restore
# the first of the three flicks. m36.833 stays down before the
# simultaneous pair of ups at m37.
for m, x, way in ((34.5, 12, 'R'), (35.5, 2, 'L'), (36.5, 12, 'R')):
    e.air(m, x, 'AU'+way)
for n in source.notes:
    if not n.trace or n.tick // 384 not in (32, 36, 83):
        continue
    x = span(n.cell, n.width)[0]
    q = e.note(n.tick/384, x)
    q.kind, q.flick = 'FLK', 'R' if x >= 8 else 'L'

# m41, 45, 81 and 85: keep the central hold through its
# colour changes and the independent taps at the sides.
# m56-59: plain taps lead the other hand along ground guides.
# Follow the return trip and pauses in m56 and keep the later
# edge taps as new hits. Space the nodes two keys apart so both
# sides go straight to the edge and back. No AIR on the traces.
e.c.lines.clear()
for g in source.longs:
    if g.kind != 'GUIDE' or not e.t(56) <= g.tick < e.t(60):
        continue
    e.clear(g.tick/384, (g.last+1)/384)
    cells = {0: 0, 3: 2, 5: 4, 7: 7, 9: 9, 12: 11}
    e.slide(*((n.tick/384, cells[span(n.cell, n.width)[0]], 5)
              for n in source.notes if g.tick <= n.tick <= g.last))

# m69.875: take the headless slide on the right gold tap while
# the left lifts, without a second head.
e.cut(69.875, 12)
e.long(69.875, 12).ex = True

# m92: the last stationary trace is still on the same guide.
# Stay down to the end rather than rubbing after the first pair.
e.cut(92.5, 7)
e.long(92.25, 7).points[-1] = (e.t(92.5), 7, 2, True)
save(e, 562, 31)
