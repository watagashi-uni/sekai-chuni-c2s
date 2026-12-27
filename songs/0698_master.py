"""鎖の少女-Re Alive- MASTER"""
from song import *
from draft import span
e = start()

# 14, 39 and 56: each guide starts on a plain tap and runs right
# through traces 0.07 s apart, past the other hand's slide going
# left. Two sweeps, a hand each: TAP and flicks to the right. The
# trace on the slide's own tail (39.25, 56.25) was none.
e.c.lines.clear()
for m in (14, 39, 56):
    e.clear(m+1/3 if m == 14 else m+.375, m+.38, keys=(9, 16))
    for n in e.source.notes:
        if n.trace and e.t(m+.125) < n.tick <= e.t(m+.375):
            e.add('FLK', n.tick/384, *span(n.cell, n.width))
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m+.125) < n.tick <= e.t(m+.625):
            n.flick = 'R'
e.air(14.625, 12)

# 21.3: the right hand strikes the second diagonal; the left one stops
# in the middle and taps there and at the left edge under it. A cell
# between the two tips keeps them from becoming one strip.
arm = e.long(21.3125, 4, end=True)
arm.points[-1] = (arm.last, 4, 3, True)

# 22-23 and 58-59: one press on a chain. Its four links swell
# around a hole between the short bars. Hold the whole of it.
def chain(m, m2, x, w, wide, across):
    head = [(e.t(m), x, w, True)]
    links = sorted({g.tick for g in e.source.longs if e.t(m) < g.tick < e.t(m2) and g.kind == 'SLD'
                    and not g.head and not g.end and wide-.1 < g.at(g.tick+4)[0] < wide+across})
    c = wide+across/2
    for t in links:
        head += [(t, x, w, False), (t+4, wide, across, False), (t+10, wide, across, False), (t+14, x, w, False)]
        e.draw(((t+3)/384, c), ((t+7)/384, c-1.1), ((t+11)/384, c), ((t+7)/384, c+1.1), ((t+3)/384, c), color='BLK')
    e.c.longs.append(Long('SLD', head+[(e.t(m2), x, w, True)]))


for m, x in ((22.625, 2), (22.8516, 2), (23.125, 13), (23.3516, 13), (58.625, 4), (58.8125, 12)):
    e.drop(m, x)
e.cut(58.8125, 4)
e.cut(59, 12)
chain(22.625, 22.875, 1, 3, 0, 5)
chain(23.125, 23.375, 12, 3, 11, 5)
chain(58.625, 58.8125, 3, 2, 4/3, 16/3)
chain(58.8125, 59, 11, 2, 28/3, 16/3)

# 26-28: the slide passes from hand to hand on each half measure
# and the free one is pulled straight out to the side. Of its two
# traces 0.01 s apart keep the one clear of the slide.
for m, x in ((27.125, 8), (27.625, 7), (28.125, 8), (28.625, 7)):
    e.clear(m+1/128, m+1/96, ('FLK',))
# Both rise on the accent at 26.375, then the free hand by turns
# up to its next turn below.
for m, x, y in ((26.375, 1, 6), (26.375, 12, 12), (26.875, 4, 1), (27.375, 10, 13), (27.875, 4, None), (28.375, 10, None)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 29: the guides only repeat the swipes out of the two tails.
e.c.crushes = [p for p in e.c.crushes if not e.t(29.3) <= p.tick < e.t(29.4)]
# 35, 47, 48 and 52: likewise one flick a side, outside the tails.
for m in (35.375, 47, 48, 52.375):
    e.clear(m+1/128, m+1/96, ('FLK',))

# 30-31: one hold from the tap to the lift. The gem on it and the
# two bars at the edges are drawn, with nothing to press.
e.c.longs = [l for l in e.c.longs if not e.t(31.1) < l.tick < e.t(31.2)]
arm = e.long(30.625, 7)
arm.points += [(e.t(m), 0, 16, True) for m in (31.25, 31.625)]
arm.air = 'AIR'
e.c.crushes = [p for p in e.c.crushes if not e.t(31.1) < p.tick < e.t(31.3)]
e.draw((31+54/384, 8), (31+78/384, 13.33), (31+90/384, 12), (31+90/384, 4), (31+78/384, 2.67), (31+54/384, 8), color='BLK')
for x in (.7, 15.3):
    e.draw((31+51/384, x), (31+93/384, x), color='BLK')

# 43: the last flick to the left goes straight into the slide on
# the same keys: one press that stays down.
e.cut(43.625, 3)
e.long(43.625, 3).ex = True

# 48: one tap opens into two arms. Half of it for each hand; both
# rise at the edges and come down on the next pair, as at 52.
e.cut(48.375, 7)
for arm in [l for l in e.c.longs if l.tick == e.t(48.375)]:
    x = 5 if arm.points[-1][1] == 0 else 8
    arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True
for m, x, y in ((48.625, 1, 7), (48.625, 12, 13), (52.625, 1, 1), (52.625, 12, 7)):
    e.line(m, x, m+.25, y)

# 34: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(34.625, 12, 34.8125, 12)
# 35: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(35.625, 12, 35.875, 11)

# 14 and 56: the expanding sweep brushes the last key of
# the left pickup before going right. Keep both left attacks.
for m in (14.625, 56.625): e.long(m, 0).ex = True
save(e, 698, 29)
