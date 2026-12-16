"""六兆年と一夜物語 APPEND"""
from song import *
e = start()
# 30.75, 32.75: the scroll stops on the hit for half a bar: no plates there
# 32.75-33.5: three beats of nothing after it -> up, and down on the stair's first key
# (no plates at 33.5 either: they stood before the keys of the stair)
e.line(32.75, 1, 33.5); e.line(32.75, 14, 33.5, 14)
# 37: one big flick, then a note every two beats: left up, right answers
e.split(37, 1); e.air(37, 13, 'AUR'); e.line(37, 1, 37.75, 5)
# 80: the tempo falls to half before the last chorus: only its own keys, no plates
n = e.note(80.5, 8); n.kind, n.flick, n.air = 'CHR', '', 'AIR'; n.cell, n.width = 6, 4
for cell in (80.7656,): e.clear(80.76, 80.78)
e.kind(80.75, 4, 'CHR'); e.place(80.75, 4, 0, 8); e.place(80.75, 11, 8, 8)
e.air(80.75, 1, 'AUL'); e.air(80.75, 12, 'AUR')
# the last note: both arms up, a bar of the fading tempo, down
e.split(92.375, 1); e.air(92.375, 1, 'AUL'); e.air(92.375, 13, 'AUR'); e.burst(92.375)
save(e, 135, 35)
