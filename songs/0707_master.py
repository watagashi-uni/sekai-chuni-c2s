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
save(e, 707, 30)
