"""インテグラル APPEND"""
from draft import bend
from song import *
e = start()

# 9, 35.5, 83.125: the arcs pass under the other hand's keys. Keep their widths.
# 38.875: only three of the four slides continue. The fourth turns into a guide
# without a trace or a landing, so release that finger as the others fan out.
# 51-54.5: two slides split from one start. One palm spans both and the other
# strikes between them at 52 and 54. At 54.375 that hold leads into four traces
# 0.039 s apart, ending in a left flick. Follow the guide with the same finger
# and lift left while the other hand lifts off the pair on the right.
guide, = [g for g in load_pjsk(sys.argv[1]).longs if g.kind == 'GUIDE' and g.tick == e.t(54.375)]
l = e.long(54, 10)
l.kind = 'SLD'
tail = (guide.last, 0, 7)
l.points.extend(bend(l.points[-1][:3], tail, guide))
l.points.append((*tail, True))
l.air = 'AUL'
e.cut(54.40625, 10)
e.cut(54.5, 1)
# 81.484: the right slide flicks out into a trace 0.020 s later, then both
# hands land on holds another 0.020 s later. Stay down for the outward FLKs
# and give both holds yellow heads so the swipes can reach them early.
e.long(81.484375, 10, end=True).air = ''
for key in (1, 13):
    e.long(81.515625, key).ex = True
save(e, 424, 29)
