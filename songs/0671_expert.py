"""怪獣になりたい EXPERT"""
from song import *
from draft import trail
e = start()

# 19.375: two short gold pickups move out on either side of
# the centre tap. Let each finger follow its guide, without
# rubbing across the incoming tap. Keep the faster chain at 12.
for m, x, mid, tip in ((19.375, 5, 3, 0), (19.5, 7, 9, 12)):
    e.cut(m, x)
    e.cut(m + 1/24, mid)
    e.cut(m + 1/12, tip)
    e.glide(4, (m, x), (m + 1/24, mid), (m + 1/12, tip), ex=True)

# 25: the second strip starts inside the wavering first one.
# 42: lift from the left accent over the right curve until the
# narrow left pickup. The empty loop at 44.5 has no ground traces.
e.long(25, 1).ex = True
e.line(42, 2, 43.5, 1)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(44.5): e.c.crushes.extend(trail(g))

# 51 and 53: the inner boundaries stay fixed. The original
# tap fans out just like the opposite strip, then both hands
# flick in the same direction. No repeated rub on held keys.
for m, x, way in ((51, 5, 'AUL'), (53, 8, 'AUR')):
    e.cut(m, x)
    e.clear(m + 1/8, m + 5/8, ('FLK',))
    e.slide(*((m + i/8, 8-w if x == 5 else 8, w)
              for i, w in enumerate((3, 4, 5, 7, 8))), air=way)

# 58.5 and 60.5: inward swipes beside the opposite lift.
# 80: four gold pickups alternating towards the centre. The
# last two-key traces also belong to the rightward sweep.
for m, end, way in ((58.5, 58.53125, 'L'), (60.5, 60.53125, 'R'),
                    (80, 80 + 1/12, 'L'), (80.125, 80.25, 'R'),
                    (80.25, 80 + 1/3, 'L'), (80.375, 80.46875, 'R')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(end) and n.kind in ('FLK', 'TAP'):
            n.kind, n.flick = 'FLK', way

# 77.875: drift towards the gold pickup in three small steps.
# 89.375 and 89.875: mirror the short outward strokes while
# the other hand lifts. Keep the real accents on the floor.
for m, x, mid, tip, w in ((77.875, 0, 3, 4, 5), (89.375, 8, 11, 12, 4)):
    e.cut(m, x)
    e.clear(m + 1/24, m + 1/8 + 1/384, ('FLK',))
    e.glide(w, (m, x), (m + 1/12, mid), (m + 1/8, tip), ex=m == 89.375)
for m in (79 + 1/6, 85, 89.875, 107.25, 108.25, 109.25):
    next(l for l in e.c.longs if l.tick == e.t(m)).ex = True

# 90: the guides meet on a shared centre trace, then return to
# their own sides. Give half of that trace to each hand.
m = 90 + 1/6
e.drop(m, 1)
e.clear(m, 90.375)
for x, turn in ((0, 4), (12, 8)):
    e.glide(4, (m, x), (90.25, turn), (90 + 1/3, x), ex=True)

# 104 and 106: carry the released hand straight across the
# five traces on a three-key strip. The landing at 104.5 has
# a trace head, so continue to its lift without a fresh hit.
for m, x, mid, tip in ((104, 0, 5, 13), (106, 13, 8, 0)):
    l = e.long(m + .25, x, end=True)
    e.drop(m + .3, 4 if m == 104 else 12)
    e.glide(3, (m + .25, x), (m + .35, mid), (m + .4, 13-mid), (m + .5, tip))
    l.points += e.c.longs.pop().points[1:]
    if m == 104:
        nxt = e.long(104.5, 14)
        l.points += nxt.points[1:]
        l.air = nxt.air
        e.c.longs.remove(nxt)
    else:
        l.air = 'AUL'

# 110: the last gold tap opens into two headless curves.
# Each hand starts on its half, both edges resume immediately.
e.cut(110, 8)
for l in e.c.longs:
    if l.tick == e.t(110):
        x = 0 if l.points[-1][1] == 0 else 8
        l.points[:1] = [(l.tick, x, 8, True), (l.tick + 2, *l.at(l.tick + 2), False)]
        l.ex = True

# 15, 16 and 19: hold both flicks up to the next chord.
for m, x, y in ((15.75, 0, 0), (15.75, 9, 9), (16.75, 0, 0), (16.75, 9, 11), (19.75, 0, 0),
                (19.75, 9, 9)):
    e.line(m, x, m+0.25, y)
# 20, 26, 34 and 64: hold both lifts through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((20.75, 0, None), (20.75, 9, 11), (26, 0, None), (26, 9, 9), (34, 0, None), (34, 9, 8),
                (64.5, 0, 4), (64.5, 8, None)):
    e.line(m, x, m+0.25, y)
# 35: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(35, 0, 35.375, 4)
# 65 and 66: the paired slide releases lead to a single wide hit. Keep
# both hands up to that beat.
for m in (65.75, 66.75):
    e.line(m, 0, m+0.25)
    e.line(m, 8, m+0.25, 8)
# 89: keep the right hand up from the flick to the next slide while the
# left takes the two taps.
e.line(89, 8, 89.375, 8)

# 74: the last trace opens to a full-width up. Lift on that tip,
# leaving 409 ms to separate for the left head and right accent.
e.air(74, 0)
save(e, 671, 32)
