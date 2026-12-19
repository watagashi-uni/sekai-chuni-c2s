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
save(e, 475, 31)
