"""名も無き革命 MASTER"""
from song import *
e = start()
# 5 and 66: the next hit comes 81 ms after the moving tip.
e.kind(5.0625, 4, 'CHR')
e.kind(66.0625, 0, 'CHR')
# 8: hold both arms over the full bar of space. The middle
# pickup takes one hand, then both take the outward chord.
for x in (0, 12):
    e.kind(8.25, x, 'CHR')
    e.line(8.25, x, 9.25)

# 46-49: the two lifts land together. Only the right hangs
# over the long sweep; return it over the right tap, as the
# left tip rises and comes back to the first short hold.
for x, y in ((0, 0), (8, 4)):
    e.line(46.875, x, 47.25, y)
e.line(48, 4, 49.5, 11)
e.long(49.5, 0).ex = True
e.line(49.25, 7, 49.5, 0)

# 2-4 and 57: sustain the flicks over the long notes on the other side.
# Land on the next hit for that hand.
for m, x, y in ((2.75, 8, 8), (3.75, 4, 0), (4.75, 8, 8), (57.25, 12, 12)):
    e.line(m, x, m+0.25, y)
# 7: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(7.25, 12, 7.625, 12)
# 29: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(29, 12, 29.25, 12)
# 43: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(43.875, 0, 44.125, 4)
# 60 and 69: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((60.75, 12), (69.25, 0)):
    e.line(m, x, m+0.25, x)
# 68 and 70: hold both lifts up to the next chord.
for m, x, y in ((68.25, 0, 0), (68.25, 8, 12), (70.5, 0, 0), (70.5, 11, 12)):
    e.line(m, x, m+0.25, y)
# 74: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(74, 4, 74.25, 3)
save(e, 359, 29)
