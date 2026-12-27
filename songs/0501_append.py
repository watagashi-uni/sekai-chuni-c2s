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

# 74 and 78: the last two traces run right in 54 ms. Keep
# the independent left brush and the later right-hand tap.
e.flick(74-1/32, 11, 'R')
e.flick(78-1/32, 7, 'R')

# 37: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(37.5, 1, 37.75, 0)
# 44 and 45: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((44, 8, 8), (44.25, 0, 0), (45, 0, 4), (45.25, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 501, 31)
