"""シティライツ MASTER"""
from song import *
from c2s import RES
from draft import span
e = start()


def ending(m, key):
    """The strip whose tail is at m on this key."""
    return e.long(m, key, end=True)


def apart(m, key):
    """The strip that ends at m stands still on its last two ticks: the head that starts
    beside its corner is the other hand's, and is not drawn on into one line with it."""
    l = ending(m, key)
    t, x, w, _ = l.points[-1]
    l.points.insert(-1, (t - 2, x, w, False))


def halves(m, key, key2, tail, head):
    """The other hand strikes a broad head over a tail on the same keys: each has its half."""
    a, b = ending(m, key), e.long(m, key2)
    t, x, w, _ = a.points[-1]
    a.points[-1:] = [(t - 2, x, w, False), (t, *tail, True)]
    b.points[0] = (t, *head, True)


# 5-11, 31-41 and 49-59: a gold tap and, on the same tick, a trace
# with the flick on it, over the whole tap or a part of it. That is
# one tap with a lift, not a one-key tap beside a swipe. Where two
# traces lie on a full-width tap (38.625 on), both hands go up and
# the tap is divided between them.
AIRS = {'U': 'AIR', 'L': 'AUL', 'R': 'AUR'}
for n in e.source.notes:
    if n.trace or not n.crit: continue
    up = sorted((k for k in e.source.notes if k.trace and k.flick and k.tick == n.tick
                 and n.cell < k.cell + .1 and k.cell + k.width < n.cell + n.width + .1), key=lambda k: k.cell)
    if not up: continue
    x, w = span(n.cell, n.width)
    m = n.tick / RES
    e.c.notes = [k for k in e.c.notes if not (k.tick == n.tick and k.kind in ('CHR', 'FLK') and x <= k.cell and k.cell + k.width <= x + w)]
    edges = [x, x + w]
    if len(up) == 2: edges.insert(1, int((up[0].cell + up[0].width + up[1].cell) / 2 + .5))
    for a, b, k in zip(edges, edges[1:], up): e.add('CHR', m, a, b - a, air=AIRS[k.flick])

# 12-23: one hand keeps a HOLD, the other sweeps from its key at
# the edge to the middle in 38 ms: the swipe goes inwards.
for m, way in ((12, 'L'), (13, 'L'), (13.75, 'L'), (14, 'R'), (15, 'R'), (15.75, 'R'), (16, 'L'), (17, 'L'), (17.75, 'L'),
               (18, 'R'), (19, 'R'), (19.75, 'R'), (20, 'L'), (21, 'R'), (21.75, 'L'), (22, 'R'), (23, 'L'), (23.75, 'R')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m) + 10: n.flick = way
# 24-28: the same sweeps, wider. They run up to and over the HOLD of
# the other hand, which is not a SLIDE with a step. Its keys stay
# still, the swipe is on the keys beside it.
for m, x, way in ((24, 8, 'L'), (25, 5, 'R'), (25.75, 8, 'L'), (26, 5, 'R'), (27, 8, 'L'), (27.75, 5, 'R')):
    l = e.long(m, 4 if way == 'L' else 12)
    l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
    e.add('FLK', m + 1/48, x, 3, flick=way)

# 28: the hand on the HOLD flicks out to the right as it lets go,
# on the keys of its tail. 28.5 is the mirror, half of it beside the
# tail. The strip that starts there is struck by the other hand.
ending(28, 12).air = 'AUR'
e.place(28.5 + 1/64, 1, 0, 3)
apart(28.5, 4)

# 31, 35-37: the strips change hands where their corners meet, the
# other hand coming down from its lift.
for m, x in ((31.25, 9), (35.25, 9), (36.25, 9), (36.5, 6), (37.25, 9)): apart(m, x)
# 49-57: the two hands take turns at a strip out to their own side
# and back. The new head is broad and lies on the tail.
for m, right in ((49.75, True), (51.5, True), (52.5, True), (52.75, False), (53.5, True), (56.75, True)):
    halves(m, 7, 10 if right else 5, (5, 3) if right else (8, 3), (8, 4) if right else (4, 4))

# 34: a clef, a quaver and a pair of quavers on the three HOLDs,
# each drawn in one go.
e.c.crushes = [p for p in e.c.crushes if not e.t(34) <= p.tick < e.t(34.8)]
def ink(*pts):
    """Sixteenths of a key across, 1/1800 measure along, from the first beat of 34."""
    e.draw(*((34 + y / 1800, x / 16) for x, y in pts), color='BLK')
def blob(x, y):
    ink(*((x + a, y + b) for a, b in ((-32, 0), (-22, 18), (0, 27), (22, 18), (32, 0), (22, -18), (0, -27), (-22, -18), (-32, 0))))
ink((85, 130), (99, 141), (117, 146), (139, 140), (150, 130), (134, 119), (117, 116), (94, 121), (85, 130))
ink((134, 119), (189, 116), (219, 128), (229, 141), (199, 202), (159, 262), (139, 300), (144, 322), (169, 335), (202, 330),
    (209, 307), (189, 272), (149, 242), (104, 222), (92, 197), (109, 174), (149, 162), (179, 157), (219, 167), (244, 190),
    (229, 212), (194, 220), (154, 218), (137, 202), (149, 186), (170, 182))
blob(54, 591)
ink((75, 591), (75, 787), (95, 747), (130, 712), (150, 675), (141, 640), (124, 633))
ink((75, 747), (102, 712), (125, 675), (124, 633))
for x in (117, 224): blob(x, 1040)
ink((139, 1040), (139, 1236), (245, 1236), (245, 1040))
ink((139, 1212), (245, 1212))

# 42: the gold tap over the whole field starts both strips, a half
# for each hand; then both have PJSK's full width.
e.cut(42, 8)
for l in e.c.longs:
    if l.tick == e.t(42):
        l.points[:1] = [(l.tick, 8 if l.last == e.t(42.75) else 0, 8, True), (l.tick + 2, 0, 16, False)]
        l.ex = True
# 47.75-48.25: four gold heads, each wider, on strips that lean left,
# right, left and right on top of the widening one. The hands take turns.
for m, key, key2, tail, head in ((47.875, 7, 9, (4, 4), (8, 4)), (48, 9, 5, (8, 5), (3, 5)), (48.125, 5, 9, (1, 7), (8, 7))):
    a = next(l for l in e.c.longs if l.last == e.t(m))
    b = next(l for l in e.c.longs if l.tick == e.t(m))
    t, x, w, _ = a.points[-1]
    a.points[-1:] = [(t - 2, x, w, False), (t, *tail, True)]
    b.points[0] = (t, *head, True)
    b.ex = True
next(l for l in e.c.longs if l.tick == e.t(47.75)).ex = True
# 48.25-49: the strip lifts and the same full-width lift comes back
# three times on traces: the hands stay up, a plate on each.
e.clear(48.4, 49.1, ('FLK',))
e.line(48.25, 3, 49)
e.plates(*((m, 0, 16, 5) for m in (48.5, 48.75, 49)))

# 30.75 and 59: three side lifts with nothing under them, each into
# the next head of the same hand a beat later.
for m, x, y in ((30.75, 14, 13), (59.25, 13, 13), (59.5, 2, 8)): e.line(m, x, m + .25, y)
for m, x in ((31, 13), (59.5, 13)): e.long(m, x).ex = True

# 33: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(33.625, 0, 33.875, 4)
save(e, 791, 29)
