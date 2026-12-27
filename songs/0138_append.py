"""KING APPEND"""
from song import *
e = start()
# 0.25-0.875: six separate traces cross from right to left. Keep
# the eighths and point even the first three FLKs along the sweep.
for m, key in ((.25, 13), (.375, 11), (.5, 8)):
    e.note(m, key, ('FLK',)).flick = 'L'
# 1-1.5: both hands alternate in and out. At 1.5 the last two plain
# traces have guides to the same critical trace in the middle. Neither
# hand flicks up. Let the two swipes meet on the floor with yellow heads
# so the fingers can slide straight in from the outer pair.
for m in (1, 1.25):
    e.note(m, 3, ('FLK',)).flick = 'R'
    e.note(m, 11, ('FLK',)).flick = 'L'
assert len(e.c.lines) == 2
e.c.lines.clear()
for key in (3, 11):
    e.cut(1.5, key)
    e.slide((1.5, key, 2), (1.75, 7, 2), ex=True)
e.cut(1.75, 7)
# 45.5, 79.5, 83.5: both slides form the letter K. Keep the bend on
# the right and the full stem on the left, as well as the changing
# widths of the full-field strip at 78.
# 72.375-72.875, 76.375-76.875: traces six ticks after the taps fan
# out on both sides. Keep both outward FLKs even after a single tap.

# 2 and 5: hold both lifts up to the next chord.
for m in (2, 5.75):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 11, m+0.25, 11)
# 18: keep the right hand up from the flick to the next hold while the
# left takes the intervening tap.
e.line(18, 8, 18.25, 7)
# 19: carry the right flick outwards to the next tap.
e.line(19.875, 8, 20.125, 12)
# 23: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(23.875, 0, 24.125)
e.line(23.875, 8, 24.125, 12)
save(e, 138, 28)
