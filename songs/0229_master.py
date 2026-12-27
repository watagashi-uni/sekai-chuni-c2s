"""脳漿炸裂ガール MASTER"""
from song import *
e = start()
# m21.25. The double flicks are only 0.194 s apart. Lift both
# hands on the second chord and keep both attacks on the first.

# m33.5 and 62.5. On the middle two chords the hand opposite
# the outside tap flicks the centre, so the flicking hand changes
# every eighth. Direction alone does not identify that hand.
for m, key, direction in ((33.625, 9, 'AUL'), (33.75, 6, 'AUR'),
                          (62.5, 10, 'AUR'), (62.625, 6, 'AUR')):
    e.air(m, key, direction)

# m34. Twelve flicks alternate hands. Each wide hit reaches far
# enough for the opposite hand to reach in. At 155 BPM the same
# hand gets 0.258 s before its next lift.
for i in range(12):
    t = e.t(34) + 32*i
    n = next(n for n in e.c.notes if n.tick == t)
    n.air = 'AUL' if i % 2 == 0 else 'AUR'

# m42.5, 72 and 80. The faster sixteenths leave only 0.194 s
# per hand. Keep the first pair and a final lift on each side.
# At 72 the left hand finishes on the second outside accent.
e.air(42.5, 13, 'AUR')
e.air(42.5625, 5, 'AUL')
e.air(72.0625, 9, 'AUR')
e.air(80, 6, 'AUL')
e.air(80.0625, 13, 'AUR')
e.air(80.125, 2, '')

# m54.75. Right lifts first. Left takes the full-width up while
# right returns for the next downbeat.
e.air(54.75, 10)

# 53: sustain the central flick over the rest and land on the tap.
e.line(53.6875, 4, 54, 0)
save(e, 229, 32)
