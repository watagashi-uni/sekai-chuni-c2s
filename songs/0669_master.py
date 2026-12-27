"""げんてん MASTER"""
from song import *
e = start()
# m1: four traces walk right. m19: the same gold tap starts
# the winding slide and a short left swipe, not two attacks.
e.note(1, 6).flick = 'R'
e.cut(19, 5)
e.long(19, 5).ex = True
n = e.note(19+1/64, 2)
n.kind, n.flick = 'FLK', 'L'

# m25: each guide goes inwards while the other hand lifts
# outwards. The last swipe lands on a head in just 27 ms.
for n in e.c.notes:
    if e.t(25) < n.tick < e.t(25.6) and n.kind == 'FLK':
        n.flick = 'L' if e.t(25.25) < n.tick < e.t(25.5) else 'R'
e.long(25+17/32, 5).ex = True

# m33, 35, 61 and 63: the two outer traces are simultaneous
# ups on the same beat as the taps. Keep the pair, then follow
# the two hands moving inwards on the full-width accents.
for m, kind in ((33, 'TAP'), (61, 'CHR')):
    e.clear(m+.25, m+.26)
    e.clear(m+.5, m+.51)
    e.clear(m+2, m+2.51)
    for dt, x, w in ((.25, 0, 7), (.5, 0, 4), (2, 0, 4),
                     (2.25, 1, 4), (2.5, 3, 4)):
        e.add(kind, m+dt, x, w, air='AIR')
        e.add(kind, m+dt, 16-x-w, w, air='AIR')

# m37: all four widening slides reach the left edge together.
# Hold them there under the full-width attack. Lift the free
# hand on the first release and the holding hand on the last.
e.long(37.75, 7, end=True).air = 'AIR'

# m40: the hands cross. The left can lift on the right edge
# while the right prepares the next right-side accent.
e.long(40.75, 3).air = 'AIR'
e.long(40.75, 13).air = ''

# m41-45: the first slide continues without a fresh attack
# through the shaking strip. The wide taps over it, and those
# over m8, 15, 26-27, 31-32, 55, 59-60 and 65 are in PJSK.
l = e.long(41.5, 2)
r = e.long(41.75, 7)
l.points[-1:] = r.points
l.air = r.air
e.c.longs.remove(r)
for i in range(3):
    # m45: split the three full-width 32nds between hands.
    e.place(45.75+i/32, 7, 8*(i%2), 8)

# m51: hold the centre with one hand. Flick the rightmost
# end twice, leaving the intervening one on the ground.
e.long(51, 13).air = 'AUR'

# m52: the four-tick exits are outward then inward swipes.
# m53: each growing chord lifts the previous half and starts
# the next half. Restore the alternating ups on those ends.
for m, x, way in ((52.125, 12, 'R'), (52.375, 3, 'L'),
                  (52.625, 7, 'L'), (52.875, 8, 'R')):
    n = e.note(m+4/384, x)
    n.kind, n.flick = 'FLK', way
e.clear(53, 53.51)
e.add('CHR', 53, 4, 4, air='AIR')
for i, x in enumerate((10, 4, 12, 3, 11)):
    l = e.long(53+i/8, x)
    l.ex = True
    if i < 4:
        l.air = 'AIR'

# m54-55 and 65: the unjudged gold blocks on the short
# strips are musical notes and letters. Draw them in black,
# including the oval heads and the cross strokes of MEIKO.
e.c.crushes[:] = [z for z in e.c.crushes if z.tick//384 not in (54, 55, 65)]


def ink(m, t, x, *lines):
    for line in lines:
        e.draw(*[(m+(t+y)/384, x+a) for a, y in line], color='BLK')
        for (a, y), (b, v) in zip(line, line[1:]):
            if abs(b-a) >= 2 and abs(y-v) < abs(b-a):
                e.draw((m+(t+y-1)/384, x+a), (m+(t+v-1)/384, x+b), color='BLK')


for i, x in enumerate((10, 10/3, 26/3, 2, 22/3, 10/3, 26/3)):
    t = 149 + i*48 if i < 5 else 404 + 41*(i-5)
    ink(54, t, x, arc(0, 4, 1.3, 4, 0, 2, 10), [(1.3, 4), (1.3, 34)])
    if i < 5:
        ink(54, t, x, [(1.3, 34), (1.9, 29), (4.5, 22), (5, 17), (4.1, 12)])

# m57: "20th" sits between the paired taps and paired ups.
# Hold each half for that single eighth. The seven strokes
# are decorations, not slide heads to strike midway through.
e.c.longs[:] = [l for l in e.c.longs if l.tick != e.t(57+33/64)]
e.clear(57.5, 57.64)
for x in (0, 8):
    e.hold(57.5, 57.625, x, 8, air='AIR')
ink(57, 198, 0, [(.6, 27), (.9, 33), (2, 36), (3, 33), (3.4, 27),
                 (3.1, 21), (.6, 1), (3.5, 2)],
    arc(6, 18, 1.45, 17, 0, 2, 16),
    [(9.6, 26), (9.6, 5), (10, 2), (11, 4)], [(8.4, 18), (11, 19)],
    [(12.4, 26), (12.4, 1)], [(12.4, 13), (13.4, 18), (14.3, 18),
                                 (15, 14), (15, 1)])

# m63: show the three real outward strokes a few ticks after
# the taps. m65 spells MEI over KO on the single hold.
for i, (x, w) in enumerate(((11, 4), (1, 6), (9, 7))):
    e.add('FLK', 63.75+i/16+4/384, x, w, flick='L' if i == 1 else 'R')
ink(65, 243, 0, [(1, 0), (1, 30), (3.5, 14), (6, 30), (6, 0)],
    [(11.8, 30), (8.5, 28), (8.5, 1), (11.8, 3)],
    [(8.5, 15), (11.4, 17)], [(14.2, 30), (14.2, 0)])
ink(65, 209, 0, [(2, 0), (2, 30)], [(7, 30), (2, 12)], [(3.2, 17), (7, 0)],
    arc(12, 15, 2.3, 15, 0, 2, 16))

# m69-72: the guides turn back inwards. At the last full
# tap the left hand has finished returning to the edge.
for m, way in ((69.25, 'L'), (70.25, 'R'), (71.25, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m+1/16):
            n.flick = way
e.note(72+5/32, 5).flick = 'R'

# m72: the last trace is another up, with no ground landing.
# Put the six intermediate ups on the line and end in the air
# exactly at the boundary before the scroll leaps.
e.cut(72.9375, 7)
e.plates(*[(72+i/32, 5, 6, 5) for i in (20, 22, 24, 26, 28, 29)])

# m50 and 67-68: the expanding edges form the point of each
# heart. Its two unjudged caps are too short to survive the
# ordinary mark filter, so outline them on the same strips.
for g in load_pjsk(sys.argv[1]).longs:
    if g.head or g.end or g.kind != 'SLD' or g.tick//384 not in (50, 67, 68):
        continue
    t, a, w, _ = g.points[0]
    x = a+w/2
    h = g.last - t
    mid = 8 if h == 11 else 32/3 if x > 8 else 16/3
    outer = a if x < mid else a+w
    ink(0, t, 0, [(mid, -2*h-1), ((mid+outer)/2, -h), (outer, 0)],
        arc(x, 0, w/2, h, 0, 1, 7))

# 9: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(9, 0, 9.1875, 0)
e.line(9, 11, 9.1875)
# 23-35: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((23.75, 3, 4), (23.75, 11, 12), (27.5, 0, 0), (27.5, 11, 11), (31.75, 0, 0),
                (31.75, 11, 12), (33.5, 0, 0), (33.5, 12, 12), (35.5, 3, 3), (35.5, 9, 8)):
    e.line(m, x, m+0.25, y)
# 55 and 61: hold both lifts up to the next chord.
for m, x, y in ((55.5, 0, 0), (55.5, 12, 11), (61.5, 0, 0), (61.5, 12, 12)):
    e.line(m, x, m+0.25, y)
# 59: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(59.0625, 0, 59.25, 0)
# 59: carry the left slide release outwards to the next tap.
e.line(59.75, 3, 60, 0)

# 69-72: the inner tips catch the edge of the other hand’s tap three
# times. The return at 72.25 runs straight into the wide strike.
for m, x in ((69.375, 1), (70.375, 8), (71.375, 1), (72.25, 0)): e.kind(m, x, 'CHR')
save(e, 669, 31)
