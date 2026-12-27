"""気まぐれメルシィ MASTER"""
from song import *
e = start()
# m10 and 92-94. The outside hand has 375 ms between its
# own flick and the final double lift. Keep those two and
# leave only the intervening pair on the ground.
for m in (10, 92, 93, 94):
    e.air(m+.625, 2 if m == 93 else 14, 'AUL' if m == 93 else 'AUR')

# m34.25. Both pairs ask both hands to lift just 188 ms
# apart. Keep both hits down on the first, as at m21 and 31.
e.air(34.25, 1, '')

# m36, 40, 70 and 74. Keep the short edge holds separate
# and lift on their ends with the other hand in the middle.

# m50. Keep the three outer lifts on the chords, with the
# centre pickups down. Left is free for the last centre up.
e.air(50, 14)
e.air(50.125, 7, '')
e.air(50.5, 14)

# m51 and 85: the gold accents lead into the same three-beat
# break. Lift for two beats, first both sides, later the centre.
for key in (1, 14):
    e.line(51, key, 51.5)
e.line(85, 8, 85.5)

# 48, 51, 66, 67 and 85: keep both hands up from the lifts to the next
# pair of hits.
for m, x, y in ((48.25, 0, 0), (48.25, 12, 12), (51.75, 0, 0), (51.75, 9, 8), (66.625, 0, 3),
                (66.625, 11, 8), (67.75, 0, 5), (67.75, 11, 8), (85.75, 0, 0), (85.75, 8, 8)):
    e.line(m, x, m+0.25, y)
# 64 and 65: keep both hands up from the lifts to the next pair of
# hits.
for m in (64.25, 64.75, 65.25):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 9, m+0.25, 9)
save(e, 281, 31)
