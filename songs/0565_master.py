"""夏に透明 MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 4, 19, 23 and 31: strips that take turns, each struck by the hand
# on its side as the other one's ends next to it. Read as one
# strip they would send a hand across and back in no time. A
# key between the tips keeps every press.
for m, x, tip in ((4.25, 6, 5), (4.5, 9, 9), (19.375, 2, 5), (19.625, 2, 5), (23.375, 13, 9), (23.625, 13, 9), (31, 6, 5)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last, tip, 2, True)

# 11, 13 and 15: pairs up with a quarter empty after them.
# Both hands come down on the next pair.
for m in (11, 13, 15):
    for x in (0, 12):
        e.kind(m, x, 'CHR')
        e.line(m, x, m+.25, x)

# 14: a tap, then two traces on the same keys, the last one up.
# Held down, no rubbing; the hand stays up over two keys of the
# other one and lands on its own next key.
for m, x, w in ((14, 0, 5), (14.5, 11, 5)):
    e.cut(m, x)
    e.clear(m+.12, m+.26, ('FLK',), keys=(x, x+w))
    e.hold(m, m+.25, x, w)
    e.line(m+.25, x, m+.5, x)

# 25 and 29: one press in the middle, then two arms out of it.
# Half of the head a hand, gold.
for m in (25.5, 29.5):
    e.cut(m, 6)
    for arm in e.c.longs:
        if arm.tick == e.t(m):
            x = 5 if arm.points[-1][1] < 5 else 8
            arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+3, *arm.at(arm.tick+3), False)]
            arm.ex = True

# 35: the return along the guide ends on a flick to the left.
e.long(34.5, 0).air = 'AUL'

# 37.9: tap, then two traces 0.12 s apart towards the other
# hand's gold key. Slow enough to stay down.
e.cut(37.875, 0)
e.clear(37.9, 38.01, ('FLK',))
e.slide((37.875, 0, 5), (37.9375, 3, 5), (38, 5, 6), ex=True)

# 57-61: the melody alone, one trace at a time. Each goes the
# way the line moves; the draft turns them all outwards.
run = sorted((n for n in e.c.notes if n.kind == 'FLK' and n.tick > e.t(57)), key=lambda n: n.tick)
for i, n in enumerate(run):
    back, on = run[i-1] if i else None, run[i+1] if i+1 < len(run) else None
    if back and n.tick-back.tick <= 48 and back.cell != n.cell: way = n.cell-back.cell
    elif on and on.tick-n.tick <= 48: way = on.cell-n.cell
    else: way = -1
    n.flick = 'R' if way > 0 else 'L'

# 21: hold both lifts up to the next chord.
e.line(21, 5, 21.25, 4)
e.line(21, 8, 21.25, 9)
# 36: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(36, 11, 36.25, 11)
# 36: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((36.25, 0, 4), (36.5, 11, 8), (36.75, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 43 and 47: alternate the flicks over the rests, starting on the left.
for m, x, y in ((43, 0, 0), (47, 8, 11)):
    e.line(m, x, m+0.25, y)
# 43 and 47: carry the centre slide releases across the gaps to the
# next taps.
for m, x, y in ((43.375, 5, 8), (47.375, 5, 4)):
    e.line(m, x, m+0.125, y)
save(e, 565, 28)
