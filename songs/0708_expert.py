"""幽玄ノ乱 EXPERT"""
from song import *
e = start()
# 33, 35 and 37: the critical sweeps start on traces.
# Keep their gold starts, visible middle steps and faster
# crossing of the centre between the two short guides.
for m, k in ((33.5, 1), (35.5, 12), (37.5, 1)):
    e.long(m, k).ex = True

# 43: carry the lift through the empty bar and land on
# the same keys next to the left-hand curve.
e.line(43, 9, 44, 9)

# 72-73 and 76: follow the inward sweeps. At 76 a
# broad brush can reach the opposite tap early. Keep that
# strike on the beat as gold, with both flicks intact.
e.kind(76.25, 12, 'CHR')
e.kind(76.75, 1, 'CHR')
for n in e.c.notes:
    if n.kind != 'FLK': continue
    if e.t(72) <= n.tick < e.t(74): n.flick = 'L' if n.tick < e.t(73) else 'R'
    if e.t(76) <= n.tick < e.t(77): n.flick = 'R' if n.tick < e.t(76.5) else 'L'
# 30, 81, 89 and 93: let each short leftward sweep reach
# the outside of the last trace before the hand comes off.
for m in (30, 81, 89, 93.5): e.place(m + 1/8, 1, 0, 4)

# 120-121: each broadening turn ends in a real side flick.
# The right hand goes up as the left starts the gold strip.
e.long(120.5, 12).air = 'AUR'
l = e.long(121, 1)
l.ex, l.air = True, 'AUL'

# 133-139: three alternating lifts in each group. The
# starting hand has 200 ms to return for the last accent.
for m, k in ((133.5, 12), (134.125, 1), (135.5, 12),
             (137.5, 1), (138.125, 12), (139.5, 1)):
    e.air(m, k)
save(e, 708, 30)
