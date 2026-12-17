"""バグ APPEND"""
from song import *
e = start()
# 21.5: the right hand flicks two keys at once, the left two more an 1/8 on; the draft counted the
# left one's inner key as the right hand's and kept one AIR of the pair. Both have theirs, as at 25.5.
e.air(21.5, 13, 'AUR')
# 32.75: from a plain TAP to the other edge and back, a trace every 0.04 s: swept along the floor,
# like the same sweeps at 34 and 35. A SLIDE from the TAP (draft), no AIR line.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(32.75)]
# 60 and 64: the hand leaving the curve sweeps back across the field.
# Four flicks in 60 ms are one motion, with no second head to hit.
e.swipe(60 + 17/64, 6, 'R')
e.swipe(64 + 17/64, 10, 'L')

# 76: the palms move in and back out after the crossing, then
# repeat from two taps. Give the shared centre flick to the left
# hand instead of holding only that side of the pattern.
for m in (76, 76.25):
    e.swipe(m + (1/32 if m == 76 else 0), 4, 'RRLL', head='FLK' if m == 76 else 'TAP')
    e.place(m + 1/16, 6, 5, 5)
    e.note(m + 1/32, 10).flick = 'L'
    for i in (3, 4): e.note(m + i/32, 10 if i == 3 else 12).flick = 'R'
save(e, 248, 31)
