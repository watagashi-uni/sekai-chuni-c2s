"""永遠甚だしい MASTER"""
from song import *
from draft import trail
e = start()

# 0-2: each three-note sweep trails off into an empty guide. Keep the
# quick flicks and draw the receding line without making it a long note.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick < e.t(3):
        e.c.crushes.extend(trail(g))

# 24-30: one hand lifts while the other goes from the middle tap into
# a trace-headed hold in six ticks. Slide out of the tap instead of
# requiring an extra press within 25 ms. Keep every original release.
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(24) <= g.tick < e.t(31):
        l = e.long(g.last/384, 12 if g.points[-1][1] > 8 else 1)
        e.cut(g.tick/384, 7)
        l.kind = 'SLD'
        l.points.insert(0, (g.tick, 5, 6, True))

# 32: both ups ring through the rest. Land on the next two heads.
e.kind(32.375, 5, 'CHR')
e.long(33, 8).ex = True
e.line(32.375, 5, 33, 0)
e.line(32.375, 11, 33, 8)

# 35, 57: the repeated accents are almost 200 ms apart. Keep the
# original lifts including the release paired with the left tap at 57.
e.air(35, 5)
e.air(57, 0)
e.long(57, 8, end=True).air = 'AIR'

# 51-52: the two mirrored half-turns have neither head nor release.
# Trace their contours alongside the real, continuous slide so the
# other hand can swipe out of the middle and take the two side taps.
for m in (51, 52):
    e.drop(m + .5, 7, end=True)
    g = next(g for g in e.source.longs if g.tick == e.t(m) and not g.head)
    e.c.crushes.extend(trail(g))

# 80: the nine fast traces cross the keyboard in one straight stroke.
# The hands are free before and after it, so keep a single left sweep.
e.swipe(80.75, 12, 'L')

# 13: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(13.5, 0, 13.75, 4)
e.line(13.5, 12, 13.75)
# 24 and 26: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((24.75, 0, 0), (26.75, 11, 12)):
    e.line(m, x, m+0.375, y)
# 28 and 30: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m in (28.75, 30.875):
    e.line(m, 0, m+0.25, 0)
# 29: alternate the flicks over the rests, starting on the left.
for m, x, y in ((29.5, 0, 3), (29.6875, 8, 11)):
    e.line(m, x, m+0.1875, y)
# 79: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(79, 0, 79.1875, 4)
# 80: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(80, 0, 80.1875, 4)
save(e, 706, 30)
