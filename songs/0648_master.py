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
save(e, 648, 31)
