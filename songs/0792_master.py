"""アストロノーツ MASTER"""
from song import *
e = start()
e.flow()

# 29: the two central up traces are where the arms trade the
# moving strip. Lift off the inside three keys and take the
# next arc with the other hand. Land each lift on its side tap.
e.long(29, 0).ex = True
for m, x, end in ((29.25, 5, 0), (29.75, 10, 11)):
    e.lift_step(m, x, 8)
    e.line(m, x, m + .125, end)

# m30.25: carry the lifts across the gap to the next keys.
e.kind(30.25, 3, 'CHR')
e.line(30.25, 3, 30.375, 1)
e.kind(30.25, 8, 'CHR')
e.line(30.25, 8, 30.375, 9)

# 23-32: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((23, 0, 0), (23.75, 11, 11), (25, 8, 11), (27, 0, 0), (27.5, 8, 11), (31.25, 11, 8),
                (31.75, 0, 3), (32.25, 11, 8)):
    e.line(m, x, m+0.125, y)
# 23: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(23.25, 11, 23.5, 11)
# 24: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(24.25, 11, 24.5, 8)
# 25: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(25.75, 0, 25.9375, 3)
# 26: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(26.75, 0, 26.875, 4)
# 27: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(27.75, 0, 27.875, 4)
# 32: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(32.75, 0, 32.875, 3)

# 3-6: hold the seven stationary side guides to the up traces.
# Tap the other side all the way through.
for i in range(7):
    m = 3 + i/2
    e.guide_up(m, 0 if i < 4 else 11, m+.25)
# 7-9: the sides alternate. Keep the tightening and opening
# of each strip. At 11-13 they step in and back instead, with
# one visible relay on the inward trace.
for i in range(6):
    m = 7 + i/2
    e.guide_up(m, 11 if i % 2 else 1, m+.25)
    e.guide_up(m+4, 12 if i % 2 else 0, m+4.25, via=(m+4.125,))
save(e, 792, 25)
