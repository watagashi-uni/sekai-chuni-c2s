"""林檎売りの泡沫少女 MASTER"""
from song import *
e = start()
e.ground()
e.flow()
# 31: the left hand finishes its stroke in from the edge while the
# right one strikes beside it. End a panel short, so that the two do
# not touch and the second strip keeps its own head.
arm = e.long(30.625, 5)
arm.points[-1] = (e.t(31), 2, 4, True)

# 60.5, 90.75 and 98.75: two traces an eighth apart along a guide off
# an ordinary tap, at the pace of the zigzag at 26.5. One finger goes
# along on the floor beside the other hand's strip.
for m, xs in ((60.5, (12, 9, 12)), (90.75, (0, 3, 5)), (98.75, (12, 9, 7))):
    e.cut(m, xs[0])
    for i in (1, 2):
        e.cut(m+i/8, xs[i])
    e.slide(*[(m+i/8, x, 4) for i, x in enumerate(xs)])

# 80-83: every trace lies on one of two guides that stand still from
# the last two taps. Both fingers stay down; the steps show the
# alternating pulse getting faster.
for m, x in ((80.25, 3), (80.5, 11)):
    beats = [n.tick/384 for n in e.c.notes if n.kind == 'FLK' and n.cell == x and e.t(80) < n.tick < e.t(84)]
    e.cut(m, x)
    e.clear(80.6, 83.9, ('FLK',), (x, x+2))
    e.slide((m, x, 2), *[(b, x, 2) for b in beats])

# 114-116: the closing traces walk to the right, twice, and back.
for m, x in ((114.25, 3), (114.5, 5), (115, 1), (115.25, 4)):
    e.note(m, x).flick = 'R'
e.note(116, 7).flick = 'L'

# 45, 53, 91.5 and 99.5: after the two loops both hands flick outwards.
# The one that came from a tap stays up while the other plays the two
# middle keys, and both land on the next outside pair.
for m, x, y in ((45, 0, 0), (53, 12, 11), (91.5, 12, 11), (99.5, 0, 0)):
    e.line(m, x, m+.5, y)
# 63.25: the flick after the full-width accents comes down on the first
# tap beside the strip. 107: the last and narrowest of the shrinking
# accents comes down on the strip that opens over the whole field.
e.line(63.25, 0, 63.625, 4)
e.line(107, 7, 107.5, 7)

# 12-13 and 20-21: sustain the hold releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((12.25, 0, 4), (12.5, 8, 12), (13, 12, 12), (20.25, 12, 8), (20.5, 4, 0), (21, 0, 0)):
    e.line(m, x, m+0.25, y)
# 17 and 18: keep both hands up from the slide releases to the next
# pair of hits.
for m, x, y in ((17.75, 0, 0), (17.75, 12, 8), (18.75, 0, 0), (18.75, 12, 7)):
    e.line(m, x, m+0.25, y)
# 43 and 51: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((43.25, 8, 9), (51.25, 3, 3)):
    e.line(m, x, m+0.25, y)
# 47: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(47.5, 8, 47.75, 12)
save(e, 443, 28)
