"""おどロボ MASTER"""
from song import *
from draft import drawing
e = start()
# 1, 6 and 17: the flashes inside the floor notes have no
# input. Draw the opening shapes, four pulses and large cross
# once, even where the same source guide has several layers.
for m in (1, 6, 17):
    group = [g for g in e.source.longs if g.kind == 'GUIDE'
             and e.t(m) <= g.tick < e.t(m+1)]
    for z in drawing(group, 'YEL', e.source.seconds(1)-e.source.seconds(0)):
        if z not in e.c.crushes:
            e.c.crushes.append(z)

# 9: the second loop starts with a separate right hand.
# Leave a panel between its head and the other hand's tip.
arm = e.long(9, 5)
arm.points[-1] = (e.t(9.25), 4, 3, True)
e.kind(12.5625, 0, 'CHR')

# 42: return the two ups to the middle hit and its right echo.
for x, y, b in ((0, 5, 42.625), (12, 9, 42.75)):
    e.kind(42.375, x, 'CHR')
    e.line(42.375, x, b, y)

# 44: slide out from both critical hits through the traces
# into the two moving curves. The centre overlap is original.
e.clear(44, 44.03)
for x, y in ((3, 0), (8, 11)):
    arm = e.long(44+1/32, y)
    arm.points.insert(0, (e.t(44), x, 5, True))
    arm.ex = True

# 47: the two offbeat taps sit partly over the wide pictures.
# Take the free half of each with the other hand.
# 50 and 93: the chord can lift together before the next strike.
e.long(50.875, 0, end=True).air = 'AIR'
e.air(93.75, 12, 'AUR')

# 62-64: the small shifts beside the taps lose the final flick
# on a continuous motion. Keep a straight edge and a relay.
for m, x, y in ((62.125, 12, 8), (64.125, 0, 4)):
    e.clear(m, m+.13)
    e.slide((m, x, 4), (m+.0625, (x+y)//2, 4), (m+.125, y, 4))
e.drop(63.625, 5)
e.slide((63.625, 5, 4), (63.675, 3, 4), (63.75, 0, 4))

# 69-75: the outward pairs cover five lanes in 52 ms. They
# play in a single stroke back out from the tip. At 77-78
# the same gesture runs across the wide flash in the slide.

# 90: the two hands dart into the centre in alternation.
# Carry each return through its next trace-headed arc, keeping
# all the stationary beats, original curves and final side lifts.
e.clear(90, 90.5)
e.drop(90, 11)
for m, x in ((90, 0), (90.125, 11)):
    arm = e.long(m+1/32, 5)
    arm.points.insert(0, (e.t(m), x, 5, True))
    if x:
        arm.points.insert(0, (e.t(90), x, 5, True))
    tail = e.long(m+.25+1/32, 5)
    arm.points.extend(tail.points)
    arm.air = tail.air
    e.c.longs.remove(tail)

# 31 and 43: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((31, 12, 9), (31.5, 0, 0), (43.75, 0, 3)):
    e.line(m, x, m+0.25, y)
# 37 and 38: alternate the hold releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((37.25, 12), (37.75, 0), (38.25, 12)):
    e.line(m, x, m+0.25, x)
# 44 and 68: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((44.625, 11, 8), (68.75, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 51: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(51, 0, 51.25, 0)
# 51: alternate the slide releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((51.25, 9, 9), (51.5, 0, 0), (51.75, 9, 11)):
    e.line(m, x, m+0.25, y)
# 52: the paired lifts lead to a single wide hit. Keep both hands up to
# that beat.
e.line(52.75, 0, 53)
e.line(52.75, 11, 53, 11)
save(e, 461, 29)
