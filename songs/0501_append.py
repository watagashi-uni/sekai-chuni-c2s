"""Bad Apple!! feat.SEKAI APPEND"""
from song import *
e = start()
# 4-7.75 (the inner edges of the two slides at the sides shake faster and faster; the melody between
# them is for the thumbs) and 47 (one over the whole width that shakes, one that closes to the middle
# shaking): effects, kept as PJSK draws them.
# 72.25, 76.875: critical traces like those before and after them, rounded to 2 keys: 3 as well
e.kind(72.25, 11, 'CHR'); e.place(72.25, 11, 11, 3)
e.kind(76.875, 3, 'CHR'); e.place(76.875, 3, 3, 3)
# 80: the last note is a flick up over the whole width: both arms up and nothing after it
n = e.note(80, 8); n.kind, n.flick = 'CHR', ''
e.split(80, 1); e.air(80, 1, 'AUL'); e.air(80, 13, 'AUR'); e.burst(80)
save(e, 501, 31)
