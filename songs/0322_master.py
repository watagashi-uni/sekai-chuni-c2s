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
save(e, 322, 28)
