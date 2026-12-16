"""オペラ！スペースオペラ！ APPEND"""
from song import *
e = start()
# 75-78: a guide that sways beside three slides, with a trace every 0.3 s: the hand is led along it and never
# swipes, so it is a slide with those as its nodes. Where it turns (76, 77) the hands change sides, so a
# new one starts there, an ExTAP.
for k in range(3):
    cells = ((9, 8, 7, 5, 4), (4, 5, 7, 8, 9))[k % 2]
    for i in range(5 if k == 2 else 4): e.cut(75 + k + i / 4, cells[i] + 1)
    e.slide(*((75 + k + i / 4 - (6 / 384 if i == 4 and k < 2 else 0), cell, 3) for i, cell in enumerate(cells)), ex=k > 0)
# 99.5: from a TAP over a guide with narrow traces 0.08 s and a key and a half apart: the hand slides, it does not lift.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(99.5)]
e.cut(99.5, 3); e.cut(99.875, 11)
e.slide(*((99.5 + i / 16, cell, 2) for i, cell in enumerate((3, 4, 6, 7, 8, 10, 11))), ex=True)
save(e, 450, 31)
