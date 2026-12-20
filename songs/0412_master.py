"""デビルじゃないもん MASTER"""
from song import *
from draft import drawing, glide_points
e = start()
# 3-6: all the tiny bars in the speed flashes are silent,
# including the two just long enough to survive drafting.
# Restore their strokes without adding any playable heads.
shapes = [l for l in e.source.longs if e.t(3) <= l.tick < e.t(7)
          and not l.head and not l.end]
e.c.longs = [l for l in e.c.longs if not e.t(3) <= l.tick < e.t(7)]
e.c.crushes.extend(drawing(shapes, color='YEL', seconds=e.c.seconds(1)*5))

# 18 and 26: follow the slow trace all the way from the tap
# to the brief rest on its final lane. No fresh head at the stop.
for m, xs in ((18.75, (12, 9, 8, 7, 7)), (26.75, (5, 3, 1, 0, 0))):
    e.cut(m, xs[0])
    e.clear(m, m+.25, ('FLK',))
    e.drop(m+.1875, xs[-1])
    e.glide(4, *((m+i/16, x) for i, x in enumerate(xs)))
# 21: sustain the broad up until the centre trill.
e.line(21, 0, 21.625)

# 49-51: restore the right-left pairs, alternating hands.
e.air(49, 0, 'AUR')
e.air(50.625, 4, 'AUR')
e.air(51.625, 4, 'AUL')
# 53: this trace curves back under the same hand while the
# opposite one goes up. Keep the turn on the floor.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(53.75)]
e.cut(53.75, 0)
e.cut(54, 0)
e.glide(4, (53.75, 0), (53.8125, 3), (53.875, 4), (53.9375, 3), (54, 0))

# 16-26, 35 and 52-63: reattacks after a bend share the
# last lane only 97 ms later. Protect the original strikes.
for m, x in ((16.6875, 7), (18.6875, 5), (19.3125, 4), (19.6875, 0),
             (20.3125, 8), (20.6875, 12), (26.4375, 5), (35.0625, 12),
             (52.25, 5), (52.75, 12), (53.4375, 0), (56.25, 7),
             (56.75, 0), (62.0625, 12), (62.4375, 0), (63.25, 7), (63.75, 5)):
    e.kind(m, x, 'CHR')

# 75: the narrowing left tip touches the beginning of the
# rightward trace. Cross the seam on one step covering both,
# then run into the trace-headed curve with the same hand.
left = e.long(74.390625, 0)
right = e.long(75.375, 11)
e.clear(75.23, 75.375, ('FLK',))
t = left.last
left.points[-1] = (t-2, 0, 4, False)
knots = [(t, 2), (t+18, 6), (t+36, 9), (right.tick, 11)]
left.points.extend(glide_points(knots, 5, set()))
left.points.extend(right.points[1:])
e.c.longs.remove(right)
save(e, 412, 29)
