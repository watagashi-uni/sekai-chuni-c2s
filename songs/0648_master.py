"""Life Will Change MASTER"""
from song import *
from draft import path, trail
e = start()
source = load_pjsk(sys.argv[1])

# m2-6 and 34: the gold tap is the attack of the headless
# strip. m36 and 38 have the same pulse but no judged end.
for m, x in ((2.75, 12), (4.75, 1), (6.75, 12), (34.75, 12)):
    e.cut(m, x)
    e.long(m, x).ex = True
for m, x in ((36.75, 1), (38.75, 12)):
    e.drop(m, x)

# m36-39: the alternating gold taps flash. m41 and 43: one
# full-width tap fans out to three actual side flicks. Trace
# the unjudged shapes without adding extra attacks or holds.
for m in (41, 43):
    e.drop(m, 7)
    e.drop(m, 7)
for g in source.longs:
    if (e.t(36.75) <= g.tick < e.t(40) or g.tick in (e.t(41), e.t(43))) and not g.head:
        e.c.crushes.extend(trail(g))

# m40: the mask is only ten ticks tall but scrolls at 8x.
# Follow the outer frame, both diamonds and the short strokes
# in between. None of the strokes has a playable head.
for g in source.longs:
    if e.t(40) <= g.tick < e.t(40)+10:
        if g.kind == 'GUIDE' and g.tick == e.t(40) and g.ex:
            continue
        for side in ((0, 1) if g.kind == 'SLD' else (.5,)):
            e.draw(*[(t/384, x + w*side) for t, x, w, _ in g.points],
                   color='YEL' if g.ex else 'GRY')

# m44: all four centre taps are separate. Keep the second
# leftward tip on the left four keys of its terminal trace,
# leaving the next two-key centre attack clear for the right.
l = e.long(44.125, 7)
l.points[-1] = (l.last, 3, 4, True)

# m45-47: the first head and the last up belong to one
# winding path. Keep each true lateral flick at a turn, as
# well as the separate gold taps that move across at m46.5.
# Each abrupt change of width takes just one tick.
e.c.longs[:] = [l for l in e.c.longs if not e.t(45.5) <= l.tick <= e.t(47)]
pts = []
for g in source.longs:
    if e.t(45.5) <= g.tick <= e.t(47):
        if pts:
            t, x, w, _ = pts[-1]
            pts[-1] = (t-1, x, w, False)
        pts.extend(path(g))
e.c.longs.append(Long('SLD', pts, ex=True, air='AIR'))

# m11-15, 21-23, 31-32, 47-48, 52 and 56: these accents
# really do cross the held strips. m49, 51 and 54 pair
# the side lift with separate flick traces, not extra ups.

# 11 and 24: carry the right-hand slide releases to the next taps while
# the left hand takes the long notes.
for m, x, y in ((11.625, 12, 13), (24.25, 12, 11)):
    e.line(m, x, m+0.25, y)
# 13: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.line(13+2/3, 3, 13+5/6)
e.line(13+2/3, 8, 13+5/6, 8)
# 14: carry the paired slide releases over the gap to the two new
# heads.
e.line(14+2/3, 5, 14.875, 3)
e.line(14+2/3, 11, 14.875, 9)
# 16 and 63: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((16.75, 0, 1), (16.75, 11, 9), (63.375, 0, 0), (63.375, 8, 11)):
    e.line(m, x, m+0.25, y)
# 33: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(33, 0, 33+5/24, 3)
# 47: both hands rise on the chord. Land the left on the slide and let
# the right finish in the air.
e.line(47.875, 0, 48.125, 5)
e.line(47.875, 9, 48.125)
save(e, 648, 31)
