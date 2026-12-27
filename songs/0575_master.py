"""FUN!! MASTER"""
from song import *
e = start()
# 4: the zigzag is a ground gesture. Show each turn while
# the other hand taps on the right.
e.c.lines.clear()
e.cut(4.125, 4)
e.cut(4.5, 0)
e.slide((4.125, 3, 4), (4.25, 0, 4), (4.375, 4, 4), (4.5, 0, 4), ex=True)

# 10-16, 24, 46 and 54: only the first block of each
# staircase has an attack. Stay put on each tread and cross
# each trace on the way to the next one. Keep the other
# short, independently struck holds separate.
def steps(m, first, end, width, xs, gap=.125, air='', ex=False):
    e.drop(m, xs[0])
    pts = [(m, xs[0], width)]
    if m < first-gap:
        pts.append((first-gap, xs[0], width, False))
    for i, x in enumerate(xs[1:]):
        t = first+i*gap
        e.drop(t, x)
        pts.append((t, x, width))
    e.slide(*pts, (end, xs[-1], width), air=air, ex=ex)

steps(10.5, 10.75, 11+143/384, 4, (7, 9, 12))
steps(11.625, 11.75, 12, 4, (12, 9, 7))
e.drop(12, 0)
e.drop(12.1875, 5)
e.cut(12.125, 0)
e.slide((12, 0, 4), (12.0625, 0, 4, False), (12.125, 3, 4),
        (12.1875, 5, 4), (12.375, 5, 4))
e.drop(13.875, 0)
e.drop(14.3125, 0)
e.clear(14, 14.375, ('FLK',))
e.slide((13.875, 0, 5), (14.0625, 0, 5, False), (14.125, 3, 5),
        (14.1875, 5, 5), (14.25, 3, 5), (14.3125, 0, 5), (14.375, 0, 5))

# 15: reverse on the left and flow straight into the
# original narrowing curve. Do not ask for a seventh press.
xs = (12, 8, 4, 0, 4, 8)
for i, x in enumerate(xs):
    e.drop(15.125+i/8, x)
arm = e.long(15.875, 12)
arm.points[:0] = [(e.t(15.125+i/8), x, 4, True) for i, x in enumerate(xs)]
e.line(16.5, 5, 16.75, 11)
e.kind(16.5, 0, 'CHR')
e.line(16.5, 0, 17, 0)

# 16: the trace is directly outside the attack, 20 ms later.
# Flick to the edge instead of striking the adjacent key again.
flash = e.note(16.765625, 13)
flash.kind, flash.flick = 'FLK', 'R'

# 23: the first three sweeps arrive on a trace-headed
# hold. Slide into those stops; flick straight through
# the last one, which actually lets go to the right.
e.kind(22.875, 4, 'CHR')
for m, x in ((23.125, 0), (23.375, 8), (23.625, 0)):
    e.cut(m, x)
    e.clear(m, m+.05, ('FLK',))
    arm = e.long(m+3/64, x+4)
    arm.kind = 'SLD'
    arm.points.insert(0, (e.t(m), x, 4, True))
e.long(23.125, 0).ex = True
e.line(22.875, 4, 23.125, 0)
steps(24.25, 24.5, 25+1/384, 4, (5, 3, 0), .25, air='AIR')

# 33-37: the wide trace bridges the adjacent ends of two
# arcs. Pass through its centre and keep all four bends.
arm = e.long(33, 8)
for m, x in ((34, 4), (35, 8), (36, 4)):
    part = e.long(m, x)
    # Ease the last quarter on both sides into the shared key.
    centre = e.t(m)
    for curve in (arm, part):
        for i, (t, a, w, visible) in enumerate(curve.points):
            if abs(t-centre) < 96 and not visible:
                d = 2 * (1-abs(t-centre)/96)**2
                curve.points[i] = (t, round(a+d if a < 6 else a-d, 3), w, False)
    arm.points[-1] = (centre, 6, 4, True)
    arm.points.extend(part.points[1:])
    e.c.longs.remove(part)

# 41: both lifts reach the first pair of alternating taps.
for x, y, m in ((0, 3, 42.1875), (11, 8, 42.125)):
    e.kind(41.875, x, 'CHR')
    e.line(41.875, x, m, y)

steps(46.125, 46.25, 46.5, 5, (0, 4, 0), air='AIR')
steps(54.125, 54.25, 54.5, 5, (7, 11, 7), air='AIR', ex=True)

# 57: guard the repeat after the tip and hold the left up
# while the right hand makes the last wide return.
e.kind(57.1875, 5, 'CHR')
e.kind(57.875, 0, 'CHR')
e.line(57.875, 0, 58.5, 0)

# 19: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(19.875, 0, 20.375, 4)
# 27-32 and 66: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((27.75, 0, 4), (28.25, 0, 4), (32.75, 11, 8), (66.375, 0, 5)):
    e.line(m, x, m+0.25, y)
# 28: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(28.75, 0, 29.125, 4)
# 31: carry the right flick inwards to the next tap.
e.line(31.75, 11, 32, 8)
# 44, 45 and 53: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((44.875, 11, 11), (45.875, 0, 0), (53.875, 12, 7)):
    e.line(m, x, m+0.25, y)
save(e, 575, 29)
