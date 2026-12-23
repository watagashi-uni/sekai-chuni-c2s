"""私は雨 MASTER"""
from song import *
e = start()

# 0-2 and its repeats, 61-62: a tap whose guide moves one or two
# lanes a sixteenth past two traces, on beats the other hand
# plays. The finger goes along: one short SLIDE with two steps.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.last-g.tick in (48, 96) and any(e.t(a) <= g.tick < e.t(b) for a, b in ((0, 3), (4, 7), (8, 10), (12, 14), (16, 18), (20, 22), (61, 63))):
        e.c.lines.append(Line('TAP', [(*g.points[0][:3], 5.0, False), (*g.points[-1][:3], 5.0, True)]))
e.ground()
e.flow()

# 23: the two traces past the last tap run inwards, to the left.
e.note(23+7/48, 6).flick = 'L'

# 10, 48, 64 and 71: both hands lift and the next key is a pair
# again, with nothing between.
for m, x, y, m2, a, b in ((10.875, 5, 12, 11.125, 5, 12), (48.375, 1, 9, 48.625, 4, 12),
                          (64.375, 0, 9, 64.625, 0, 8), (71.875, 1, 9, 72.5, 3, 9)):
    e.line(m, x, m2, a)
    e.line(m, y, m2, b)
save(e, 492, 28)
