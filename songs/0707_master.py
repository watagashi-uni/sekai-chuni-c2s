"""さいたま2000 MASTER"""
from song import *
e = start()
# 1-3: one straight widening guide under 64 quantized traces. Light
# the four integral intermediate widths on their nearest trace beats.
e.drop(1, 6)
e.slide(*[(1 + round(i * 64/5)/32, 5-i, 6+2*i) for i in range(6)])

# 53 and 57: four real taps start separate short left glides. Each
# hand moves only one or two keys per eighth. Keep the middle traces as
# steps instead of rubbing between taps. None of the starts is an up.
# The last glide at 57 is already there and ends before the speed jump.
for m in (53, 57):
    e.c.lines = [line for line in e.c.lines if line.points[0][0] != e.t(m + .25)]
    e.clear(m, m + 1 if m == 53 else m + .875)
    for i, (a, b, c) in enumerate(((12, 11, 9), (5, 4, 3), (9, 8, 7), (3, 1, 0))):
        if i == 3 and m == 57:
            continue
        t = m + i/4
        e.glide(4, (t, a), (t + .125, b), (t + .25, c))
e.cut(54, 0)

# 79-80: strike the three full-width gold taps on the free side.
# A wide hand following the last pinch can brush key 3 just before
# the left tap 75 ms later, so protect that tap without moving it.
e.kind(80.3125, 1, 'CHR')

# 9: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(9.75, 0, 10, 4)
e.line(9.75, 12, 10)
# 11, 13 and 15: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((11.75, 0, 4), (13.75, 12, 8), (15.75, 0, 4)):
    e.line(m, x, m+0.375, y)
# 26-32: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((26.25, 11, 8), (26.75, 3, 3), (28.25, 3, 5), (28.75, 11, 11), (30.25, 12, 8),
                (30.75, 1, 5), (32.25, 1, 5), (32.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 42-47: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((42.75, 12, 11), (43.75, 0, 0), (46.75, 0, 0), (47.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 44: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(44.75, 12, 45, 11)
save(e, 707, 30)
