"""Help me, ERINNNNNN!! MASTER"""
from song import *

e = start()
e.c.lines.clear()

# m3: brush off the moving tip into the right slide. Protect
# its head and leave the two flicks clear of the grey guide.
e.c.crushes.clear()
e.long(4, 8).ex = True

# m10-11: each lift lasts until that hand returns on the middle
# keys. The other hand is still moving outwards on the floor.
for m, x in ((10, 0), (10.5, 12), (11, 0)):
    e.line(m, x, m + .5)

# m13/21: both hands swipe in parallel, not away from centre.
# m20/76: alternate the inward strokes. In m61/69/77 the
# longer right-hand sweep continues to the left of its tap.
for m, way in ((13.25, 'L'), (13.75, 'R'), (20, 'R'), (20.25, 'L'),
               (20.5, 'R'), (20.75, 'L'), (21.25, 'R'), (21.75, 'L'),
               (61.75, 'L'), (69.25, 'L'),
               (69.75, 'L'), (76.25, 'L'), (76.375, 'R'), (76.5, 'L'),
               (76.625, 'R'), (76.75, 'L'), (76.875, 'R'), (77.25, 'L'),
               (77.75, 'L')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m + .125) and n.kind == 'FLK':
            n.flick = way
for n in e.c.notes:
    if e.t(76) < n.tick < e.t(76.1) and n.kind == 'FLK':
        n.flick = 'L' if n.cell >= 8 else 'R'

# m29/37: each hand moves only four cells in 162 ms. A slow
# swipe stopping on the final centre can miss the last flick.
# Continue the two guides straight from their tips and lift in
# the indicated direction. Keep both old ends as visible steps.
for m, direction in ((29, -1), (37, 1)):
    e.clear(m + .4, m + .51, ('FLK',))
    for key in (8, 13 if m == 29 else 1):
        l = e.long(m + .375, key, end=True)
        _, x, width, _ = l.points[-1]
        l.points.append((e.t(m + .5), x + 4*direction, width, True))
        l.air = 'AUL' if direction < 0 else 'AUR'

# m50: a single head opens out and forks. The right prong has
# no attack or release. Draw its outline only after the fork. This unjudged prong is the
# early release in compare. Keep the shared step on the main arc.
e.c.longs = [l for l in e.c.longs if not (l.tick == e.t(50.875) and l.points[-1][1] == 10)]
body = e.long(50.875, 7)
body.points = [(e.t(51.125), x, w, True) if t == e.t(51.125)+1 else (t, x, w, show)
               for t, x, w, show in body.points]
e.draw((51.125, 9), (51.1875, 9), (51.21, 9.2), (51.23, 9.5),
       (51.25, 10.4), (51.25, 11.6), (51.23, 12.5), (51.21, 12.8),
       (51.1875, 13), (51.125, 13), color='YEL')

# m45/53: the upward traces alternate between different keys
# with a string of taps alongside. Leave them as single flicks.
# m53: the two traces follow the gold key on a slow diagonal.
e.cut(53.5, 12)
e.cut(53.625, 9)
e.cut(53.75, 7)
e.glide(4, (53.5, 12), (53.625, 9), (53.75, 7), ex=True)

# m65: the right hold runs into a return stroke in 41 ms.
# Turn the old end into a relay and lift out on the right.
e.drop(65.5, 11)
e.drop(65.78125, 9)
e.slide((65.5, 11, 5), (65.75, 11, 5), (65.875, 5, 5), (66, 11, 5), air='AUR')

# m86-95: these are names drawn with unjudged strokes. Restore
# the actual taps and put one letter over each one, with the
# last two sharing the wide beat at the end of m90-93.
e.c.longs = [l for l in e.c.longs if not 86 <= l.tick/384 < 96]
for n in e.c.notes:
    if 86 <= n.tick/384 < 96:
        n.kind = 'TAP'

# Each glyph is ten units square, with y increasing up the lane.
kana = {
    'メ': [[(1, 0), (3.8, 2.1), (6, 4.5), (7.6, 7), (8.7, 10)],
           [(1.3, 7.4), (4.7, 5.7), (7.6, 3.8), (9.5, 2.1)]],
    'イ': [[(0, 4), (4.2, 5.8), (7.2, 7.8), (9.4, 10)], [(5.8, 6.9), (5.8, 0)]],
    'コ': [[(.7, 9), (9, 9), (9, 1), (.7, 1)]],
    'カ': [[(.3, 7.1), (9, 7.1), (8.8, 3.2), (8.2, .5), (6, .8)],
           [(4.8, 10), (4.4, 6.2), (3.8, 3.8), (2.7, 1.8), (.5, 0)]],
    'ト': [[(2.6, 10), (2.6, 0)], [(2.6, 6.7), (5.4, 5.8), (9.4, 4)]],
    'ミ': [[(1.2, 9.9), (5.5, 9.2), (8.6, 8.2)],
           [(1.8, 5.6), (5.2, 5), (8.1, 4.1)], [(.6, 2.3), (5.5, 1.4), (9.3, 0)]],
    'ネ': [[(3.5, 10), (6, 9.2)], [(1.1, 7.3), (8.4, 7.3), (6.6, 5.4),
           (3.8, 3.7), (0, 2.2)], [(5, 4.4), (5, 0)], [(6, 4.1), (10, 2.1)]],
    'リ': [[(1.9, 9.6), (1.9, 4.2)], [(8.3, 10), (8.3, 5.8), (8, 3.6),
           (7, 2), (5.5, .9), (3.5, 0)]],
    'ン': [[(.7, 9.2), (4, 7.1)], [(1, .6), (4.2, 1.6), (6.8, 3.5),
           (8.4, 5.5), (9.7, 8.4)]],
    'レ': [[(1.1, 9.8), (1.1, .5), (4.7, 1.8), (7.4, 3.6), (9.5, 6)]],
    'ク': [[(4.2, 10), (2.6, 7.2), (.3, 5.2)], [(3.5, 8.4), (9, 8.4),
           (8.1, 5.8), (6.8, 3.4), (4.6, 1.5), (1.6, 0)]],
    'ル': [[(2.7, 9), (2.6, 5), (2.2, 2.3), (.4, 0)],
           [(5.7, 10), (5.7, .6), (8, 2.2), (10, 5)]],
}
for plain, voiced in (('カ', 'ガ'), ('ク', 'グ')):
    kana[voiced] = kana[plain] + [[(7, 10.6), (8, 8.9)], [(9.3, 11), (10.3, 9.3)]]

# The horizontal strokes of コ and カ vanish if spread over a
# single tick. Use short neighbouring pieces for those crossbars.
def letter(tick, centre, glyph):
    def ink(a, b, dt=0):
        write(e, (tick+9+dt)/384, 3/384, [[a, b]], centre-2.6, .52, 'YEL')

    for stroke in kana[glyph]:
        for (x, y), (u, v) in zip(stroke, stroke[1:]):
            if y == v:
                count = round(abs(u-x)*1.4)
                step = (u-x)/count
                for i in range(count):
                    ink((x+i*step, y-.5), (x+(i+1)*step, y+.5))
            else:
                ink((x, y), (u, v))
                if abs(x-u) >= 3 and abs(y-v) <= 2:
                    for dt in (-1, 1):
                        ink((x, y), (u, v), dt)


for m, name in ((86, 'メイコ'), (87, 'メイコ'), (88, 'カイト'), (89, 'カイト'),
                (90, 'カガミネリン'), (91, 'カガミネリン'), (92, 'カガミネレン'),
                (93, 'カガミネレン'), (94, 'メグリネルカ'), (95, 'メグリネルカ')):
    letters = iter(name * 2 if m < 90 else name)
    taps = sorted((n for n in e.c.notes if n.tick//384 == m), key=lambda n: n.tick)
    for n in taps:
        for centre in ((4, 12) if n.width == 16 else (n.cell + n.width/2,)):
            letter(n.tick, centre, next(letters))

# m96/97: each pair of guides spells 39. Keep the two taps
# down to the matching up flicks, and draw the digits on top.
for m in (96, 97):
    e.clear(m, m + .3)
    for x, digit in ((0, 3), (8, 9)):
        e.hold(m, m + .25, x, 8, ex=m == 97, air='AIR')
        write(e, m + .04, .17, FIGURES[digit], x+4, 2.25)

# m103: sustain the last full-width lift over the break.
e.line(103.5, 8, 104.5)

# m104-106: four gold trace chevrons, each with a sharp turn.
# The final wide trace lifts the hand already on that tip.
for m, x, y in ((104.625, 0, 8), (105.125, 11, 3), (105.625, 3, 11), (106.125, 8, 0)):
    e.cut(m, x)
    e.cut(m + .375, x)
    e.glide(5, (m, x), (m + .1875, y), (m + .375, x),
            ex=True, air='AIR' if m == 106.125 else '')

# 3-5 and 58-62: carry the right-hand slide releases to the next slides
# while the left hand takes the long notes.
for m in (3, 3.5, 5, 5.5, 58.5, 62.5):
    e.line(m, 9, m+0.25, 9)
# 6 and 59: keep both hands up from the slide releases to the next pair
# of hits.
for m, x, y in ((6, 1, 3), (6, 9, 9), (59, 0, 5), (59, 9, 11)):
    e.line(m, x, m+0.25, y)
# 60, 66, 70 and 82: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((60.25, 12, 11), (60.75, 12, 8), (66.5, 0, 0), (70, 0, 0), (70.5, 12, 12),
                (82.875, 12, 8)):
    e.line(m, x, m+0.25, y)
# 66: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(66, 11, 66.25, 11)
# 72: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(72, 11, 72.25, 11)
# 96: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(96.25, 0, 96.5)
e.line(96.25, 8, 96.5, 8)

# 81.625: the wide key at the end of the three flicks belongs to the
# left hand. Put the right lift between the two lefts.
e.air(81.625, 8, 'AUR')
save(e, 502, 30)
