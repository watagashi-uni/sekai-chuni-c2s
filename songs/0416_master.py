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
save(e, 416, 31)
