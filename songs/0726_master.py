"""アルカリレットウセイ MASTER"""
from song import *
e = start()
e.c.lines.clear()

# 1-3: the two slow guide turns start on the floor. Extend each
# existing arm through its own traces and leave the other hand free.
e.clear(1, 1.875)
e.clear(3, 3.375)
e.long(0, 13).points.extend((e.t(1+i/16), x, 3, True)
                            for i, x in enumerate((9, 11, 12, 13), 1))
e.glide(3, (1.5, 13), (1.5625, 11), (1.625, 8), (1.6875, 11), (1.75, 13))
e.glide(3, (3, 5), (3.0625, 3), (3.125, 0), (3.1875, 3), (3.25, 5))
e.long(2, 10).points.extend((e.t(3+i/16), x, 3, True)
                            for i, x in enumerate((11, 8, 11, 13), 1))

# 7, 10, 33, 41, 67: four ticks off the tails the traces are next
# door, so swipe in the actual direction rather than re-tapping.
for t, x, way in ((7.75, 4, 'R'), (7.75, 10, 'L'), (10.875, 5, 'R'),
                  (33.625, 2, 'L'), (33.75, 9, 'L'), (41.625, 12, 'R'),
                  (41.75, 5, 'R'), (67.625, 12, 'R'), (67.75, 6, 'R')):
    n = e.note(t + 4/384, x)
    n.kind, n.flick = 'FLK', way

# 23.5-27: the short holds have trace heads connected by guides.
# Keep every pause. The player changes hand only at the three real
# taps, lifting the previous hand at the same time.
e.c.longs = [l for l in e.c.longs if not e.t(24) <= l.tick < e.t(27)]
e.clear(24, 27, ('FLK',))
for t, count, x in ((24, 4, 0), (25, 4, 12), (26, 2, 0), (26.5, 2, 12)):
    if t == 24:
        l = e.long(23.5, 9)
    else:
        e.cut(t, x)
        l = Long('SLD', [(e.t(t), x, 4, True)])
        e.c.longs.append(l)
    for i in range(count):
        x = (5 if x == 0 else 0) if t in (24, 26) else (7 if x == 12 else 12)
        b = e.t(t + i/4)
        l.points.extend([(l.last + 12, x, 4, True), (b + (96 if i+1 == count else 90), x, 4, True)])
    l.air = 'AIR'

# 27, 73: the directed flicks feed fast ground sweeps. Only the
# separate ups take a hand into the air.
for i in range(4):
    t = 27 + i/4
    e.air(t, 13 if i%2 else 1, '')
    for n in e.c.notes:
        if e.t(t) < n.tick <= e.t(t) + 12:
            n.flick = 'L' if i%2 else 'R'
e.long(73, 4, end=True).air = ''
for t in (73, 73.25, 73.5):
    e.air(t, 10, '')
    if t != 73:
        e.air(t, 4, '')

# 31: both hands sweep inward and meet. Put the one shared final
# flick on the left half so their opposite movements do not cancel.
for m in (31, 31.25, 31.5):
    e.add('FLK', m + 4/384, 3, 4, flick='R')
    e.add('FLK', m + 4/384, 9, 4, flick='L')
    e.place(m + 8/384, 7, 5, 3)

# 35, 69: each broad tap tapers out slowly, with no extra scrubbing.
for m, out in ((35, [(4, 8), (7, 6), (9, 5), (12, 4)]),
               (69, [(4, 8), (3, 6), (1, 5), (0, 4)])):
    e.cut(m + .75, 7)
    e.clear(m + .75, m + 1, ('FLK',))
    e.slide(*[(m + .75 + i/16, x, w) for i, (x, w) in enumerate(out)])

# 39: take the guided tail to its actual up, with no extra gold tap.
e.cut(39.9375, 8)
e.cut(40, 6)
l = e.long(39.625, 10)
l.points.extend([(e.t(39.9375), 7, 6, True), (e.t(40), 4, 7, True)])
l.air = 'AIR'

# 43-45: four distinct strikes lead into repeated stationary traces.
# The second broad panel moves right halfway through. Keep its shift
# and the left-hand taps, then alternate three short stationary holds.
e.clear(43, 44)
for i in range(4):
    t = 43 + i/4
    x, y = (1, 0) if i%2 else (4, 5)
    e.glide(4, (t, 3), (t + 1/16, x), (t + 1/8, y), ex=True)
e.clear(44, 45.75, ('FLK',))
e.cut(44.375, 8)
e.slide((44.375, 5, 11), (44.5, 7, 4), (44.625, 7, 4),
        (44.75, 11, 4), (44.875, 11, 4), ex=True)
for t, x, w, length in ((44, 0, 7, .25), (45, 0, 8, .125),
                        (45.25, 8, 8, .125), (45.5, 0, 8, .125)):
    e.cut(t, x)
    e.hold(t, t + length, x, w, ex=True)

# 49: the same parallel bends as the intro connect two pairs of
# actual holds. Keep the releases and both holds at the far end.
e.clear(49, 50, ('FLK',))
for m, x, end, path in ((48.75, 0, 49.25, (1, 3, 4, 5)),
                        (49.25, 13, 49.75, (11, 8, 11, 13))):
    l, following = e.long(m, x), e.long(end, path[-1])
    l.kind, l.air = 'SLD', following.air
    l.points.extend((e.t(end - .25 + i/16), a, 3, True) for i, a in enumerate(path, 1))
    l.points.append(following.points[-1])
    e.c.longs.remove(following)

# 53, 55: successive ups are nearly 190 ms apart, alternating hands.
for t in (53.125, 55.125):
    e.air(t, 6)

# 56-58: four falling diagonals start far from the previous end. No
# lift starts the guides. Keep the other hand on the narrowing figure
# and align integral steps on each straight three-key stroke.
e.clear(56, 58)
for m, a, b in ((56, 13, 4), (56.5, 12, 3), (57, 11, 1), (57.5, 9, 0)):
    e.glide(3, (m, a), (m + 3/16, a-4), (m + 7/16, b), ex=m != 56)

# 64: each real centre tap slides outward to a trace-headed sustain.
for m, x, y in ((64, 7, 12), (64.5, 5, 0)):
    e.cut(m, x)
    e.clear(m, m + .125, ('FLK',))
    e.long(m + 12/384, y).points.insert(0, (e.t(m), x, 4, True))

# 65: alternate quick right swipes with slower leftward glides. One
# centre attack opens into two arms. Give each hand its own half.
for m in (65.125, 65.375):
    e.cut(m, 6)
    e.cut(m + .0625, 3)
    e.cut(m + .125, 1)
    e.glide(3, (m, 5), (m + .0625, 3), (m + .125, 0), ex=True)
for l in e.c.longs:
    if l.tick == e.t(65.75):
        x = 5 if l.points[-1][1] == 0 else 8
        l.ex = True
        l.points[:1] = [(l.tick, x, 3, True), (l.tick + 2, 5, 6, False)]

# 68: reserve the near side for the independent gold tap on the relay.
e.place(68.375, 6, 4, 3)

# 2: keep the left hand up from the slide release to the next tap while
# the right follows the long note.
e.line(2, 4, 2.25, 3)
# 9-26: sustain the slide releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((9.75, 12, 9), (13.75, 12, 9), (14.875, 0, 0), (18, 11, 12), (22, 11, 8), (25, 0, 3),
                (26, 12, 11), (26.5, 0, 3)):
    e.line(m, x, m+0.25, y)
# 30: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((30, 3, 3), (30.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 38: alternate the releases, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((38, 4), (38.375, 8)):
    e.line(m, x, m+0.25, x)
# 46 and 48: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((46, 8, 8), (48, 5, 0)):
    e.line(m, x, m+0.25, y)
# 49 and 50: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((49, 13), (49.5, 5), (50, 13)):
    e.line(m, x, m+0.25, x)
save(e, 726, 30)
