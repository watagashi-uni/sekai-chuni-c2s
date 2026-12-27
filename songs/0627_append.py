"""テトリス APPEND"""
from song import *
e = start()
from draft import drawing, edge

# 12.5: two judged starts each split into two branches. Keep the four
# paths and their distinct releases, starting each pair with a single press.
# 24-25: short unjudged strokes between taps. 54.75-55.55: a new picture
# flashes on the held strips at each speed change. Restore the strokes as
# trails at their original ticks. Draw each flash separately so parallel
# bars only two ticks apart survive the normal deduplication of guide lines.
pjsk = load_pjsk(sys.argv[1])
for l in pjsk.longs:
    if l.head or l.end or l.kind == 'GUIDE':
        continue
    if e.t(24) <= l.tick < e.t(26) or e.t(54.75) <= l.tick < e.t(55.55):
        e.c.crushes.extend(drawing([l]))
# 43.625-44: twelve single-lane critical traces cross in 1/32 steps.
# Two keys each would overlap eight neighbours. Keep all twelve on their
# exact lane boundaries and start the staircase with an ExTAP.
for n in pjsk.notes:
    if e.t(43.625) <= n.tick < e.t(44):
        assert n.trace and n.crit
        cell = edge(n.cell)
        width = edge(n.cell + n.width) - cell
        tap = e.note(n.tick / 384, cell, ('TAP',))
        tap.cell, tap.width = cell, width
        if n.tick == e.t(43.625):
            tap.kind = 'CHR'

# 34, 46 and 50: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((34, 12, 11), (46, 8, 12), (50, 0, 0)):
    e.line(m, x, m+0.25, y)
# 45 and 49: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((45, 8, 11), (49, 0, 0)):
    e.line(m, x, m+0.25, y)
# 47: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(47.5, 8, 47.875, 8)
save(e, 627, 29)
