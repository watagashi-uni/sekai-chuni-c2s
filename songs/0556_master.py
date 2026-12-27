"""サイハテ MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 0-2 and 73-75: one hand rubs the melody, a trace every 0.2
# to 0.4 s, over the other hand's beat. Each goes the way the
# line moves; the draft turns them all outwards.
for a, b in ((0, 3), (73, 76)):
    run = sorted((n for n in e.c.notes if n.kind == 'FLK' and e.t(a) <= n.tick < e.t(b)), key=lambda n: n.tick)
    for i, n in enumerate(run):
        far = lambda q: abs(q.cell-n.cell)
        if i and 1 < far(run[i-1]) < 8: way = n.cell-run[i-1].cell
        else: way = run[i+1].cell-n.cell
        n.flick = 'R' if way > 0 else 'L'

# 20, 28, 36 and 56: each section opens on a pair up, with a
# quarter empty after it. Both hands come down on the next pair.
for m, x, y, u, v in ((20, 0, 4, 12, 9), (28, 0, 7, 12, 13), (36, 0, 6, 12, 13), (56, 0, 0, 12, 12)):
    e.line(m, x, m+.25, y)
    e.line(m, u, m+.25, v)

# 36.5: the right hand strikes its own strip as the left one
# ends beside it. A key between the tips keeps both presses.
arm = e.long(36.25, 6)
arm.points[-1] = (arm.last, 4, 3, True)

# 40, 42, 61 and 63: hearts on the held strips. The middles of
# the broad strokes read as cups and dashes: drawn as outlines
# in the source's own ticks and width.
def heart(m, low, mid, top, x, half):
    a, b = mid-low, top-mid
    side = [(.0, low), (.35, low+.15*a), (.7, low+.42*a), (.95, low+.75*a), (1, mid), (.93, mid+.55*b), (.62, top), (.38, top), (.12, mid+.55*b), (0, mid+.1*b)]
    for s in (-1, 1): e.draw(*((m+t/384, x+s*half*c) for c, t in side), color='BLK')

for m, low, mid, top, x, half in ((40, 360, 384, 396, 10.67, 3.7), (42, 360, 384, 396, 5.33, 3.7),
                                  (61, 222, 240, 246, 8, 5), (63, 102, 120, 126, 8, 6.2)):
    e.c.crushes = [z for z in e.c.crushes if not e.t(m)+low-2 <= z.tick <= e.t(m)+top+2]
    heart(m, low, mid, top, x, half)

# 64.47: a flower in a pot, twelve ticks at five times the
# speed in a scroll stop, with nothing to press. Level edges
# are rows of short uprights: one tick is tall here.
def bar(t, a, b):
    for i in range(round((b-a)*4)+1): e.draw((64+t/384, a+i/4), (64+(t+1)/384, a+i/4), color='YEL')

for line in ([(180, 5.6), (183, 5.6), (184, 7), (185, 5.6), (186, 5.6)],
             [(187, 8.7), (188, 5.6), (189, 4.3), (190, 4.3), (191, 5.6), (192, 8.7)], [(188, 8.7), (189, 7.2), (190, 7.2), (191, 8.7)]):
    for right in (0, 1):
        mirror = 16 if line[0][0] == 180 else 17.4
        e.draw(*((64+t/384, mirror-x if right else x) for t, x in line), color='YEL')
e.draw((64+186/384, 8), (64+187/384, 8.7), color='YEL')
bar(180, 5.6, 10.4)
bar(185, 5.6, 10.4)

# 60.5 and 62.5: the tap is the start of the strip without a
# head on the same keys. One press, gold, and the strip that
# ends beside it stops a key short.
for m, x, y, tip in ((60.5, 5, 6, 9), (62.5, 9, 6, 3)):
    e.cut(m, x)
    e.long(m, x).ex = True
    arm = e.long(m-.25, y)
    arm.points[-1] = (arm.last, tip, 4, True)

# 9, 10 and 11: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((9.75, 0, 4), (10.25, 7, 12), (10.75, 4, 0), (11.25, 7, 12)):
    e.line(m, x, m+0.25, y)
# 21 and 41: hold both slide releases up to the next chord.
for m, x, y in ((21.5, 0, 3), (21.5, 12, 9), (41.75, 5, 0), (41.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 52: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(52.25, 0, 52.5, 3)
# 54: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(54, 11, 54.25, 11)
# 65, 66 and 67: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((65.25, 0, 0), (65.75, 0, 4), (66.25, 8, 12), (66.75, 8, 8), (67.25, 0, 4),
                (67.75, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 556, 28)
