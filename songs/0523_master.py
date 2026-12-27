"""きみとぼくのレゾナンス MASTER"""
from song import *
e = start()
e.ground()
e.flow()


def carry(m, x, m2, y):
    """A tap whose finger runs over traces into the trace head of a
    long note: one SLIDE from the tap on."""
    n, arm = e.note(m, x), e.long(m2, y)
    e.c.notes.remove(n)
    arm.kind = 'SLD'
    arm.points.insert(0, (n.tick, n.cell, n.width, True))


# 14 and 16: both hands tap and run three lanes along into the
# parallel strips. The traces 0.02 s apart are that one movement.
e.clear(14.88, 14.93, ('FLK',))
e.clear(16.88, 16.93, ('FLK',))
for m, x, y in ((14.875, 0, 5), (14.875, 8, 12), (16.875, 5, 0), (16.875, 13, 7)): carry(m, x, m+1/16, y)

# 22-25: taps in the middle dragged out to a hold at the side, then
# taps at the sides dragged in, hand after hand, each lifted off
# its end. The hold's trace head is where the drag stops.
for m, x, y in ((22.875, 7, 12), (23.125, 5, 0), (23.375, 5, 11), (23.625, 5, 0),
                (24.875, 12, 7), (25.125, 0, 5), (25.375, 11, 5), (25.625, 0, 5)):
    e.clear(m+1/384, m+1/32, ('FLK',))
    carry(m, x, m+1/32, y)

# 48: the two guides after the wide flicks spread like wings over
# half a bar of rest. Raised hands follow them to the next pair.
e.c.crushes = [p for p in e.c.crushes if p.tick != e.t(48.25)]
e.line(48.25, 0, 48.75, 0, via=((48.5, 0, 3, 5.0),))
e.line(48.25, 15, 48.75, 12, via=((48.5, 13, 3, 5.0),))

# 9 and 78: the second pair of lifts, 39: the full pair before the
# rest, 70: the two strips that met go up into the empty bar.
for m in (9.375, 78.375):
    e.line(m, 0, m+.25, 0)
    e.line(m, 11, m+.25, 12)
e.line(39.375, 0, 39.875, 0)
e.line(39.375, 8, 39.875, 11)
e.long(39.875, 0).ex = True
e.line(70, 7, 71, 7)

# 23: keep both hands up from the lifts to the next pair of hits.
e.line(23.875, 0, 24.25, 0)
e.line(23.875, 11, 24.25, 7)
# 32 and 55: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((32.75, 5, 0), (32.75, 11, 13), (55.75, 0, 0), (55.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 46 and 50: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((46.5, 0), (50.875, 11)):
    e.line(m, x, m+0.25, x)
# 51: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(51.125, 0, 51.375, 0)
# 59: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(59.25, 11, 59.5, 8)
save(e, 523, 28)
