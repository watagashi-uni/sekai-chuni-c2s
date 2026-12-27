"""オペラ！スペースオペラ！ APPEND"""
from song import *
e = start()
# 29-30: one hand follows five plain traces in a shallow arc,
# the other taps beside it every eighth. Mirror the two turns
# and give the finger on the moving side a single gold head.
grounded = e.ground(29.25, 30.25)
assert grounded == [29.25, 30.25]

# 75-78: a guide that sways beside three slides, with a trace every 0.3 s: the hand is led along it and never
# swipes, so it is a slide with those as its nodes. Where it turns (76, 77) the hands change sides, so a
# new one starts there, an ExTAP. Mirror the strokes on the quarter
# notes at a key per step, keeping the six ticks for the change of hands.
for k in range(3):
    cells = ((9, 8, 7, 5, 4), (4, 5, 7, 8, 9))[k % 2]
    for i in range(5 if k == 2 else 4): e.cut(75 + k + i / 4, cells[i] + 1)
    e.slide(*((75 + k + i / 4 - (6 / 384 if i == 4 and k < 2 else 0),
               8 - i if k != 1 else 4 + i, 4) for i in range(5)), ex=k > 0)
# 99.5: from a TAP over a guide with narrow traces 0.08 s and a key and a half apart: the hand slides, it does not lift.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(99.5)]
e.cut(99.5, 3); e.cut(99.875, 11)
e.slide(*((99.5 + i / 16, 4 + i, 2) for i in range(7)), ex=True)

# 33 and 35: the gold pair alternates which hand swipes inward.
# The wide traces move together in 76 ms. Keep the other gold key.
for m in (33, 33.5, 35.25, 35.75): e.swipe(m, 12, 'L', head='CHR')
for m in (33.25, 33.75, 35, 35.5): e.swipe(m, 1, 'R', head='CHR')

# 3: carry both flicks to the left in parallel across the rest.
e.line(3.875, 4, 4.125, 0)
e.line(3.875, 12, 4.125, 8)
# 4: both hands rise on the chord. Land the right on the hold and let
# the left finish in the air.
e.line(4.75, 0, 5)
e.line(4.75, 8, 5, 12)
# 21 and 23: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((21.5, 0, 3), (23.5, 11, 9)):
    e.line(m, x, m+0.25, y)
save(e, 450, 31)
