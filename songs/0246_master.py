"""エイリアンエイリアン MASTER"""
from song import *
e = start()
# 8 and 12: let the raised hand meet the returning slide at
# the chord. Guard the new taps 99 ms off the moving tips here
# and in the fast alternations at 52-54.
for m, x in ((8.25, 7), (8.75, 12), (12.25, 5), (12.75, 0),
             (52.5625, 4), (53.0625, 4), (54.5625, 5)):
    e.kind(m, x, 'CHR')
for m, x, y in ((8, 11, 7), (8.5, 0, 0), (12, 0, 5), (12.5, 11, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 25: four ups step across the field in pairs. 35 and 43 have
# two short outward accents. The right-left pairs at 39 and 75
# also fit two wrist lifts at 197 ms; keep both directions.
for m, x in ((25.5, 13), (25.75, 4), (87.75, 8)):
    e.air(m, x)
for m in (35.625, 43.625):
    e.air(m, 0, 'AUL')
    e.air(m, 8, 'AUR')
for m in (39.125, 39.5, 75.125, 75.5):
    for x in (1, 9):
        e.air(m, x, 'AUR')
# 59: the left lift splits the two right flicks.
e.air(59.625, 9, 'AUR')

# 28-29: hold the free arm above its own edge while the other
# traces the square wave. 32 and 40 turn back to opposite loops.
for m, x in ((28, 0), (28.5, 12), (29, 0), (29.5, 12)):
    e.line(m, x, m+.25, x)
for m, y in ((32, 0), (40, 12)):
    e.long(m+.25, y).ex = True
    e.line(m, 4, m+.25, y)

# 45 and 55: both arms come back together from paired releases.
# 66: the outside arc stays raised until the wide left accent.
for m, a, b in ((45.5, 0, 11), (55.75, 0, 7)):
    e.line(m, a, m+.25, 0)
    e.line(m, b, m+.25, 12 if m == 45.5 else 7)
e.line(66.875, 13, 67.125)

# 16-19: sustain the slide releases over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((16.125, 8, 12), (16.625, 4, 0), (17.125, 12, 12), (17.625, 0, 0), (18.125, 4, 0),
                (18.625, 8, 12), (19.125, 0, 4)):
    e.line(m, x, m+0.25, y)
# 20 and 24: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((20, 0, 3), (24, 11, 9)):
    e.line(m, x, m+0.1875, y)
# 56: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(56.75, 12, 57.0625, 11)
save(e, 246, 29)
