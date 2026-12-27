"""酔いどれ知らず MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 20.25, 24.25, 48.75 and 52.75: a slide into the middle, a trace on the
# way back out 0.03 s later and the same slide again from a trace. One hand,
# down all the time: one strip.
for m, a, b, c in ((20, 7, 9, 12), (24, 5, 3, 0), (48.5, 5, 3, 0), (52.5, 7, 9, 12)):
    e.carry(m + 15/64, a + 1, (m + .25, b), (m + 17/64, c))

# 29-31: the right hand's key sends out a guide that steps in and out by
# half a hand with a trace on every eighth. It stays down up to the accent.
e.follow(29, 14)

# 35.5 and 39.5: pairs of short holds that swap places every 0.26 s. Only
# the first pair is struck, the others begin on a trace, and traces run
# along the way between them: each hand drags its own strip.
for m, cells in ((35.5, ((5, 3, 0), (12, 9, 7))), (39.5, ((0, 3, 5), (7, 9, 12)))):
    for a, b, c in cells:
        e.carry(m + 7/64, a + 1, (m + 1/8, b), (m + 9/64, c))
        e.carry(m + 15/64, c + 1, (m + 1/4, b), (m + 17/64, a))

# 35 and 39: the hands take turns, half the field each, and the first one
# is back at its wall for the next slide as the second one gets there. Its
# tail ends a key short, so that the other's struck head stays.
e.long(35.125, 5, end=True).points[-1] = (e.t(35.125), 4, 3, True)
e.long(39.125, 10, end=True).points[-1] = (e.t(39.125), 9, 3, True)

# 56.1-56.5: the sweep across the field and back twice ends in a flick.
e.air(56.5, 3)

# 12.6 to 62.5: a hand that is flicked off and has nothing for three
# eighths or more stays up until its next key.
e.line(12.625, 3, 13, 3)
e.line(17.625, 2, 18, 2)
e.line(25, 2, 25 + 11/24, 1)
e.line(49.5, 2, 49 + 23/24, 1)
e.line(62.5, 13, 62.875, 10)

# 20-24 and 48-52: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((20.25, 0, 0), (24.25, 9, 11), (48.75, 9, 11), (52.75, 0, 0)):
    e.line(m, x, m+5/24, y)
# 56: keep the left hand up from the slide release to the next slide
# while the right takes the intervening tap.
e.line(56.5, 0, 56+17/24, 0)
# 57 and 59: carry the paired slide releases over the gap to the two
# new heads.
for m, x, y in ((57.375, 0, 5), (57.375, 12, 12), (59.375, 0, 0), (59.375, 12, 7)):
    e.line(m, x, m+0.125, y)
save(e, 441, 28)
