"""ちがう!!! MASTER"""
from song import *
from draft import glide_points
e = start()
# m0-1: the opening count is drawn with three playable slides.
# Keep the changing widths and turns of the digits.
# m17: three wide right flicks fall just under a quarter second
# apart. Lift on the first and last, with the left slide starting.
e.air(17.25, 10, 'AUR')

# m42/70: both hands travel left from the tap pair.
for m in (42.875, 70.875):
    for delta, x in ((1/16, 10), (1/8, 8)):
        e.note(m + delta, x).flick = 'L'

# m56 and 60: a guide catches the slide end and takes it back
# across the field. Follow every trace without reattacking 41 ms
# after the release. In m56 the guide runs right into a
# trace-headed hold. Mark that landing and stay down. In m60
# lift right on the actual last trace of the return trip.
for m, end in ((56, 56.375), (60, 60.25)):
    run = e.long(end + 1/32, 4 if m == 56 else 10)
    body = e.long(m, 12 if m == 56 else 6)
    e.c.longs.remove(run)
    if m == 56:
        rest = e.long(56.625, 12)
        link = glide_points([(e.t(end), 0), (e.t(56.5), 5), (rest.tick, 11)], 5, set())
        body.points.extend(link[1:] + rest.points[1:])
        e.c.longs.remove(rest)
    else:
        body.points.extend(run.points)
e.long(60, 6).air = 'AUR'

# m81-82: right flicks on the outside, left takes the full up.
for m in (81.375, 82.375):
    e.air(m, 10, 'AUR')

# m83: the leftward swipe reaches the final shaking head in
# 21 ms from the last trace. Protect the head and keep the shakes.
e.long(83.625, 1).ex = True

# 5: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(5.5, 9, 6, 12)
# 11 and 79: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((11.75, 0), (79.75, 8)):
    e.line(m, x, m+0.25, x)
# 20-32: hold both flicks up to the next chord.
for m, x, y in ((20, 0, 5), (20, 11, 12), (24, 0, 5), (24, 11, 12), (28, 0, 0), (28, 11, 7),
                (32, 0, 5), (32, 11, 12)):
    e.line(m, x, m+0.25, y)
# 22: carry the right flick straight up to the next tap.
e.line(22, 11, 22.25, 11)
# 30: carry the left flick straight up to the next tap.
e.line(30, 0, 30.25, 0)
# 32: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(32.875, 0, 33.125, 4)
# 47: alternate the flicks over the rests, starting on the left.
for m, x, y in ((47, 0, 0), (47.25, 11, 8), (47.5, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 475, 31)
