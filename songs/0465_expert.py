"""嬢王 EXPERT"""
from song import *
e = start()
# 4-7: the left hand follows four guides on the floor under
# the repeated right lifts. Turn sharply at 5.25 and 6.25 and
# only lift on the two flicked tips. Keep the separate pickup at 7.25.
e.c.lines.clear()
for m, x, mid, tip, length in ((4, 0, 3, 5, 1/4), (5, 5, 0, 5, 1/2),
                              (6, 0, 5, 0, 1/2), (7, 5, 3, 0, 1/8)):
    e.clear(m, m + length + 1/384, keys=(0, 10))
    e.glide(4, (m, x), (m + length/2, mid), (m + length, tip),
            air='AIR' if m in (5, 6) else '')

# 14.75: both lifts move left to the new pair after the break.
# 49.75: the left hand lands on the first of the three pickups.
for m, k, end, key in ((14.75, 6, 15.25, 1), (14.75, 13, 15.25, 9),
                       (49.75, 3, 50.125, 1)):
    e.kind(m, k, 'CHR')
    e.line(m, k, end, key)

# 66.75-67.75: four gold taps each start their own round trip.
# Leave a key between the tips at 67.25 to show the change of
# hands. The last corner opens to the full-width lift on the beat.
for l in list(e.c.longs):
    if e.t(66.75) <= l.tick < e.t(67.75): e.c.longs.remove(l)
e.clear(66.75, 67.75)
for m, x, mid, tip in ((66.75, 12, 8, 12), (67, 4, 0, 3), (67.25, 8, 12, 8)):
    e.glide(4, (m, x), (m + 1/8, mid), (m + 1/4, tip), ex=True)
e.slide((67.5, 0, 4), (67.625, 4, 4), (67.75 - 2/384, 0, 4, False),
        (67.75, 0, 16), ex=True, air='AIR')

# 75.6875: a fresh tap on the right-moving tip catches the
# leaving fingers. At 87 the right hand lifts on all three
# doubles while the left follows the lower notes.
e.kind(75.6875, 6, 'CHR')
e.air(87.25, 13)
e.air(87.4375, 11)

# 107.5: all eight full-width traces pass under the initial
# gold strike. Hold through the pulses and lift at the end.
e.clear(107.5, 108)
e.hold(107.5, 107.75, 0, 16, ex=True, air='AIR')
save(e, 465, 31)
