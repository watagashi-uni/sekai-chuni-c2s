"""エンヴィキャットウォーク MASTER"""
from song import *
from draft import span
e = start()
e.c.lines.clear()

# 0-3: separate the two little outward sweeps and the
# actual lifts. The next two pairs of guides run back in.
# Keep the short returns, with their sharp corners at 2.
e.clear(0, 3.5)
for x in (0, 11): e.add('CHR', 0, x, 5)
for m, x, mid, tip in ((.125, 5, 3, 1), (.375, 8, 10, 12),
                       (1.125, 8, 10, 12), (1.375, 5, 3, 1)):
    e.glide(3, (m, x), (m + 1/16, mid), (m + 1/8, tip), ex=True,
            air='AIR' if m == .375 else '')
for m, x, y in ((1.5, 12, 8), (1.75, 1, 5)):
    e.slide((m, x, 3), (m + .125, y, 3), ex=True)
for m, x in ((2, 7), (2.25, 3)):
    e.glide(2, (m, x), (m + 1/16, x+4), (m + 1/8, x), ex=True)
for m, x in ((.6875, 7), (.875, 1), (2.5625, 5), (2.75, 3)):
    e.add('CHR', m, x, 2 if x in (7, 3) else 3, air='AIR')
for m, x, w in ((1.75, 12, 3), (2.5, 11, 2), (2.6875, 8, 3)):
    e.add('CHR', m, x, w)
e.long(2.875, 14).ex = True
e.slide((3.125, 0, 5), (3.25, 5, 6), (3.375, 3, 10), (3.5, 0, 16), ex=True)
e.line(3.5, 12, 4, 11)

# 4-9, 17, 20-22 and 64: use the actual gold pickups
# for the headless curves. Keep the wide tap on the first
# frame where the strip is narrower than the strike.
for m, k in ((4.25, 12), (5.25, 12), (6.25, 1), (7.25, 1),
             (8.25, 8), (9.25, 8), (20.25, 1), (21.25, 1), (22.25, 1), (64.75, 6)):
    l, n = e.long(m, k), e.note(m, k)
    if n.width > l.points[0][2]:
        l.points[:1] = [(l.tick, n.cell, n.width, True), (l.tick + 2, *l.at(l.tick+2), False)]
    l.ex = True
    e.c.notes.remove(n)
e.cut(17, 7)
for l in e.c.longs:
    if l.tick == e.t(17): l.ex = True

# 15, 42 and 47: direct both hands along the actual short
# strokes. At 23 let the left trace widen until it meets
# the held right strip. At 27 move into the centre hold
# from the left tap and let the other hand sweep inward.
for n in e.c.notes:
    if n.kind != 'FLK': continue
    if n.tick//384 == 15: n.flick = 'L'
    if n.tick//384 in (42, 47): n.flick = 'R'
e.clear(23.5, 24, ('FLK',))
e.slide((23.5, 0, 4), (23.625, 1, 5), (23.75, 3, 6), (23.875, 4, 8), ex=True)
e.cut(27.5, 1)
e.cut(27 + 33/64, 4)
e.note(27 + 33/64, 9).flick = 'L'
l = e.long(27 + 17/32, 7)
l.points.insert(0, (e.t(27.5), 0, 5, True))

# 18, 45 and 52: protect the returning tap on the released keys.
for m, k in ((18.6875, 6), (45.6875, 12), (52.4375, 1)): e.kind(m, k, 'CHR')
# 48 and 51: hold the accent above the other curve, then
# carry the wide lift through the break to the next pair.
e.line(48, 13, 48.625, 8)
e.kind(51, 8, 'CHR')
e.line(51, 8, 52, 12)

# 60: keep the three real pickups. The two hands travel
# left to their stationary parts before brushing back right.
# 60.875: they travel right, pause, then brush out left.
e.clear(60, 60.625)
e.clear(60.875, 61)
e.c.longs = [l for l in e.c.longs if not e.t(60) < l.tick < e.t(61)]
e.slide((60, 5, 6), (60.03125, 11, 5), (60.25, 11, 5), ex=True, air='AIR')
e.slide((60.25, 0, 5), (60.28125, 5, 6), (60.5, 5, 6),
        (60.53125, 0, 5), (60.625, 0, 5), ex=True)
e.slide((60.5, 12, 4), (60.53125, 7, 4), (60.625, 7, 4), ex=True)
e.slide((60.875, 0, 4), (60.90625, 5, 4), (61.125, 5, 4), ex=True)
e.slide((60.875, 5, 6), (60.90625, 11, 5), (61.25, 11, 5), ex=True)
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(60.625) < n.tick < e.t(61.5):
        n.flick = 'R' if n.tick < e.t(61) else 'L'
l = e.long(61.5, 1)
l.ex, l.air = True, 'AIR'
# 65: the short inward guide starts with a tap, no lift.
e.cut(65.5625, 12)
e.cut(65.75, 9)
e.glide(4, (65.5625, 12), (65.625, 11), (65.6875, 9), (65.75, 8))
# 70 and 72: restore the repeated right lifts as the hits widen.
for m in (70, 72, 72.125): e.air(m, 12, 'AUR')
e.line(70.125, 5, 70.625, 5)
e.line(71.125, 4, 71.625, 1)

# 77: both holds feed the mirror returns. Stay down until
# the two up traces, including both visits to the centre.
e.clear(77.4375, 78.125)
for m, x in ((77.4375, 0), (77.5, 11)):
    l = e.long(m, x)
    l.kind, l.ex, l.air = 'SLD', True, 'AIR'
    l.points += [(e.t(77.75 + i/16), 5 if i%2 else x, 6 if i%2 else 5, True)
                 for i in range(1, 5)]

# 81-82: preserve the stops, the narrow return and the
# two real lifts. Keep the fast diagonal between them.
e.clear(81, 82.125, ('FLK',))
e.hold(81.0625, 81.1875, 7, 2, ex=True)
e.glide(3, (81.25, 11), (81.3125, 8), (81.375, 5), (81.4375, 3), ex=True)
e.add('CHR', 81.5625, 8, 3)
for m, x, way in ((81.6875, 1, 'R'), (81.75, 4, 'R'), (81.8125, 9, 'L'), (81.875, 5, 'L')):
    e.add('FLK', m, x, 3, flick=way)
for m, x in ((81.9375, 11), (82.0625, 0)): e.add('CHR', m, x, 5, air='AIR')

# 83: the first rightward sweep meets the stationary right
# hand. The second crosses it and runs into the long tremolo.
e.cut(82.9375, 8)
e.long(82.9375, 8).ex = True
e.clear(83, 83.5)
for n in e.source.notes:
    if e.t(83) <= n.tick < e.t(83.1875) and n.trace:
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='R')
l = e.long(83.5, 13)
l.points[:0] = [(e.t(83.25), 0, 5, True), (e.t(83.375), 5, 6, True)]
l.ex = True

# 0: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(0.875, 1, 1.375, 5)
# 2: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(2.75, 3, 3.125, 0)
# 4, 6, 20, 31 and 54: sustain the flicks over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((4.75, 12, 12), (6.75, 0, 0), (20.75, 0, 0), (31, 11, 11), (54.25, 0, 3),
                (54.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 18, 29, 50, 62 and 78: sustain the flicks over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((18.375, 11, 11), (29.625, 11, 7), (50, 0, 0), (62.875, 0, 0), (78.75, 11, 8)):
    e.line(m, x, m+0.25, y)
# 49: hold both lifts up to the next chord.
e.line(49, 0, 49.25, 0)
e.line(49, 11, 49.25, 12)
# 60: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((60, 0, 0), (60.25, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 595, 30)
