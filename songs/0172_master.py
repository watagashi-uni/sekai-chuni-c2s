"""Happy Halloween MASTER"""
from song import *
e = start()
# m8, 10 and 13. Split the 83 ms repeats between fingers,
# keeping the simultaneous outer hits and their ups intact.
def pair(m, step, key, a, b, width=2):
    e.place(m+step/24, key, a, width)
    e.place(m+(step+1)/24, key, b, width)

for step in (5, 14):
    pair(8, step, 7, 5, 7)
    pair(10, step, 8, 9, 7)
for step in (14, 20):
    pair(13, step, 7, 5, 8, 3)

# m21. The two pulsing curves are played throughout. The
# right-hand double at 22.958 leads into a slide on the left.
# m30-31. Mirror the repeated note inside each pair of gold
# accents, moving the first hit in by one key for clearance.
pair(22, 23, 13, 12, 14)
pair(30, 14, 10, 8, 10)
pair(31, 14, 5, 6, 4)

# m51 and 53. Alternate the centre 24ths between the wide
# pairs. Keep the different starts of the two shakes at 51.5.
for m, step in ((51, 2), (51, 8), (53, 2)):
    pair(m, step, 7, 5, 8, 3)

# m57-58. Each step is hit twice on the way across. Put the
# two hits on adjacent keys, still touching the source step,
# then mirror the whole run. Keep the paired curves afterwards.
for step, key, x in ((2, 6, 6), (5, 9, 9), (8, 11, 12)):
    pair(57, step, key, x, x-2)
    pair(58, step, 15-key, 14-x, 16-x)

# m59. Each repeat grows wider. Give the tap to the left
# and the gold answer to the right, retaining the final up.
for i, w in enumerate((2, 3, 5, 8)):
    pair(59, 2+3*i, 7, 8-w, 8, w)

# 7 and 11: hold both flicks up to the next chord.
for m, x, y in ((7.75, 0, 0), (7.75, 11, 7), (11.75, 0, 5), (11.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 8 and 10: alternate the flicks over the rests, starting on the right.
for m, x, y in ((8.625, 12, 8), (10.625, 0, 4)):
    e.line(m, x, m+0.125, y)
# 34 and 38: bring both hands in from the outer releases to the
# narrower chord.
for m in (34+17/24, 38+17/24):
    e.line(m, 0, m+1/6, 0)
    e.line(m, 12, m+1/6, 8)
# 55: sustain the central flick over the rest and land on the tap.
e.line(55.75, 0, 56, 0)
save(e, 172, 31)
