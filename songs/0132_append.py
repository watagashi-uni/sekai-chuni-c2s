"""「１」 APPEND"""
from song import *
e = start()
# 13.5-14.25: the first trace sits on the returning slide's tail.
# The next three alternate sides beside separate taps. Keep the three FLKs.
# 16.5-17.25: two trace columns step to the right, so the first plain
# trace goes right along with the rest even on the left half.
e.note(16.5, 5, ('FLK',)).flick = 'R'
# 26.875, 28.875: a pair of traces sweeps into the outside hold with
# only 0.025 s to spare. Catch the swipe with a yellow head.
for m, key in ((26.90625, 12), (28.90625, 0)):
    e.long(m, key).ex = True
# 35-37: a critical tap, a trace six ticks later, then the hold another
# six ticks later. Slide from the tap through the trace and settle on
# the held keys. Keep the original hold head as a visible node.
for m, a, b, c in ((35.875, 8, 11, 12), (36.875, 4, 1, 0), (37.875, 12, 9, 8)):
    e.cut(m, a)
    e.cut(m + 6/384, b)
    l = e.long(m + 12/384, c)
    l.kind, l.ex = 'SLD', True
    l.points[:0] = [(e.t(m), a, 4, True), (e.t(m) + 6, b, 4, False)]
# 49.75, 50.75: two fingers hold the right pair while the wide taps
# overlap both. Keep the taps and both full holds, as in PJSK.
# 55.25: three critical taps start four headless slides. The middle tap
# starts both branches together. Keep the crossing and all four tails.
for key in (0, 5, 12):
    e.cut(55.25, key)
for l in e.c.longs:
    if l.tick == e.t(55.25):
        l.ex = True

# 21: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(21, 0, 21.1875)
e.line(21, 11, 21.1875, 9)
# 27, 29 and 46: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((27.875, 11, 11), (29.875, 0, 1), (46.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 39: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(39, 11, 39.25, 9)
save(e, 132, 28)
