"""プシ MASTER"""
from song import *
from draft import stroke, trail

e = start()

# m0-6/40: one- and two-tick flashes during the stops and speed
# jumps are pictures. Keep the opening strip down underneath.
for g in e.source.longs:
    if g.head or g.end or g.kind == 'GUIDE':
        continue
    if g.tick < e.t(6):
        t, x, w, _ = g.points[0]
        e.c.crushes.append(stroke(t, x, t, x+w))
    elif g.tick == e.t(40.1875):
        for a in g.points[:-1]:
            t, x, w, _ = a
            e.c.crushes.append(stroke(t, x, t, x+w, color='YEL'))

# m8/12/84/88: the critical taps start the unjudged curves. In
# the intervening swipes the traces run directly into the holds;
# keep the fast flicks and protect those heads.
for m, x in [(8, 12), (12, 0), (84, 0), (88, 12)]:
    e.cut(m+.25, x)
    e.long(m+.25, x).ex = True
    for a in (m+.625, m+2.625):
        e.note(a+1/64, 10 if x else 4).flick = 'R' if x else 'L'
        e.long(a+1/32, x).ex = True
for m, x, way in [(85.375, 8, 'R'), (89.375, 4, 'L')]:
    e.note(m+1/64, 6 if x == 8 else 9).flick = way
    e.long(m+1/32, x).ex = True
e.long(27.203125, 1).ex = True

# m9/13: the two boundary guides describe a single eased arc.
# Sample the parabola directly. Every other trace is exactly
# on a whole key, including the farthest point and both ends.
for m, x, direction in [(9.625, 0, 1), (13.625, 11, -1)]:
    l = e.long(m, x)
    l.points = [(e.t(m+i/64), x + direction*(144-(i-12)**2)/16, 5, i % 4 == 0)
                for i in range(25)]

# m11/15 and the faster reprise: the other hand strikes the
# part of the wide accent beyond the incoming strip. Keep the
# old tip visible where the shutter changes sides.
for m, x, key in [(11.25, 9, 7), (15.25, 3, 3),
                  (87.125, 3, 3), (91.125, 9, 7)]:
    e.place(m, 7, x, 4)
    prev = e.long(m, 7, end=True)
    nxt = e.long(m, key)
    prev.points.extend([(nxt.tick+2, *nxt.at(nxt.tick+2), False), *nxt.points[1:]])
    e.c.longs.remove(nxt)

# m24: two ground taps lead inwards. The four traces on each
# side taper towards the middle; neither tap calls for a lift.
e.c.lines = [l for l in e.c.lines if l.points[0][0] not in (e.t(24), e.t(24.25))]
for m, x, gold in [(24, 11, True), (24.25, 0, False)]:
    e.cut(m, x)
    e.cut(m+3/16, 7)
    strip = [(0, 11, 5), (12, 9.854, 4.5), (24, 9, 4), (36, 8.458, 3.5),
             (48, 8, 3), (60, 7.5, 2.5), (72, 7, 2)]
    e.slide(*[(m+t/384, a if gold else 16-a-w, w, t % 24 == 0) for t, a, w in strip], ex=gold)

# m44-47: one hand keeps the taper, the other lifts eight times
# in the same place. Stay on one AIR line through the last UP,
# shrinking to the two middle keys as in the source.
e.clear(44, 48, ('FLK',))
e.add('CHR', 44.25, 5, 6)
e.line(44.25, 5, 47.75, via=[(45.75, 5, 6, 5), (46.25, 7, 2, 5)])
e.c.lines[-1].points[-1] = (e.t(47.75), 7, 2, 5, True)
for i in range(1, 8):
    x, w = (5, 6) if i < 4 else (7, 2)
    e.plates((44.25+i/2, x, w, 5))

# m49/54: leave the real attack beside the relay. At 54 that
# hand keeps moving right while the other curves away left.
e.place(49.375, 7, 9, 4)
e.place(54, 7, 11, 2)
e.place(54+1/64, 11, 13, 3)
n = e.note(54+1/64, 14)
n.kind, n.flick = 'FLK', 'R'
# m55: the full UP is already covered by the two outward lifts.
e.cut(55.375, 7)

# m56/62: the paired arcs swing apart from a single centre hit.
# At m60/68 an incoming strip forks, with the second hand joining
# on a real accent. Keep that head clear of the relay.
def half(l, m, x, w):
    t = e.t(m)
    j = next(j for j, q in enumerate(l.points) if q[0] == t)
    l.points[j:j+1] = [(t, x, w, True), (t+2, *l.at(t+2), False)]

for m in (56.875, 62.875):
    left, right = sorted((l for l in e.c.longs if l.tick == e.t(m)), key=lambda l: l.points[-1][1])
    half(left, m, 5, 3)
    half(right, m, 8, 3)
for m in (60, 68):
    e.cut(m, 7)
    extra = e.long(m, 7)
    extra.ex = True
    half(extra, m, 3 if m == 60 else 8, 5)
    half(e.long(m-.25, 0 if m == 60 else 11), m, 8 if m == 60 else 3, 5)

# m71/73: the next unjudged curve branches off at the exact
# turn of the current strip. Their arms run together almost all
# the way to the outer tip. Follow both edges with one strip,
# show the traces there at m71 and hide the empty tips at m73.
e.cut(71.5, 0)
for m, count in [(70.875, 3), (72.875, 2)]:
    base = e.long(m, 12)
    for i in range(count):
        turn = m + (i+1)/4
        nxt = e.long(turn, 3 if i % 2 == 0 else 8)
        t, end = e.t(turn), base.last
        times = sorted({a for l in (base, nxt) for a, *_ in l.points if t < a <= end})
        pts = [q for q in base.points if q[0] < t] + nxt.points[:1]
        for a in times:
            x, w = base.at(a)
            y, v = nxt.at(a)
            left, right = min(x, y), max(x+w, y+v)
            visible = a == end and m < 72
            if visible:
                left, right = round(left), round(right)
            pts.append((a, left, right-left, visible))
        pts.append((end+2, *nxt.at(end+2), False))
        base.points = pts + [q for q in nxt.points if q[0] > end+2]
        base.air = nxt.air
        e.c.longs.remove(nxt)

# m74: the broad taps sit on two or three overlapping unjudged
# strips. Keep one played path per tap and draw the other strands.
# The hands alternate at opposite edges before splitting at 74.875.
def strands(m, width):
    group = [l for l in e.c.longs if l.tick == e.t(m)]
    keep = next(l for l in group if l.points[-1][2] == width and l.kind == 'SLD')
    for l in group:
        if l is keep: continue
        # Draw just the separating edge of the nested strips.
        right = m in (74.25, 80)
        line = [(t/384, x+w if right else x) for t, x, w, _ in l.points]
        if line[-1][1] != line[0][1]:
            e.draw(*line, color='GRY')
        e.c.longs.remove(l)
    keep.ex = True
    return keep

e.cut(74.25, 7)
strands(74.25, 7)
e.cut(74.5, 7)
swing = strands(74.5, 10)
swing.points[-1] = (e.t(74.75), 1, 10, True)
e.place(74.75, 7, 11, 5)
left, right = sorted((l for l in e.c.longs if l.tick == e.t(74.875)), key=lambda l: l.points[-1][1])
half(left, 74.875, 5, 3)
half(right, 74.875, 8, 3)
right.ex = True

# m76-83: each full accent lifts the finishing hand and starts
# the next fan on the opposite side. The nested, unjudged layers
# are trails. Keep a single widening edge and no new tail flick.
e.cut(76, 11)
e.long(76, 11).ex = True
for m in (78, 80, 83): e.clear(m, m+1/384)
e.long(76, 0).air = 'AIR'
r = strands(78, 8)
r.points[-1] = (e.t(80), 8, 8, True)
r.air = 'AIR'
l = strands(80, 9)
# m80: all 22 traces are on the stationary member of the fan.
# Mark all 22 on that edge. The other layers spread beside it.
e.draw((80, 5), (83, 9))
l.points = [(e.t(80), 0, 5, True)]
l.points.extend((e.t(80+i/8), 0, 5, True) for i in range(2, 24))
l.points.append((e.t(83), 0, 9, True))
l.air = 'AIR'

# m76-82: each side tap has two slow traces on keys the
# fingers already cover. Slide a few keys along them instead
# of flicking twice in place against the held fan.
for m, x, k, y in [(76.875, 8, 9, 11), (78.125, 5, 4, 3),
                    (78.875, 4, 3, 1), (79.625, 3, 1, 0),
                    (80.125, 7, 8, 9), (80.875, 8, 9, 11),
                    (82.125, 8, 9, 11)]:
    e.cut(m, x)
    e.clear(m, m+49/384, ('FLK',))
    e.glide(4, (m, x), (m+1/16, k), (m+1/8, y))

# m83.75: five UP traces rush to the left in 43 ms. The last
# strand peels away from the right hold and lifts once at the far end.
e.drop(83.75, 11)
last = strands(83, 11)
e.draw(*[(t/384, x) for t, x, w, _ in last.points if t >= e.t(83.625)])
last.points = [(e.t(83+i/8), 11, 5, True) for i in range(7)]
last.points.extend((e.t(83.75)+3*i, x, w, i == 4)
                   for i, (x, w) in enumerate([(8, 7), (5, 8), (3, 9), (0, 11)], 1))
last.air = 'AIR'

# m87/91: at the second flash leave room for the genuine
# strike beside the relay. The shutter is full width either
# side of that beat.
for m, x, k in [(87.375, 3, 9), (91.375, 7, 3)]:
    l = e.long(m-.125, 11 if x == 3 else 0)
    e.place(m, 7, k, 4)
    t = e.t(m)
    j = next(i for i, q in enumerate(l.points) if q[0] == t)
    l.points[j:j+1] = [(t-2, *l.at(t-2), False), (t, x, 6, True),
                       (t+2, *l.at(t+2), False)]

# m92: the last two taps lead only to visual guides during
# the 10000x jump. Do not put any airborne judgement there.
for g in e.source.longs:
    if g.tick == e.t(92) and g.kind == 'GUIDE':
        e.c.crushes.extend(trail(g))


# 21 and 29: a short guide points in from the right-hand hit.
for m in (21.875, 29.875):
    e.flow(m, m+1/64)

# 33: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(33.5, 12, 33.75, 9)
# 51: open out from the paired lifts to the next chord.
e.line(51.75, 0, 52, 0)
e.line(51.75, 8, 52, 12)
# 65: carry the right flick outwards to the next slide.
e.line(65.75, 8, 66, 12)

# 52, 58 and 66: as each incoming hand reaches the middle,
# send it back along the guide. The other takes the gold curve
# on the outer five keys. Keep both quick swipes on their beats.
for m, x in ((52.25, 0), (58.25, 11), (66.25, 0)):
    e.handoff(m, x, 5)
save(e, 782, 31)
