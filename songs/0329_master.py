"""ヤミナベ!!!! MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides; what it draws, it draws with the long notes it judges
# (the snake at 69-71, the counting 1 to 10 at 91-92.75, the lightning bolts at 94.75 and 102.75 between
# two slides that the hands hold at the edges). Those are held as they are. What shakes is straightened:
# 35.75: a full-width slide (both hands on it since 32.25) and a second one struck on top of it, both shaking
# every 2-3 ticks as they narrow to the two edges by 36.25. Here one a hand: the second is the left half
# narrowing to the left edge, the first narrows straight to the right edge.
l = e.long(32.25, 3); l.points = [(e.t(32.25), 0, 16, True), (e.t(35.75), 0, 16, False), (e.t(36.25), 14, 2, True)]
l = e.long(35.75, 3); l.points = [(e.t(35.75), 0, 8, True), (e.t(36.25), 0, 2, True)]
# Its head is struck on keys the hand is holding (critical in PJSK): an ExTAP head.
l.ex = True
# 47.25, 47.75: two slides side by side that jitter by one PJSK lane every 4 ticks: two holds each.
for m, cell in ((47.25, 8), (47.25, 12), (47.75, 0), (47.75, 4)):
    l = e.long(m, cell + 1); l.kind, l.points = 'HLD', [(l.tick, cell, 4, True), (l.last, cell, 4, True)]
# 48.125: two halves that cross shaking to the far edges; after 3 ticks both cover the whole field, so
# either hand holds either. Here each hand narrows straight to its own edge and holds it to 48.5.
for cell, edge in ((0, 0), (8, 13)):
    l = e.long(48.125, cell + 2); l.points = [(l.tick, cell, 8, True), (e.t(48.25), edge, 3, False), (l.last, edge, 3, True)]
# 58.75: the middle slide of the three that part and lift together at 59 shakes by a key every 6 ticks
# from 58.75: held still. The two going out to the edges stay; a palm a half holds the middle one too.
l = e.long(58.125, 7); l.points = [q for q in l.points if q[0] <= e.t(58.75)] + [(e.t(59), 6, 5, True)]
# 82.125-82.5: the long slide shakes over 3-4 keys every 6 ticks while it swings left and back: the swing,
# straight.
l = e.long(79.25, 6)
l.points = [q for q in l.points if not e.t(82.125) < q[0] < e.t(82.5)]
i = next(i for i, q in enumerate(l.points) if q[0] == e.t(82.5))
l.points[i:i] = [(e.t(82.265625), 4, 5, False), (e.t(82.34375), 4, 5, False)]
# 102.25, 102.5: three flicks at once twice, 0.21 s apart. The draft kept the middle one's AIR at 102.25,
# but the hand that strikes it lifts again with its side at 102.5: only the last is kept.
e.air(102.25, 8, '')
save(e, 329, 37)
