"""天藍のアイスヘヴン MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])
# m33/95: two half-width traces lead across the centre into
# the next curve in 53 ms. One straight sweep. Mark both
# changes of direction and lift only at the final edge.
for m, key, side in ((33.5, 0, 12), (95.5, 12, 0)):
    prev = e.long(m, key, end=True)
    nxt = e.long(m + 3/64, side)
    e.clear(m+1/64, m+3/64, ('FLK',))
    prev.points.extend(nxt.points)
    prev.air = nxt.air
    e.c.longs.remove(nxt)

# 37-38 and 99-100: the gold tap, three traces and incoming curve
# form a single inward motion in 70 ms. Begin on the gold tap, keeping
# every trace as a node and the tap on the other side at 37 and 99.
for m, k in ((37, 2), (37.5, 12), (38, 2), (99, 12), (99.5, 2), (100, 12)):
    n = e.note(m, k)
    l = e.long(m + 1/16, 7)
    e.cut(m, k)
    e.clear(m, m + 1/16, ('FLK',))
    l.points[:0] = [(n.tick, n.cell, n.width, True)] + [
        (t.tick, *span(t.cell, t.width), False) for t in source.notes
        if n.tick < t.tick < l.tick and t.trace]
    l.ex = True

# 46.5 and 108.5: two consecutive lifts on each side, 187 ms
# apart. The other hand is tapping. Keep the second of each pair.
# 59.75: two separate gold sweeps to the middle. The second starts
# on the left as the first finishes, not halfway down the first path.
# 60.5: the right trace pulses over the same fingers every 35 ms.
# Keep those width and position changes under one hand.
e.drop(59.75, 13)
e.cut(59.875, 1)
e.clear(60.5, 60.76, ('CHR', 'FLK'))
for m, end in ((59.75, 59.875), (59.875, 60), (60.5, 60.75)):
    run = [n for n in source.notes if (n.tick == e.t(m) and not n.trace)
           or (e.t(m) < n.tick <= e.t(end) and n.trace)]
    e.slide(*((n.tick / 384, *span(n.cell, n.width), n in (run[0], run[-1]))
              for n in run), ex=True)
# 58-68: gold pickups on the moving traces and two separate short
# holds. At 68 the strip begins only 35 ms after the inward sweep.
for m, k in ((58.5, 13), (58.75, 13), (61.75, 1), (63.75, 12), (64.875, 5),
             (64.9375, 10), (68, 2)):
    e.long(m, k).ex = True

# 35, 52-56, 97 and 101-103: keep the full moving shapes and
# the real attacks over them. Only the first strike at 97 is the
# head itself. At 109-110 each quarter is two halves of one hold,
# with a full-width tap using the free hand at the joint.
e.cut(97, 8)
e.long(97, 8).ex = True

# 67.75: the right gold tap opens a single left swipe. Its last two
# traces narrow at the edge, leading to the protected slide at 68.
e.swipe(67.75, 12, 'L', head='CHR')

# 1, 81 and 82: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((1, 0, 0), (81.5, 12, 11), (82.5, 0, 1)):
    e.line(m, x, m+0.25, y)
# 3 and 5: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((3, 8, 9), (5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 20: hold both lifts up to the next chord.
e.line(20.5, 1, 21, 0)
e.line(20.5, 12, 21, 11)
# 28 and 30: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((28, 0, None), (28, 11, 8), (30, 0, 4), (30, 11, None)):
    e.line(m, x, m+0.25, y)
# 39 and 40: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((39.25, 0, 0), (39.75, 11, 8), (40.25, 0, 0), (40.75, 11, 8)):
    e.line(m, x, m+0.25, y)
# 43, 44 and 45: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((43.5, 11, 11), (44.5, 11, 9), (45.5, 0, 1)):
    e.line(m, x, m+0.25, y)
# 77 and 78: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((77, 0, 1), (77.5, 9, 11), (78, 0, 1), (78.5, 9, 11)):
    e.line(m, x, m+0.25, y)
save(e, 732, 33)
