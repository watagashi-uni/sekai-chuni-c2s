"""リアライズ MASTER"""
from song import *
e = start()
# 1-6 and 40: protect each tap 100 ms after the slide.
# 4-5: pass the up from the right arc to the left hold.
for m, x in ((1.75, 7), (2.75, 0), (5.75, 5), (6.75, 12), (40.1875, 7)):
    e.kind(m, x, 'CHR')
e.long(5, 12).ex = True
e.line(4.75, 5, 5, 12)
e.line(5, 0, 5.25, 0)
# 8: the right hand starts the long curve; the left comes
# back later. 23: both arms go straight to the outside notes.
e.long(9, 13).ex = True
e.line(8.75, 12, 9, 13)
e.line(8.75, 7, 9.375, 0)
for x, y in ((0, 0), (13, 12)):
    e.long(23.875, y).ex = True
    e.line(23.6875, x, 23.875, y)

# 32 and 52: hold both arms above the broad landing.
for m, x, y in ((32.5, 7, 13), (52.75, 0, 5)):
    e.line(m, x, m+.25, x)
    e.line(m, y, m+.25, y)

# 45: two full-width attacks 300 ms apart. Start with the right
# hand and add the left; keep both until the outward fork.
# With coincident centres, holding the first note can mask
# the next touch. Show each hand its own half at the head
# only, returning to the original span two ticks later.
for m, x in ((45, 8), (45.1875, 0)):
    arm = e.long(m, x)
    arm.points[:1] = [(arm.tick, x, 8, True), (arm.tick+2, 0, 16, False)]
e.long(45.1875, 0).ex = True

# 45: open out from the paired slide releases to the next chord.
e.line(45.375, 0, 45.625, 0)
e.line(45.375, 8, 45.625, 12)
save(e, 356, 29)
