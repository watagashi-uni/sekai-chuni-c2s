"""人生 EXPERT"""
from song import *
from draft import guard
e = start()
# 11.4375: lift off both edges after the alternating zigzags
# and land together with the next phrase. Leave the right
# lift at 54 alone in the slow scroll.
e.line(11.4375, 1, 12, 1)
e.line(11.4375, 12, 12, 9)
# 100-102: left, right and left are three separate curves.
# Keep the pickups on adjacent keys, including the first
# one after the two right-hand taps at the end of 100.
# The last curve can catch the first 16th on the way out.
e.kind(102.0625, 5, 'CHR')

# 47.5625 and 76.4375: both real repeats land on moving tips after
# 81 ms. Keep the original rhythm and guard the two edge strikes.
e.kind(47.5625, 12, 'CHR')
e.kind(76.4375, 0, 'CHR')

# 1 and 5: hold both flicks through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((1, 0, None), (1, 12, 8), (1.5, 0, 4), (1.5, 12, None), (5, 0, 4), (5, 12, None),
                (5.5, 0, None), (5.5, 12, 8)):
    e.line(m, x, m+0.25, y)
# 15: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(15, 3, 15.25, 0)
# 16 and 20: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((16+11/24, 3, 0), (16+11/24, 9, None), (20+11/24, 3, None), (20+11/24, 9, 8)):
    e.line(m, x, m+7/24, y)
# 51, 52 and 53: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((51, 12, 8), (51.5, 0, 4), (52.25, 12, 12), (52.75, 0, 0), (53.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 74 and 75: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((74, 0, None), (74, 12, 8), (74.5, 0, 4), (74.5, 12, None), (75.5, 0, 0),
                (75.5, 12, None)):
    e.line(m, x, m+0.25, y)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 370, level=31)
