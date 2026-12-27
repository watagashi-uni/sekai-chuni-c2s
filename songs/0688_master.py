"""ウィーアーピコピコハンマーズ!!!! MASTER"""
from song import *
from draft import span, path
e = start()
source = load_pjsk(sys.argv[1])

# m16. These are three more of the little rings on the slides
# in m8, 60 and 94, now rising from the three isolated gold hits.
for l in source.longs:
    if e.t(16) < l.tick < e.t(17) and not l.head:
        e.draw(*((t/384, x + w/2) for t, x, w, _ in path(l)), color='YEL')

# m27.875. The pickup sweeps right from the left edge.
e.note(27.9375, 5).flick = 'R'

# m41. The two lines of lettering in the 8x flash are only
# three ticks high each after conversion. Redraw GET READY
# at the original times and keep the underlying pair held.
letters = {
    'G': [[(1, 3), (.25, 3), (0, 2), (0, 1), (.25, 0), (1, 0), (1, 1), (.55, 1)]],
    'E': [[(1, 3), (0, 3), (0, 0), (1, 0)], [(0, 2), (.8, 2)]],
    'T': [[(0, 3), (1, 3)], [(.5, 3), (.5, 0)]],
    'R': [[(0, 0), (0, 3), (.9, 3), (1, 2), (0, 1)], [(.35, 1), (1, 0)]],
    'A': [[(0, 0), (.5, 3), (1, 0)], [(.15, 1), (.85, 1)]],
    'D': [[(0, 0), (0, 3), (.5, 3), (1, 2), (1, 1), (.5, 0), (0, 0)]],
    'Y': [[(0, 3), (.5, 2), (1, 3)], [(.5, 2), (.5, 0)]],
}
for word, t, start_x, step in (('READY', 276, .6, 3.08), ('GET', 280, 1.5, 4.7)):
    for i, ch in enumerate(word):
        for stroke in letters[ch]:
            e.draw(*((41 + (t+y)/384, start_x + step*(i + .74*x)) for x, y in stroke), color='BLK')

# m42. Each quarter carries a digit. The fourth is on the
# closing curves after the inward swipe. Use the full strokes,
# including the crossbar that the small colour blocks mark.
e.c.crushes = [q for q in e.c.crushes if q.tick // 384 != 42]
for i in (1, 2, 3):
    write(e, 42 + (i-1)/4 + 1/16, 1/8, FIGURES[i], x=8, wide=3.1)
write(e, 42.8125, 1/8, [[(.32, 1), (-1, .34), (.95, .4)], [(.32, 1), (.32, 0)]], x=8, wide=3.5)

# m43.5 and 43.75. Each outside hit runs into a short centre
# hold via a trace, then retreats along the same steps. Keep
# the tap on the other side at both the start and release.
for m, x, mid in ((43.5, 0, 3), (43.75, 12, 9)):
    e.cut(m, x)
    e.clear(m, m + .18, ('FLK',))
    hold = e.long(m + 1/32, 7)
    hold.kind = 'SLD'
    hold.points[:0] = [(e.t(m), x, 4, True), (e.t(m) + 6, mid, 4, False)]
    hold.points.extend([(e.t(m) + 54, mid, 4, False), (e.t(m) + 60, x, 4, True)])

# m46. One centre attack splits into both lifting branches.
e.cut(46, 7)
for l in e.c.longs:
    if l.tick == e.t(46):
        l.points[0] = (l.tick, 5 if l.points[-1][1] == 0 else 8, 3, True)

# m64.5 and 84.75. The gold taps lead into narrow zigzag
# guides, one in the centre then a mirrored pair. Follow every
# step on the ground and lift on the final up traces.
e.c.lines.clear()
e.cut(64.5, 7)
e.cut(65, 7)
e.clear(84.75, 85.01)
for m, end in ((64.5, 65), (84.75, 85)):
    for g in source.longs:
        if g.kind != 'GUIDE' or g.tick != e.t(m):
            continue
        pts = [(g.tick, *span(*g.points[0][1:3]), True)]
        for t in range(g.tick + 16, e.t(end) + 1, 16):
            pair = sorted(span(n.cell, n.width) for n in source.notes if n.tick == t and n.trace)
            pts.append((t, *pair[int(g.points[0][1] >= 8)], t == e.t(end)))
        # 84.75: finish the last zigzag at the wall. Both
        # strips stay narrow until the two-tick opening at 85.
        if end == 85: pts.insert(-1, (e.t(end)-2, *pts[-3][1:3], False))
        e.c.longs.append(Long('SLD', pts, ex=True, air='AIR'))

# m65.75 and 67.75. Right takes the full lift while left
# starts the alternating run. Right has 0.149 s to return.
# At 79 the gold hits on the continuous arcs are separate taps.

# m90, 95 and 97. The gold hits are the heads of the unheaded
# pulses, each with its own up at the end.
for m, k in ((90, 3), (90, 12), (95.75, 1), (97.75, 13)):
    e.cut(m, k)
    e.long(m, k).ex = True

# 3: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x in ((3, 12), (3.5, 0)):
    e.line(m, x, m+0.25, x)
# 25, 47 and 63: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((25.75, 11, 11), (47, 8, 11), (47.5, 0, 1), (63.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 40 and 85: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((40, 0, None), (40, 8, 8), (85, 0, None), (85, 8, 11)):
    e.line(m, x, m+0.25, y)
# 56 and 100: hold both flicks up to the next chord.
for m, x, y in ((56.25, 3, 0), (56.25, 9, 12), (100.75, 0, 3), (100.75, 11, 9)):
    e.line(m, x, m+0.25, y)
# 61 and 62: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m in (61.25, 62.25):
    e.line(m, 0, m+0.375, 4)
save(e, 688, 32)
