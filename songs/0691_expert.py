"""0.0000034 EXPERT"""
from song import *
from draft import path, trail
e = start()
guides = [g for g in e.source.longs if g.kind == 'GUIDE']

# 17-18: carry the wide trace in to the middle and out
# to the right, then turn back twice at full speed. Keep
# the other hand's two strikes and the widening left lift.
e.clear(17.25, 18.75 + 1/384)
e.slide((17.25, 9, 7), (17.5, 7, 6), (17.75, 4, 7), (18, 9, 7),
        (18.125, 12, 4), (18.25, 7, 4), (18.375, 12, 4))
e.glide(4, (18, 0), (18.0625, 3), (18.125, 5), ex=True)
e.slide((18.375, 0, 5), (18.5625, 4, 9), (18.75, 0, 5), ex=True, air='AUL')

# 24, 50, 64-68, 104 and 119: the guides are ground
# gestures. Keep the return corners at 65 and 68, both
# real up traces at 24 and 51 and the crossing at 119.
for line in e.c.lines:
    g = next(g for g in guides if g.tick == line.points[0][0])
    m = g.tick/384
    pts = path(g)
    e.cut(m, pts[0][1])
    e.cut(g.last/384, pts[-1][1])
    if m in (65.75, 68.75):
        x, y = (12, 7) if m == 65.75 else (0, 5)
        e.glide(4, (m, x), (m + .125, y), (m + .25, x))
    elif m == 119.5:
        e.glide(4, (m, 12), (119.625, 8), (119.75, 4), (119.875, 0), ex=True)
    else:
        e.c.longs.append(Long('SLD', pts, air='AIR' if m in (24.5, 50.75) else ''))
e.c.lines.clear()

# 27: both crossing strips turn on their tips. Follow
# each guide with the same hand and no second pickup.
e.clear(27, 27.75 + 1/384)
for k, turns in ((1, [(27.25, 8), (27.5, 3), (27.75, 11)]),
                 (9, [(27.25, 1), (27.5, 9)])):
    l = e.long(27, k, end=True)
    l.points.extend((e.t(m), x, 5, True) for m, x in turns)

# 39, 70 and 72: the lifts last through the breaks and
# land on the next pair or the next full-width head.
for k in (2, 12): e.line(39, k, 39.75, k)
for m, k in ((70.5, 3), (72, 7)):
    e.line(m, k, m + .75, 7)
    e.long(m + .75, 7).ex = True

# 79: a single upward trace in the rest, no sideways run.
n = e.note(79.875, 7)
n.kind, n.flick, n.air = 'CHR', '', 'AIR'
# 91: two short inward brushes underneath the opposite lifts.
# 95-96 and 98-99: four separate fast one-way sweeps per side.
# Keep the two-key traces within the gestures and let the
# other hand pick up the centre strip on the last pass.
for n in e.c.notes:
    m = n.tick/384
    if 91.5 < m < 91.6 or 91.875 < m < 91.95:
        n.flick = 'L' if m < 91.6 else 'R'
    if 95 <= m <= 96.25 or 98.5 <= m <= 99.75:
        n.kind, n.flick = 'FLK', 'L' if m < 97 else 'R'
for m in (96 + 1/12, 99 + 7/12): e.long(m, 7).ex = True

# 104-106: continue each bend through its own slow drift,
# then alternate the short strokes. Keep the pickups clear
# of the next tip instead of rubbing across a fresh tap.
e.clear(104.75, 105.25)
e.clear(105.5 + 1/384, 106.25)
for m, x, mid, tip, air in ((104.75, 5, 3, 0, 'AUL'), (105.5, 7, 9, 12, '')):
    l = e.long(m, x, end=True)
    l.points += [(e.t(m + .125), mid, 4, True), (e.t(m + .25), tip, 4, True)]
    l.air = air
for m, x, mid, tip in ((105.75, 5, 3, 0), (105.875, 7, 8, 10),
                       (106, 5, 4, 2), (106.125, 7, 9, 12)):
    e.glide(4, (m, x), (m + 1/16, mid), (m + 1/8, tip), ex=m in (105.75, 106.125))
e.cut(106.25, 12)

# 66-69, 112 and 115: protect the returning taps after the tips.
for m, k in ((66 + 1/12, 11), (67 + 7/12, 5), (69 + 1/12, 0),
             (112.1875, 11), (115.0625, 11)):
    e.kind(m, k, 'CHR')
# 137 and 140: keep the full three-key width at the outside
# of each short sweep so one continuous motion carries both flicks.
e.place(137 + 7/12, 3, 2, 3)
e.place(140 + 9/16, 11, 11, 3)

# 145: the last two gold hits are instants. Draw the fading
# guides after them without requiring either hand to stay.
for g in guides:
    if g.tick >= e.t(145): e.c.crushes.extend(trail(g))

# 15: keep the left hand up from the flick to the next hold while the
# right follows the long note.
e.line(15, 0, 15.25, 3)
# 23: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(23.75, 9, 24.25, 12)
# 56 and 80: hold both lifts up to the next chord.
for m, x, y in ((56.25, 1, 5), (56.25, 8, 12), (80.25, 0, 0), (80.25, 9, 12)):
    e.line(m, x, m+0.25, y)
# 73: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(73.5, 11, 74, 11)
# 83: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(83.625, 8, 84, 8)
# 86, 87 and 88: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((86.25, 0, 3), (87, 9, 8), (88.5, 3, 4)):
    e.line(m, x, m+0.25, y)
save(e, 691, 31)
