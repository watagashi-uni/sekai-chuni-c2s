"""ボトルケーキ MASTER"""
from song import *
e = start()

# 37-40: the strip steps aside on every beat, and the other hand
# flicks the keys it has just left. The step came two ticks after
# the beat, so the tap lay on the strip: it steps on the beat.
for m, x in ((37, 5), (38, 8), (39, 2), (39.5, 10)):
    arm = e.long(m, x); p = arm.points
    for i in range(1, len(p)-1):
        if p[i][0] % 96 == 0 and p[i+1][0] == p[i][0]+2: p[i], p[i+1] = (p[i][0]-2, *p[i][1:]), (p[i][0], *p[i+1][1:])

# Both hands are flicked off the full field and the bar is empty: they
# stay up, each to its own next key. 28: the stair comes down
# from the right, so that hand lands first.
S = 1/384
e.line(8.4427, 2, 9, 6); e.line(8.4427, 13, 9, 13)
e.line(12.4427, 13, 12.8177, 13); e.line(12.4427, 2, 12.875, 6)
e.line(28.125, 13, 28.5, 14); e.line(28.125, 2, 28.6927, 4)
e.line(48.125, 2, 48.75, 6); e.line(48.125, 13, 48.8177, 9)

# 6: sustain the central flick over the rest and land on the tap.
e.line(6.75, 7, 6.875, 5)
# 7: keep the left hand up from the flick to the next hold while the
# right follows the long note.
e.line(7, 0, 7.125, 0)
# 8 and 12: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((8, 8, 13), (12, 0, 0)):
    e.line(m, x, m+0.25, y)
# 19 and 20: hold both slide releases up to the next chord.
for m, x, y in ((19, 0, 0), (19, 8, 11), (20, 0, 0), (20, 8, 8)):
    e.line(m, x, m+0.25, y)

# 49.625: two full-width ups close the phrase after a 409 ms gap.
# Alternate hands so neither has to lift twice in 152 ms.
e.air(49.625, 0)
save(e, 394, 28)
