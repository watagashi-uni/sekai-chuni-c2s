"""ノマド APPEND"""
from song import *
from draft import drawing, path
e = start()
source = load_pjsk(sys.argv[1])
# 3.25: the guide contracts and opens around one stationary finger. Follow
# the curve through all four traces and lift only on the last one's up flick.
e.cut(3.25, 8)
assert e.clear(3.375, 3.51, ('FLK',)) == 4
guide = next(l for l in source.longs if l.tick == e.t(3.25))
e.c.longs.append(Long('SLD', path(guide), air='AIR'))
# 3.5: the two gold branches flash away at 10000x. Keep them on the ground.
branches = [l for l in source.longs if l.tick == e.t(3.5)]
e.c.crushes.extend(drawing(branches, color='YEL'))

# 15.625 and 29.75: keep the original taps over and beside the holds.
# 19: keep the short right swipe but protect the head only 28 ms past it.
e.long(19 + 1/48, 13).ex = True

# 24.125: the gold trace spans the four converging releases. Both hands
# already cover it, so there is no new strike over those ends.
e.cut(24.125, 5)

# 31: TAP, trace and the broadening slide overlap in 8-tick steps. Lead
# the slide in from the gold TAP so one continuous right sweep catches all.
l = e.long(31 + 1/24, 6)
e.cut(31, 1)
e.cut(31 + 1/48, 4)
l.points[:0] = [(e.t(31), 0, 5, True), (e.t(31) + 8, 3, 5, False)]
l.ex = True

# 4-7: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((4, 11, 8), (5, 0, 4), (6, 12, 8), (7, 0, 4)):
    e.line(m, x, m+0.125, y)
# 12: keep the right hand up from the flick to the next hold while the
# left takes the intervening tap.
e.line(12, 7, 12.125, 12)
save(e, 189, 25)
