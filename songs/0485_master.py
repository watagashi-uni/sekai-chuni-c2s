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

# 9, 11 and 32: sustain the flicks over the ground notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((9.25, 0, 4), (9.75, 12, 8), (11.25, 12, 8), (11.75, 0, 4), (32.25, 3, 4)):
    e.line(m, x, m+0.25, y)
# 10 and 30: alternate the hold releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((10.75, 0, 0), (30.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 29, 30 and 31: sustain the hold releases over the ground notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((29.25, 12, 11), (29.75, 11, 9), (30.25, 9, 8), (31.25, 0, 1), (31.75, 1, 3)):
    e.line(m, x, m+0.25, y)
# 32: keep the left hand up from the hold release to the next tap while
# the right takes the intervening tap.
e.line(32.75, 4, 32.9375, 4)
save(e, 485, 28)
