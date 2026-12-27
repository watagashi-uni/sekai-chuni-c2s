"""ÅMARA(大未来電脳) MASTER"""
from song import *
e = start()
# 10.5, 11.5, 27.25 and 28.25: four flicks alternate as the usable
# span contracts towards one edge. Follow the arrow with that hand.
# At 115 BPM each hand has 261 ms before its next lift.
for m, right in ((10.5, True), (11.5, False), (27.25, False), (28.25, True)):
    for i in range(4):
        way = ('AUL', 'AUR') if right else ('AUR', 'AUL')
        e.air(m + i/16, 14 if right else 1, way[i % 2])

# 8 and 24.75: the centre taps sit on the flashing strip. Keep them
# and the strikes over each stepped slide at 14-19, 31-33 and 63-68.
# 42.75-48.75: keep the rapid exchanges throughout the BPM ramp.
# 70-75: the wide taps over the zigzags support the held hand.
# The two paths at 75.6875 keep the full final shake and taper.

# 58-61: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((58.25, 0, 5), (59.25, 0, 3), (60.25, 11, 8), (61.25, 11, 8)):
    e.line(m, x, m+0.125, y)
# 69-73: alternate the flicks, starting on the left. Leave the offbeats
# to the opposite hand.
for m, x, y in ((69.9375, 0, 0), (70.3125, 8, 11), (71.25, 0, 5), (71.4375, 8, 11), (71.8125, 0, 0),
                (72.75, 11, 8), (72.9375, 0, 0), (73.3125, 8, 11)):
    e.line(m, x, m+0.1875, y)
# 74: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((74.25, 0, 5), (74.4375, 8, 11), (74.8125, 0, 0)):
    e.line(m, x, m+0.1875, y)
save(e, 285, 34)
