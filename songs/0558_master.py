"""のだ MASTER"""
from song import *
from draft import trail
e = start()
# 12 and 20: two tiny unjudged flashes inside the held pair.
# Keep their outlines, like the lettering at 18 and 22.
for g in e.source.longs:
    if g.kind == 'SLD' and not g.head and not g.end and g.tick//384 in (12, 20):
        e.c.crushes.extend(trail(g))

# 18 and 22: the middle of each brush is crossed in 13 ms.
# Keep both flicks and let the wider middle cover the crossing.
e.place(18.25 + 1/128, 4, 4, 4)
e.place(22.25 + 1/128, 10, 8, 4)

# 23-24: all three full-width layers have the same edges.
# Only the first has a real start. Show the two trace heads
# and the last pulse as relays on that single taper.
l = e.long(23.625, 7)
e.drop(23.75, 7)
e.drop(23.875, 7)
l.points[1:-1] = [(e.t(m), 0, 16, True) for m in (23.75, 23.875, 24)]

# 25: both hands stay up to the next pair. 26: do not lift
# inside the scroll jump. Both holds become moving strips
# on trace heads. Keep the stationary part and every shake.
for k in (3, 12):
    e.kind(25.5, k, 'CHR')
    e.line(25.5, k, 26, k)
    e.drop(26.5, k)
    l = e.long(26.75, k)
    l.points.insert(0, (e.t(26.5), *l.points[0][1:3], True))
    l.ex = False
# 30: both short stationary guides start on gold strikes.
e.long(30, 12).ex = True
e.long(30.25, 1).ex = True
# 35: lift above the opposite curve. 52: sustain the
# full-width accent over the break before the side hits.
e.line(35, 1, 36, 1)
e.line(52, 7, 53.5, 12)

# 38: the quick outward motions share a beat with the
# opposite hand's side lifts. Brush straight out from each tap.
e.swipe(38.125, 8, 'R', head='TAP')
e.swipe(38.625, 6, 'L', head='TAP')
# Keep the last step of each brush moving right to the edge.
e.place(38 + 7/32, 11, 10, 4)
e.place(38 + 23/32, 1, 2, 4)
e.place(38.75, 1, 0, 3)
# 47: the slow passage ends on two traces under one finger.
e.clear(47.25, 47.5)
e.hold(47.25, 47.4375, 7, 2, ex=True)
# 62 and 64: the staggered lifts follow alternating hands,
# including the wide central beats. No holds under the lifts.
for m, k in ((62.125, 7), (64, 7), (64.125, 7), (64.4375, 11), (64.5625, 7)):
    e.air(m, k)
# 67: both traces fan out on the same full-width step.
# Take one half of the original gold pickup in each hand,
# keeping the eased outside edges. Open both strips to
# full width at the step without a new press underneath.
fan = e.long(67, 7)
e.c.longs.remove(fan)
for l in e.c.longs:
    if l.tick != e.t(67.5): continue
    right = l.points[-1][1] > 8
    lead = []
    for t, x, w, visible in fan.points[:-1]:
        inset = (16 - w) * .3
        lead.append((t, x + (inset if right else 0), w - inset, visible))
    l.points[:0] = lead
    l.ex = True

# 14: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(14, 12, 14.1875, 9)
# 16-22: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((16, 0, 0), (17, 11, 11), (17.5, 0, 0), (18, 11, 13), (21, 0, 0), (21.5, 11, 12),
                (22, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 28 and 32: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((28.25, 0, 0), (32.25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 36: hold both slide releases up to the next chord.
e.line(36.75, 0, 37, 0)
e.line(36.75, 13, 37, 12)
# 41: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(41, 11, 41.25, 11)
# 50: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((50, 9, 11), (50.25, 1, 0)):
    e.line(m, x, m+0.25, y)
# 56: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(56, 0, 56.1875, 4)
save(e, 558, 30)
