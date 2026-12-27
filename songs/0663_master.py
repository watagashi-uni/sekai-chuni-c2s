"""ヴィーナス MASTER"""
from song import *
from draft import approach
e = start()

# 0: each short hold feeds a small turn, one becoming the long
# right hold and the other releasing left. No regrab on the trace head.
e.clear(.125, 1.01, ('FLK',))
e.c.crushes = [z for z in e.c.crushes if z.tick >= e.t(1)]
e.drop(0, 11)
e.drop(.25, 10)
e.drop(.75, 3)
e.slide((0, 11, 2), (.125, 11, 2), (.1875, 8, 3), (.25, 9, 3), (1, 9, 3))
e.slide((.75, 3, 2), (.875, 3, 2), (.9375, 5, 3), (1, 4, 3), air='AUL')

# 19-23, 31-39, 57-62 and 69-79: start the contact head on the
# actual strike. Only remove the traces on the route to this head.
def enter(m, key, target, ticks=8, lift=False):
    n = e.note(m, key)
    l = e.long(m + ticks/384, target)
    e.cut(m, key)
    if ticks > 8: e.clear(m + .005, m + ticks/384)
    l.kind, l.ex = 'SLD', n.kind == 'CHR'
    l.points.insert(0, (e.t(m), n.cell, n.width, True))
    if lift: l.air = n.air

# 19-23: the four real attacks join one by one as the curves overlap.
# Keep each complete path, sharing the final up flick and outward swipes.
for m, k, y in ((19.5, 6, 2), (20.75, 8, 13), (22.25, 6, 2)):
    enter(m, k, y, 32)
e.kind(20.25, 9, 'CHR')
e.line(20.25, 9, 20.625, 13)

# 31-39: each pair moves together in 26 ms. On single pickups the
# other hand comes straight out of the previous hold across one trace.
e.line(31, 6, 31.5, 1)
for m, k, y, d in ((31.875, 13, 9, 'L'), (34.875, 2, 6, 'R'),
                    (37.875, 2, 6, 'R'), (61.875, 2, 6, 'R')):
    enter(m, k, y)
    n = e.note(m + 1/48, 1 if d == 'L' else 13)
    n.kind, n.flick = 'FLK', d
for m in (33.375, 36.375):
    enter(m, 5, 2)
    enter(m, 13, 8)
enter(39.375, 1, 6)
enter(39.375, 9, 13)
e.note(40.515625, 4).flick = 'R'  # 40.5: the gold hand sweeps right.

# 42: the single full-width attack is divided between both hands. Keep
# both sides of the opening figure and the original centre closure.
e.cut(42, 8)
for l in e.c.longs:
    if l.tick == e.t(42):
        x = 0 if l.at(e.t(42.375))[0] < 8 else 8
        i = next(i for i, p in enumerate(l.points) if p[0] == e.t(42.375))
        l.points[:i+1] = approach(l.points[:i+1], x, 8, e.c.notes)
        l.ex = True

# 54: the wide up trace ends the growing doubles. Let it rise over
# the empty measure and land on the first right tap.
e.cut(54, 7)
e.add('CHR', 54, 0, 16)
e.line(54, 7, 55, 13)

# 57 and 60: toward the new edge, the opposite tap also sweeps in.
enter(57.375, 8, 13)
enter(60.375, 6, 1)
e.note(57.375 + 1/48, 6).flick = 'R'
e.note(60.375 + 1/48, 9).flick = 'L'

# 62.5: send both hands right, one from the live curve and one
# from a real left attack. Hold these separate through the double lift.
enter(62.5, 1, 6)
def carry(m, key, next_m, next_key):
    a, b = e.long(m, key, end=True), e.long(next_m, next_key)
    a.points.extend(b.points)
    a.air = b.air
    e.c.longs.remove(b)
carry(62.5, 8, 62.5 + 1/48, 13)

# 64: follow the released tip back inwards to the trace head, letting
# the other hand lift. The later gold taps also travel in one direction.
e.cut(64 + 1/48, 10)
carry(64, 12, 64 + 1/24, 6)
e.note(64 + .5 + 1/48, 4).flick = 'R'

# 69-73: start each short outward stroke in the centre and keep the
# other hand's repeated strikes over the edges of the strips.
for m in (69.75, 71.25, 72.75):
    for j in range(3):
        left = (j % 2 == 0) != (m == 71.25)
        enter(m + j/4, 7, 1 if left else 13, 16)

# 76, 88: the wide left curves take the actual gold attacks. Both
# traces after each release are a left swipe from the right accent.
for m in (76, 88):
    enter(m, 1, 5, 16)
    for n in e.c.notes:
        if e.t(m + .5) < n.tick < e.t(m + .55) and n.kind == 'FLK': n.flick = 'L'

# 78-79: lift on the first right tap and move the three central flicks
# out to the edge holds. Release each hand before taking it off the keys.
e.air(78.625, 10, 'AUR')
for m, y in ((78.75, 1), (79, 13), (79.25, 1)): enter(m, 6, y, 18, lift=True)

# 97-101: land in the left corner and follow the guide to the long
# right taper. The final left pickup is a contact head as well.
e.clear(98, 98.1875, ('FLK',))
l = e.long(98.1875, 12)
l.points[:0] = [(e.t(98), 0, 4, True), (e.t(98.09375), 4, 6, True)]
l.ex = True
e.long(101.15625, 8).ex = True
e.kind(97.375, 3, 'CHR')
e.line(97.375, 3, 98, 1)
e.line(97.375, 12, 98)

# 18.75 and 63.375: follow the short guide off each tap into
# the middle, keeping the other hand's chord or slide.
e.flow(18.75, 18.78125)
e.flow(63.375, 63.40625)

# 7: carry the right flick inwards to the next slide.
e.line(7.25, 11, 7.5, 8)
# 8-16: open out from the paired lifts to the next chord.
for m in (8.5, 10, 14.5, 16):
    e.line(m, 3, m+0.25, 0)
    e.line(m, 9, m+0.25, 12)
# 13, 88 and 89: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((13.25, 1, 3), (88.875, 12, 9), (89.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 27: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(27, 1, 27.25, 4)
e.line(27, 8, 27.25)
save(e, 663, 30)
