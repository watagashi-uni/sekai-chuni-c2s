"""limbo MASTER"""
from song import *
from draft import path
e = start()
source = load_pjsk(sys.argv[1])

# m0-8. A finger at the edge catches all the pulses under
# each four-bar guide. Use one gold slide per side, including
# the smaller teeth between the traces and the handover at 4.
e.clear(0, 8.01, ('FLK',))
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick in (0, e.t(4)):
        e.c.longs.append(Long('SLD', path(g), ex=True))

# m44-45. Each tap has two traces on the same narrow keys.
# Keep the eight holds separate and retain the independent
# pickups on the opposite hand, just as in m40-43.
e.clear(44, 46.01, ('FLK',))
for g in source.longs:
    if g.kind == 'GUIDE' and e.t(44) <= g.tick < e.t(46):
        x, w = path(g)[0][1:3]
        e.cut(g.tick/384, x)
        e.hold(g.tick/384, g.last/384, x, w)

# m46-48. The gold head leads into a single winding sweep,
# first following the guide with its jumps in width, then
# doubling in speed. Keep the full 32nd run through the last
# right flick without another attack at the change of speed.
e.clear(46, 47)
g = next(g for g in source.longs if g.tick == e.t(46))
l = e.long(47, 7)
l.points[:0] = path(g)
l.ex = True
l.air = 'AUR'

# m63.375-63.875. The narrow repeated hits lie on the strip
# widening from the right. Preserve them and the full width.

# 20-22 and 28-30: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((20.75, 8, 13), (21.75, 11, 13), (22.75, 8, 13), (28.75, 5, 0), (29.75, 3, 0),
                (30.75, 5, 0)):
    e.line(m, x, m+0.25, y)
# 21 and 29: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((21.25, 3), (29.25, 11)):
    e.line(m, x, m+0.5, x)
# 23 and 31: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((23.5, 3), (31.5, 11)):
    e.line(m, x, m+0.25, x)
# 24: open out from the paired lifts to the next chord.
e.line(24, 0, 24.25, 0)
e.line(24, 8, 24.25, 13)
# 72 and 74: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((72.75, 12), (74.75, 0)):
    e.line(m, x, m+0.375, x)
save(e, 416, 31)
