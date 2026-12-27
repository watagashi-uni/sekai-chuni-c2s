"""絶え間なく藍色 MASTER"""
from song import *
e = start()
# 18-20: a strip is flicked at its end and the next flick follows
# 0.24 s later. The other hand is free, so both lifts stay.
for m, x in ((18.75, 13), (19.75, 1), (20.75, 6)):
    e.long(m, x, end=True).air = 'AIR'

# 0-4: the opening chords fill the field, and both hands go up on
# each. They stay up over the empty bars and land on the next chord.
for m, end in ((.875, 2), (2, 2.5)):
    e.line(m, 0, end, 0)
    e.line(m, 8, end, 8)
e.line(2.875, 0, 4+1/16, 4)
e.line(2.875, 8, 4, 8)

# 16: alternate the slide releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((16.125, 12), (16.375, 0)):
    e.line(m, x, m+0.25, x)
# 20 and 25: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((20.875, 0), (25.75, 8)):
    e.line(m, x, m+0.25, x)
# 39: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(39.5, 8, 39.625, 12)
# 42: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(42, 5, 42.375, 0)
# 42: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(42.375, 8, 42.75, 8)
# 42: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(42.75, 5, 43, 0)
save(e, 322, 28)
