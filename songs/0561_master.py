"""プロトディスコ MASTER"""
from song import *
e = start()
# m23: lift the right hand on the first and last of the four
# side flicks, with left taking the following broad up.
e.air(23 + 7/12, 8, 'AUR')

# m38: the slide and the hold end together to the right.
# Keep both lifts and the next double at m39, leaving the
# intervening left pair down (214 ms on either side).
e.long(38.5, 7).air = 'AUR'
e.air(38.875, 7, '')

# m36-37, 52-54 and 60-62: the wide hits and short strips
# across the moving slides are also there in PJSK.

# m48-50 and 56-58: the tap reaches the next strip through
# a trace in 36 ms. Follow it from the tap instead of striking
# twice. On the return the two traces sweep inwards while the
# other hand lifts outwards. Keep both steps of that swipe.
for m in (48, 49, 50, 56, 57, 58):
    right = m % 2 == 0
    mid = 8 if right else 3
    e.cut(m+.5, 7)
    l = e.long(m + .5 + 1/48, 12 if right else 1)
    l.kind = 'SLD'
    l.points[:0] = [(e.t(m+.5), 5, 6, True), (e.t(m+.5)+4, mid, 5, False)]
    if m not in (50, 58):
        way = 'L' if right else 'R'
        e.add('FLK', m + .875 + 1/96, mid, 5)
        for d in (4, 8):
            e.note(m+.875+d/384, mid if d == 4 else 7).flick = way

# m54 and 62: the headless undulating branch shares the
# attack with the short strip. m68.75 has the same split.
# The two strips at m64 keep all their six-tick pulses in slow motion.
for l in e.c.longs:
    if (l.tick in (e.t(54), e.t(62)) and l.last-l.tick == 336 or
            l.tick == e.t(68.75) and l.points[-1][1] == 9):
        l.ex = True

# m65-70: each gold tap starts the matching headless arc.
for m in (65.5, 66.5, 69.5, 70.5):
    e.cut(m, 7)
    e.long(m, 7).ex = True

# m71-72: the flicks on separate keys immediately outside
# the lifted tap are real. Keep those FLKs with the side AIR.
# m38.5: the arc has just passed through the hold head.
# Keep its gold pickup and lift both hands at m38.75.
e.long(38.5, 7).ex = True

# 15: sustain the central slide release over the rest and land on the
# tap.
e.line(15.125, 7, 15.625, 7)
# 16: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((16, 11), (16.5, 0)):
    e.line(m, x, m+0.25, x)
# 20: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x in ((20, 0), (20.5, 11)):
    e.line(m, x, m+0.25, x)
save(e, 561, 31)
