"""shake it! MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 8: a gold trace juts out beside each of the four accents.
# Swipe outwards over the keys the taps leave free.
for m in (8, 8.25):
    e.add('FLK', m+1/96, 0, 3)
    e.add('FLK', m+1/96, 13, 3)

# 32, 34, 45 and 46: two traces lead inwards from the outer
# tap while the other pair leaves the centre. Both go the
# same way: from the right tap to the left, and back.
for m in (32, 32.5, 34.25, 45, 45.5, 46, 46.25):
    e.note(m+1/48, 7, ('FLK',)).flick = 'L'
for m in (32.25, 34, 34.5, 45.25, 45.75, 46.125):
    e.note(m+1/48, 5, ('FLK',)).flick = 'R'

# 46 and 65: the tap runs over one trace straight into a
# trace head 40 ms later. One strip from the tap, its first
# place kept, with no second press.
for m, x, y in ((46.375, 0, 5), (65.875, 7, 12)):
    e.cut(m, x)
    arm = e.long(m+1/48, y)
    arm.points.insert(0, (e.t(m), x, 4, True))
    arm.ex = True

# 50: left lifts off the edge, a beat before the centre.
e.air(50.625, 0)

# 55-58: pairs of traces 20 ms apart, gold or plain. The
# two-key gold ones are halves of the same swipe.
for m, x, way in ((55.25, 7, 'R'), (55.75+1/96, 11, 'R'), (56.625, 11, 'R'), (56.75, 11, 'R'),
                  (57.25, 7, 'L'), (57.75+1/96, 3, 'L'), (58.625, 3, 'L'), (58.75, 3, 'L')):
    n = e.note(m, x)
    n.kind, n.flick = 'FLK', way

# 43, 51, 61 and 63: both strips end on an up before an
# empty beat. Raise both hands and land on the next pair.
for m, x, y, u, v in ((43.75, 0, 4, 7, 8), (51.75, 0, 4, 5, 8), (61.75, 5, 1, 12, 12), (63.75, 0, 0, 5, 8)):
    e.line(m, x, m+.25, y)
    e.line(m, u, m+.25, v)
save(e, 550, 28)
