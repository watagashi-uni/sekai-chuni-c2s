"""レグルス MASTER"""
from song import *
e = start()
# 2-3: release the right hold first, then take the broad
# wave up to the left pickup. The right hand returns to its edge.
e.line(2.25, 8, 3.375, 8)
e.line(3, 5, 3.4375, 3)
e.line(3.5, 11, 3.9375, 8)

# 15 and 17: the outside tap travels into the trace-headed
# middle hold in 51 ms. Start once and keep the parked part.
for m, x in ((15.375, 0), (17.375, 11)):
    e.cut(m, x)
    e.clear(m, m+.05, ('FLK',))
    arm = e.long(m+1/32, 5)
    arm.kind = 'SLD'
    arm.points.insert(0, (e.t(m), x, 5, True))

# 16 and 18: the slow alternating traces turn inward by only
# one or two panels at a time. Do not rub beside the next
# opposite tap. Keep the attack and the inner relay of each arc.
for m, x, y in ((16.5, 0, 4), (16.625, 11, 7), (16.75, 0, 5),
                (18.5, 11, 7), (18.625, 0, 4)):
    e.cut(m, x)
    e.clear(m, m+.125+1/384, ('FLK',))
    e.glide(5, (m, x), (m+.0625, (x+y+1)//2), (m+.125, y))
# 19: both branches share one critical centre. Start with one
# half per hand, returning to the common width after two ticks.
for arm in e.c.longs:
    if arm.tick == e.t(19):
        x = 4 if arm.points[-1][1] == 0 else 8
        arm.points[:1] = [(arm.tick, x, 4, True), (arm.tick+2, 4, 8, False)]
        arm.ex = True

# 31-32, 56 and 60-61: the two 26 ms samples run together
# from the gold tap in one direction beside the lifting arm.
for n in e.c.notes:
    if n.kind == 'FLK':
        n.flick = 'L' if n.tick >= e.t(60) else 'R'

# 36 and 65: the lifted hand returns on its own side of the
# full-width trace branch. Keep the original fan after the
# first two ticks; a centre landing would cover the held hand.
for m, key, x in ((35.875, 11, 8), (64.875, 0, 0)):
    b = m+.625
    arm = e.long(b, x)
    arm.points[:1] = [(arm.tick, x, 8, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True
    e.line(m, key, b, key)

# 39 and 48: alternate hands on the middle lifts and return
# together to the next chord. 74: keep the left up to the end.
e.air(39.75, 5)
e.kind(39.875, 5, 'CHR')
e.line(39.875, 5, 40.25, 8)
for x, y in ((0, 0), (8, 9)):
    e.kind(48+2/3, x, 'CHR')
    e.line(48+2/3, x, 49, y)
e.line(74.75, 0, 75.25)
save(e, 423, 29)
