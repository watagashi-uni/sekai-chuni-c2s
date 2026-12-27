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

# 37: alternate the slide releases, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((37.25, 0, 0), (37.5, 12, 11)):
    e.line(m, x, m+0.25, y)
# 37: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(37.75, 0, 38, 0)
# 38 and 44: carry the right-hand flicks to the next hits while the
# left hand takes the offbeats.
for m, x, y in ((38.75, 11, 12), (44.125, 11, 11), (44.625, 11, 12)):
    e.line(m, x, m+0.25, y)
# 47: hold both flicks up to the next chord.
e.line(47.875, 0, 48.125, 1)
e.line(47.875, 11, 48.125, 9)
# 51: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(51, 11, 51.25, 11)
# 59, 62 and 67: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((59.625, 4, 4), (62.625, 4, 0), (67, 0, 0)):
    e.line(m, x, m+0.25, y)

# 49.875: the right hand slides out along the guide and stays down at
# the edge. Keep the left tap beside it.
e.lead_in(49.875, 8, 12, 11)
save(e, 492, 28)
