"""メモリア MASTER"""
from song import *
from draft import path, span, trail
e = start()
source = e.source
# 5, 13, 21, 29, 35 and 44: all nine guides start on ordinary or gold taps,
# never on lifts. Put their missing traces back under the fingers.
e.c.lines.clear()
for g in source.longs:
    if g.kind != 'GUIDE': continue
    m, end = g.tick / 384, g.last / 384
    pts = path(g)
    if m in (5.5, 5.75, 13.5, 13.75):
        # The 16ths sweep left, 73 ms apart. Keep each stroke and the other
        # hand's taps, including the new pickup on the right at 5.75 and 13.75.
        e.cut(end, pts[-1][1])
        e.kind(m, pts[0][1], 'TAP')
        for n in source.notes:
            if n.trace and g.tick < n.tick <= g.last:
                e.add('FLK', n.tick / 384, *span(n.cell, n.width), flick='L')
    elif m in (7.25, 7.5, 7.75, 44.125, 44.5, 52.75, 53, 53.5):
        # 7, 44, 52-53: follow the guide without rubbing into the
        # other hand's taps. Keep the turn at 7 + 5/6, the widening
        # round trip at 53 and the left-hand rhythm under both runs at 44.
        e.cut(m, pts[0][1])
        if m == 44.125:
            e.cut(end, pts[-1][1])  # the two gold anchors of the draft AIR line
        else:
            e.clear(m + 1/384, end + 1/384, ('FLK',))
        if m in (44.125, 44.5):
            nodes = [(n.tick / 384, round(n.cell)) for n in source.notes
                     if n.trace and g.tick < n.tick <= g.last]
            e.glide(4, (m, pts[0][1]), *nodes)
        else:
            # The visible corner is the relay on a return. On the straight
            # guides finish() places the relay on the fitted edges.
            e.c.longs.append(Long('SLD', pts, ex=m == 7.75))
    elif (60 <= m < 60.75 or 62.75 <= m < 63.75 or 65.75 <= m < 66.25
          or 66.75 <= m < 67.25 or 69.875 <= m <= 71.375 or 118 <= m < 118.5):
        # 60, 62-63, 65-67, 70-71, 118: each hand travels only a few
        # keys. Rubbing twice per eighth catches the other hand's taps.
        # Keep the actual strike at each pickup and the trace halfway
        # along it. The last left-hand release at 60.75 goes up.
        mid, = [n for n in source.notes if n.trace and g.tick < n.tick < g.last]
        e.clear(m + 1/384, end + 1/384, ('FLK',))
        # 65-67 and 118: leave a key between the releasing hand
        # and the simultaneous pickup. Both original attacks stay
        # distinct even where the strips would meet edge to edge.
        start = {65.75: 2, 118.375: 5}.get(m, pts[0][1])
        tip = {65.875: 9, 66.125: 10, 66.75: 7, 67: 4,
               67.125: 5, 118: 2}.get(m, pts[-1][1])
        step = 2 if m == 67 else round(mid.cell)
        e.glide(4, (m, start), (mid.tick / 384, step), (end, tip),
                air='AIR' if end == 60.75 else '')
        if m == 118:
            # The previous slide already turns here. Follow its guide
            # through the corner without a second head or a duplicate trail.
            l = e.long(118, 8, end=True)
            l.points += e.c.longs.pop().points[1:]
            for z in trail(g): e.c.crushes.remove(z)
        else:
            e.cut(m, pts[0][1])
    elif m in (21.125, 29.125):
        # The hold begins with a trace on the return. Follow
        # the entire guide and pause there without a new hit.
        e.cut(m, pts[0][1])
        hold = e.long(end, pts[-1][1])
        e.c.longs.append(Long('SLD', pts[:-1] + hold.points, air=hold.air))
        e.c.longs.remove(hold)
    elif m == 35.5:
        # Both gold guides weave across and back three times. Return to the
        # outside traces on each eighth without asking for a new press.
        e.cut(m, pts[0][1])
        e.cut(end, pts[-1][1])
        e.c.longs.append(Long('SLD', pts, ex=True))
    elif m in (76.75, 78.75, 80.75, 82.75):
        # 76-83: each lone gold tap splits into two curves in the jump.
        # Keep the forks visible as trails without a single midair judgement.
        e.c.crushes.extend(trail(g))
    elif m in (23.25, 33, 68.625):
        # 23, 33, 68: clear sweeps to the left even on the right half.
        for n in e.c.notes:
            if n.kind == 'FLK' and g.tick < n.tick <= g.last: n.flick = 'L'

# 8, 62-63, 66: the next strike is real, but the previous hand can
# still be leaving these keys 73-98 ms after the tip. Keep the strikes
# as gold taps, including the wide right lift at 8.
for m, k in ((8, 1), (62.9375, 0), (63.125, 12), (63.3125, 5), (63.5, 7), (66.3125, 11)):
    e.kind(m, k, 'CHR')

# 27: four genuine attacks on successively wider holds. Fingers can stay
# down on the left as each new hand position opens up to their right.
# The zero-length full-width up flick belongs to the widest hold's release.
wide = e.long(27.75, 13)
wide.points[-1] = (e.t(28), 0, 16, True)
wide.air = 'AIR'

# 32: gold tap, trace and moving head six ticks apart are a single attack.
# Keep the other hand's lift on each of the three changes.
for m, k in ((32, 1), (32.375, 12), (32.75, 1)):
    l = e.long(m + 1/64, 7)
    n = e.note(m, k)
    mid = next(t for t in source.notes if t.trace and t.tick == n.tick + 3)
    l.points[:0] = [(n.tick, n.cell, n.width, True),
                    (mid.tick, *span(mid.cell, mid.width), False)]
    l.ex = True
    e.c.notes.remove(n)

# 43.75 and 119.75: one gold tap drives both branches. At 58.75 and
# 75.25 only the right branch has no head. Keep every bend and width.
for m in (43.75, 119.75): e.cut(m, 7)
for l in e.c.longs:
    if l.tick / 384 in (43.75, 119.75) or (l.tick / 384 in (58.75, 75.25) and l.points[-1][1] >= 12):
        l.ex = True

# 49, 65, 95: the side flicks inside the moving strip really are swipes.
# 61: the right hand rubs outwards just like 60.75, 61.25 and 61.5,
# without a second strike 24 ms after the gold tap.
n = e.note(61 + 1/48, 12)
n.kind, n.flick = 'FLK', 'R'

# 105.75-107.75: both hands alternate every 73 ms as the accents widen.
# Keep the opening and final lifts, with all the inner strikes on the floor.
# At 107.5 start the three remaining taps with the right hand, R-L-R.
for m in (106.125, 106.5, 106.75, 107, 107.25): e.air(m, 4 if m == 106.125 else 1, '')
# 107.75 and 108.75: both flashes have neither head nor tail judgement.
# Trace both outlines through the stop and jump, leaving the real full-width
# tap and the much wider final trace. Neither flash needs a held hand.
for g in source.longs:
    if g.kind == 'SLD' and g.tick / 384 in (107.75, 108.75):
        e.drop(g.tick / 384, 0)
        e.c.crushes.extend(trail(g))

# 116.5-117.25: the gold downbeats alternate left and right. Lift on those,
# keeping the two quick pickups each time as taps for the returning hand.
for m, k in ((116.6875, 1), (116.9375, 13), (117.1875, 1)): e.air(m, k, '')
for m, k, side in ((116.5, 1, 'AUL'), (116.75, 13, 'AUR'), (117, 1, 'AUL')):
    e.air(m, k, side)

# m123/127: the first run still sweeps into a separate head.
# At 127 the previous slide already reaches all three traces.
# The next curve starts just 37 ms later on the adjacent keys:
# carry the same hand along the whole return to the right.
e.note(123.34375, 6).flick = 'R'
e.long(123.46875, 13).ex = True
l = e.long(127.21875, 4, end=True)
nxt = e.long(127.34375, 14)
for m, k in ((127.25, 6), (127.28125, 9), (127.3125, 12)):
    e.cut(m, k)
# Carry the same three-key width from the corner to the right.
l.points[-1] = (l.last, 3, 3, True)
e.glide(3, (127.21875, 3), (127.25, 5), (127.28125, 8),
        (127.3125, 11), (127.34375, 13))
l.points += e.c.longs.pop().points[1:-1] + nxt.points
l.air = nxt.air
e.c.longs.remove(nxt)

# 4, 6, 12, 14 and 62: sustain the flicks over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((4.75, 11, 12), (6.75, 0, 0), (12.75, 1, 0), (14.75, 8, 12), (62.5, 12, 12)):
    e.line(m, x, m+0.25, y)
# 59: keep both hands up from the slide releases to the next pair of
# hits.
e.line(59.75, 0, 60, 0)
e.line(59.75, 12, 60, 9)

# 15.625: move from the middle to the right while the left lifts. At
# 30.75 leave the right tap beside the leftward sweep.
e.lead_in(15.625, 5, 8, 11)
e.lead_in(30.75, 5, 8, 3)
save(e, 488, 34)
