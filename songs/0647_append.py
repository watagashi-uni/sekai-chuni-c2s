"""SAN値直葬 APPEND"""
from song import *
e = start()
# 51.9-53: the hit and a bar of nothing: one arm stays up, and no plates
e.split(51.875, 1); e.air(51.875, 13, 'AUR')
e.line(51.875, 1, 53)
# m64/72: the centre curve cuts off one tick before the
# full hit. Continue down the unjudged side strip and let
# the other hand land its AIR line on the free part of the hit.
for m, x, edge in [(64.75, 0, 11), (72.75, 11, 0)]:
    a, b = e.long(m, 7, end=True), e.long(m, x)
    e.place(m, 7, edge, 5)
    a.points[-1] = (*a.points[-1][:3], False)
    a.points += [(b.tick, 0 if x == 0 else 5, 11, True),
                 (b.tick+2, *b.at(b.tick+2), False)] + b.points[1:]
    a.air = b.air
    e.c.longs.remove(b)

# 84: the next flash is only a tick from the full-width release.
# Follow both in one press, without a lift between them.
e.long(84, 8, end=True).air = ''
# 84.25 and 84.5: the right edge stays held. Strike and lift
# on the free part of each real full-width flick.
for m in (84.25, 84.5): e.note(m, 2).width = 11

# 68: lift the left hand twice against the strip on the right.
# Land first on the short hold, then on the edge of the chord.
e.line(68, 0, 68.25, 0)
e.line(68.75, 0, 69, 0)
save(e, 647, 36)
