"""Bad Apple!! feat.SEKAI APPEND"""
from song import *
e = start()
# 4-7.75 (the inner edges of the two slides at the sides shake faster and faster; the melody between
# them is for the thumbs) and 47 (one over the whole width that shakes, one that closes to the middle
# shaking): effects, kept as PJSK draws them.
# 62: two independent one-lane stairs run all the way to the right.
# The second starts back on the far left. Keep both sweeps and point
# even the first half of each along the motion.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(62) < n.tick < e.t(63): n.flick = 'R'
# 72.25, 76.875: the two critical traces land on two-key spans.
# Keep the draft TAPs at those boundaries to avoid extending either edge.
# 80: the last note is a flick up over the whole width: both arms up and nothing after it
n = e.note(80, 8); n.kind, n.flick = 'CHR', ''
e.split(80, 1); e.air(80, 1, 'AUL'); e.air(80, 13, 'AUR'); e.burst(80)
save(e, 501, 31)
