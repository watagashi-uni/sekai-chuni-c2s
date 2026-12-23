"""purpose MASTER"""
from song import *
e = start()
e.ground()
e.flow()
e.c.crushes = []            # 25.75, 49.6: the ends of guides, nothing to see

# 3: the hand slides out and waits on the edge, and is flicked off it
# together with the hold on the other side. Both land on the pair at 3.25.
e.long(3, 1, end=True).air = 'AIR'
e.line(3, 1, 3.25, 6); e.line(3, 14, 3.25, 9)

# 7, 9, 49, 51: a tap, a guide four keys out to a trace and back, and
# a hold that starts without a strike: one hand that never leaves.
for m, x, out, y in ((7, 8, 12, 8), (9, 4, 0, 4), (49, 5, 1, 5), (51, 7, 11, 7)):
    e.carry(m+1/8, x+1, (m+3/16, out), (m+1/4, y))

# 12.625 and 12.75: the hand jumps from the hold (the tap) over a
# trace into a hold without a strike, in 0.06 s. It stays down.
e.cut(12+41/64, 8); e.cut(12+49/64, 3)
e.carry(12.625, 5, (12+21/32, 9))
e.carry(12.75, 6, (12+25/32, 0))
# 13.25: both hands sweep to the left, one into a hold, one off the edge.
e.carry(13.25, 13, (13.3125, 9), (13.375, 7))
e.carry(13.25, 6, (13.3125, 3), (13.375, 0), air='AUL')
# 19.25 and 49.625: the traces go on from the tail without a gap.
e.carry(19.25, 6, *((19.25+i/16, x) for i, x in ((1, 4), (2, 3), (3, 1), (4, 0))))
e.carry(49.625, 9, (49+2/3, 5), (49+17/24, 3), (49.75, 0), air='AUL')

# 26.0625: flicked like the seven around it, each hand once.
e.air(26.0625, 13, 'AUR')

# 10 and 11: one side is flicked every half bar, the other taps on.
e.line(10.25, 2, 10.75, 2); e.line(11.25, 13, 11.75, 13)
# 18.75: out for more than a second while the other hand slides.
e.line(18.75, 13, 19.375, 8)
# 20.875: both off the corners, half a beat of nothing, both back.
e.line(20.875, 1, 21.125, 1); e.line(20.875, 14, 21.125, 14)

# 46.875: a chord over the whole field and a funnel behind it that
# closes to the middle in the empty bar.
g = next(g for g in e.source.longs if g.kind == 'GUIDE' and e.t(46.8) < g.tick < e.t(47))
at = [e.t(46.89)+round(i*(g.last-e.t(46.89))/8) for i in range(9)]
for side in (0, 1): e.draw(*((t/384, g.at(t)[0]+side*g.at(t)[1]) for t in at), color='YEL')
save(e, 383, 28)
