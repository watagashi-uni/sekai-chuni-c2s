"""だんだん早くなる MASTER"""
from song import *
e = start()
e.ground()
e.flow()
# Every change of tempo is marked with a full-width trace on the bar line.
# Where a hold or a strip ends on the same line the finger is still down
# and PJSK gives the trace for nothing: the tail takes it, no fresh press.
# Bar lines with both hands free keep their key.
for m in (2, 4, 6, 8, 29, *range(42, 49), 52, 54, 56, 58, 59, 68, 70):
    assert any(l.last == e.t(m) for l in e.c.longs)
    e.cut(m, 0)

# 14, 16, 34 and 36: five wide keys walk across the field, each flicked
# the way they go. The hands take turns, so each has a beat between two of
# its own lifts: the ones the draft thinned out come back.
for m, xs, way in ((14.375, (0, 3, 5, 8, 11), 'AUR'), (16.375, (11, 8, 5, 3, 0), 'AUL'),
                   (34.375, (0, 1, 3, 4, 5), 'AUR'), (36.375, (5, 4, 3, 1, 0), 'AUL')):
    for i, x in enumerate(xs): e.air(m+i/8, x, way)

# 50.75: three strips end in one place; one lift is enough for the line below.
e.long(49, 0).air = None

# 41: both hands are flicked up a beat earlier and come down together on
# the first slower bar, a full-width trace. A key to land on, not a swipe.
e.kind(41, 0, 'CHR')
e.note(41, 0).flick = ''
# 66.75: the full-width flick at the end of the alternating holds.
e.kind(66.75, 0, 'CHR')
e.note(66.75, 0).flick = ''
e.air(66.75, 0)

# 67.75 and 69.75: one hand slides to the middle, the other one starts
# beside it and goes on to the edge. Rounding makes the tips meet and
# saving would join them. The first strip ends a cell short.
for m, x, y in ((67.75, 0, 5), (69.75, 13, 9)):
    e.long(m, x).points[-1] = (e.t(m+.125), y, 2, True)

# Lifts into a rest. 20.75 and 40.75: both hands before the change of the
# pattern. 50.75: the end of the slow part. 60.5-63: the hands go up in
# turn and each comes down on its next strip or key. 66.75: see above.
for m, x, m2, y in ((20.75, 0, 21, 0), (20.75, 12, 21, 12), (40.75, 4, 41, 4), (40.75, 8, 41, 8), (50.75, 0, 51, 0), (60.5, 0, 60.75, 0),
                    (60.75, 8, 61, 7), (62.5, 8, 62.75, 8), (62.75, 0, 63, 0), (66.75, 0, 67, 13)):
    e.line(m, x, m2, y)
    t, a, w, h, action = e.c.lines[-1].points[-1]
    if m2 != 41: a, w = e.any(m2, y)[1:3]
    e.c.lines[-1].points[-1] = (t, a, w, h, action)
save(e, 485, 28)
