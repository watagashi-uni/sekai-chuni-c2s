"""テレパシ MASTER"""
from song import *
from draft import drawing
e = start()
e.ground()
e.flow()
P = e.source
TICK = e.c.seconds(1)
deco = [l for l in P.longs if l.kind != 'GUIDE' and l.ex and not l.head and not l.end]


def inside(a, b): return [l for l in deco if e.t(a) <= l.tick < e.t(b)]


def wipe(a, b): e.c.crushes = [z for z in e.c.crushes if not e.t(a) <= z.tick < e.t(b)]


# m4-7, 48-51, 83.25, 92, 94, 96, 98. The holds carry a small hand with its
# thumb up. Its outline: both edges, and a line across at either end.
for a, b in ((4, 7.3), (48, 51.6), (83.25, 83.5), (92, 92.7), (94, 94.7), (96, 96.7), (98, 98.7)):
    wipe(a, b)
    whole = {}
    for l in inside(a, b): whole.setdefault(int(l.tick/384*8), []).append(l)
    for group in whole.values():
        q = [(t/384, x, x + w) for l in group for t, x, w, _ in l.points]
        for side in (1, 2): e.draw(*((k[0], k[side]) for k in q), color='BLK')
        for k in (q[0], q[-1]): e.draw((k[0], k[1]), (k[0], k[2]), color='BLK')

# m53.5-56. A face on the held strip. The scroll freezes and leaps on every
# beat, each time with more of it drawn. PJSK shows every stage for 0.2 s at
# eight times the speed (the first at twice), so its strokes are short.
wipe(52, 57)
for a, rate in [(53.5, 2)] + [(54 + k/4, 8) for k in range(9)]:
    e.c.crushes += drawing([l for l in inside(a, a + .13) if e.t(56.04) > l.tick], seconds=TICK*rate)

# m60.5, 61.5, 64.5, 65.5. One kana on each of the short strips.
for m in (60.5, 61.5, 64.5, 65.5):
    for k in range(4): e.c.crushes += drawing(inside(m + k/8, m + k/8 + .124), seconds=TICK)
# m63.13. Guides from the flicks to the edges, not drawn on m19 and m23 either.
wipe(63, 64)

# A tap swept over a trace into the trace head of a long note, 18 or 37 ms on:
# one hand, one stroke. The tap opens the strip, the traces are on its way.
for m, x, y, ticks in ((3, 5, 0, 12), (3.25, 12, 5, 12), (3.75, 12, 7, 12), (5.75, 0, 5, 12),
                       (30.875, 12, 9, 6), (31.125, 0, 3, 6), (33.875, 4, 0, 6), (37.875, 4, 11, 6),
                       (47, 5, 12, 12), (47.25, 0, 5, 12), (47.75, 0, 5, 12), (49.75, 12, 7, 12),
                       (79.5, 12, 7, 12), (81.875, 4, 11, 6), (87.5, 0, 5, 12), (85.25, 12, 5, 12),
                       (91, 5, 0, 12), (91.25, 12, 5, 12), (91.75, 12, 7, 12),
                       (107, 5, 12, 12), (107.25, 0, 5, 12), (107.75, 0, 5, 12)):
    t = e.t(m)
    way = 'L' if y < x else 'R'
    keep = []   # m85.25: the other hand leaves to the left at the same time
    if m == 85.25: keep = [n for n in e.c.notes if t < n.tick <= t + ticks and n.cell < 5]
    e.c.notes = [n for n in e.c.notes if not (t < n.tick <= t + ticks and n.kind == 'FLK')]
    e.lead_in(m, x, ticks, y)
    e.c.notes += keep

# m24.25. The right hand slides in, the left one strikes and slides out. The
# strips meet on a corner: one key less on the first keeps them two.
l = e.long(24.25, 9, end=True)
l.points[-1:] = [(l.last - 2, *l.at(l.last - 2), False), (l.last, 9, 2, True)]

# m27.6. The scroll has just started again: the hands stay on the guide while
# it opens to the full width, and go up at the end.
e.kind(27.625, 8, 'CHR')
e.guide_up(27.625, 8, 28, via=(27.75, 27.875))

# m59.75. The last of five upward traces.
e.air(59.75, 13)

# m67.4. A full-width tap that flicks up and a strip that narrows under it.
# The left hand holds the strip, the right one goes up from its half.
e.cut(67.375, 0)
e.cut(67.375, 12)
l = e.long(67.375, 8)
t = l.tick
l.points[:1] = [(t, 0, 8, True), (t + 2, *l.at(t + 2), False)]
l.ex = True
e.add('CHR', 67.375, 8, 8)

# m68.75-69. Nine upward traces 37 ms apart over the whole field after a run of
# full-width taps, then the scroll stops. One stroke a sixteenth, up at the end.
e.clear(68.75, 69.01)
e.add('CHR', 68.75, 0, 16)
for m, way in ((68.8125, 'R'), (68.875, 'L'), (68.9375, 'R')): e.add('FLK', m, 0, 16, flick=way)
e.add('CHR', 69, 0, 16, air='AIR')

# m70. Four traces open to the full width in 55 ms, the last one critical.
e.clear(70, 70.05)
e.add('FLK', 70, 5, 3, flick='L')
e.add('FLK', 70, 8, 3, flick='R')
e.add('CHR', 70.047, 0, 16)

# m83.25, 83.5. Holds that end in a flick.
for m, key, air in ((83.25, 12, 'AUR'), (83.5, 4, 'AUL')):
    e.cut(m, key)
    e.long(m, key, end=True).air = air

# m100-104.75, 106. Three rows 12 ms apart in one place: a thick note, not a
# hold. m106 the same without the flick.
e.c.longs = [l for l in e.c.longs if not (e.t(100) < l.tick < e.t(105) and l.last - l.tick <= 4)]
thick = {n.tick for n in P.notes if n.trace and not n.flick and e.t(100) < n.tick < e.t(105)}
for n in e.c.notes:
    if n.kind == 'TAP' and n.tick + 4 in thick and n.width >= 7:
        o = [q for q in P.notes if q.tick == n.tick + 4 and q.trace and abs(q.cell + q.width/2 - n.cell - n.width/2) < 1.5]
        if o: n.kind = 'CHR'
for m, key in ((106, 12), (106.125, 8), (106.25, 4), (106.375, 8)): e.unhold(m, key, 'CHR')

# AIR lines, always from PJSK's own flicks to that hand's next key.
# m4, 6, 48, 50: one hand changes between short holds, the other stays up.
# m10: both. m32, 36, 44, 80, 88: the hands sweep in turn, each waits in the air.
# m67.4: the right hand comes down on m68.
for m, x, m2, y in ((4, 8, 4.25, 12), (4.25, 12, 4.5, 13), (5.25, 8, 5.5, 13), (6, 4, 6.25, 4), (6.25, 4, 6.5, 1),
                    (48, 6, 48.25, 5), (48.25, 10, 48.5, 13), (49.25, 2, 49.5, 1),
                    (50, 12, 50.25, 10), (50.25, 5, 50.5, 1), (51.25, 13, 51.5, 13),
                    (10, 1, 10.25, 1), (10, 13, 10.25, 13),
                    (32, 12, 32.25, 12), (32.25, 4, 32.5, 4), (32.5, 12, 32.75, 12),
                    (35.75, 12, 36, 12), (36, 4, 36.25, 4), (36.25, 12, 36.5, 12), (36.5, 4, 36.75, 4),
                    (43.75, 4, 44, 4), (44, 12, 44.25, 13), (44.25, 4, 44.5, 1),
                    (67.375, 12, 68, 12),
                    (79.75, 12, 80, 12), (80, 4, 80.25, 4), (80.25, 12, 80.5, 12), (80.5, 4, 80.75, 4),
                    (87.75, 4, 88, 4), (88, 12, 88.25, 13), (88.25, 4, 88.5, 1)):
    e.line(m, x, m2, y)
save(e, 806, 31)
