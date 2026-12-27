"""ULTIM@TE☆BE∀M!! EXPERT"""
from song import *
from draft import span, trail
e = start()

# 1-89: a gold tap at an otherwise headless curve starts the
# curve. The real pickups at 1.25, 29, 29.375 and 81.5 are
# narrower than the strip that follows. Give the first two ticks
# to the pickup and keep the original body clear of its neighbour.
for m, k in ((1, 10), (1.25, 2), (8.5, 12), (12.5, 3), (12.5, 12),
             (19.375, 6), (19.625, 13), (19.875, 1), (21, 7), (23, 2),
             (27.375, 8), (27.625, 1), (27.875, 13), (29, 6), (29.375, 8),
             (31, 10), (31.375, 2), (32.375, 11), (33, 1), (33.375, 12),
             (34.375, 2), (40, 14), (42, 2), (51.25, 8), (58.5, 2),
             (68.25, 7), (81.25, 2), (81.5, 13), (89.25, 2), (89.25, 14)):
    n = e.note(m, k)
    l = e.long(m, k)
    if (n.cell, n.width) != l.points[0][1:3]:
        l.points[:1] = [(l.tick, n.cell, n.width, True), (l.tick + 2, *l.at(l.tick + 2), False)]
    l.ex = n.kind == 'CHR'
    e.c.notes.remove(n)

# 18 and 26: each half of the middle accent feeds one branch.
# Both hands lift off the outside edges. The returns at 4 start
# on real gold accents and keep their sharp turns.
for m in (18, 26):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick != e.t(m): continue
        x = 4 if l.points[-1][1] == 0 else 8
        l.points[:1] = [(l.tick, x, 4, True), (l.tick + 2, *l.at(l.tick + 2), False)]
        l.ex = True
for m, k in ((4.25, 14), (4.5, 1), (4.75, 14)): e.long(m, k).ex = True

# 11.625: keep the narrow step in the leftward swipe. The five
# traces across 16 form one rightward swipe, including the centre.
for m, a, way in ((11.625, 11.75, 'L'), (15.85, 16.125, 'R')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(a): n.kind, n.flick = 'FLK', way

# 20 and 28: the width opens into the next central tap just
# before release. Protect that tap even a 16th after the tip.
for m in (20.1875, 28.1875): e.kind(m, 7, 'CHR')

# 30 and 49.75: follow each guide in, pause on the repeated
# middle trace, then turn back. No new hold head at the stop.
for m, x, y in ((30, 13, 8), (30.25, 0, 5), (49.75, 13, 8)):
    e.drop(m + 1/12, y)
    e.clear(m, m + 1/4)
    e.glide(3, (m, x), (m + 1/12, y), (m + 1/8, y), (m + 5/24, x), ex=True)

# 30, 49-50, 94-97 and 106-107: the six narrow traces cross
# all sixteen keys in 208 ms. Follow them in one motion. The
# next pickup is at the opposite edge, not on the departing tip.
for m in (30.5, 30.75, 49.25, 49.5, 94.75, 95, 106.875, 107.125, 107.375):
    e.swipe(m, 14, 'L')
for m in (50, 50.25, 96.75, 97):
    e.swipe(m, 1, 'R')

# 32, 34 and 60: none of these three guides starts with a lift.
# Cross the other hand on the slider. Only 60 ends in an up flick.
e.c.lines = [l for l in e.c.lines if l.points[0][0] == e.t(35.125)]
for m, x, end, tip in ((32.625, 0, 32.875, 12), (34.625, 12, 34.875, 0),
                       (60.375, 12, 60.75, 0)):
    e.cut(m, x)
    e.cut(end, tip)
    e.glide(4, (m, x), ((m + end)/2, 6), (end, tip), ex=True,
            air='AIR' if end == 60.75 else '')

# 35: the left-hand guide actually flicks up at each change
# of side. Keep its shape and strike only on those trace beats.
e.cut(36, 4)
# 47-49 and 108-109: repeated up traces alternate between two
# stationary hands over a clear floor. Keep the lifts on lines
# and place one plate per original up trace, including the last.
e.clear(47.5, 49.25, ('FLK',))
for k in (2, 12):
    e.kind(47.25, k, 'CHR')
    e.line(47.25, k, 49)
e.clear(108.875, 109.75, ('FLK',))
e.add('CHR', 108.875, 1, 7)
e.line(108.75, 12, 109.625)
e.line(108.875, 2, 109.625)
for n in e.source.notes:
    m = n.tick / 384
    if n.trace and n.flick == 'U' and (35.125 < m <= 36 or 47.5 <= m <= 49 or 108.875 < m <= 109.625):
        e.plates((m, *span(n.cell, n.width), 5))

# 40.625, 99 and 100: follow the widening return and the two
# mirrored short guides. Leave the other hand's accents intact.
e.clear(40.625, 41)
e.cut(41, 1)
e.slide((40.625, 0, 4), (40.6875, 4, 5), (40.75, 5, 7), (40.8125, 7, 6),
        (40.875, 5, 7), (40.9375, 4, 5), (41, 0, 4), ex=True)
e.kind(41.0625, 2, 'CHR')
for m, x, y in ((99, 0, 5), (100, 9, 4)):
    e.cut(m, x)
    e.clear(m + 1/16, m + 5/16, ('FLK',))
    e.glide(7, (m, x), (m + 1/8, y), (m + 1/4, x), ex=True)

# 59: the three short outward guides each have a side flick at
# the tip. Let the holding hand lift opposite the real gold tap.
for m, x, y, tip, side in ((59.125, 7, 8, 11, 'AUR'), (59.375, 4, 3, 0, 'AUL'),
                            (59.625, 7, 8, 11, 'AUR')):
    e.cut(m, x)
    e.clear(m + 1/24, m + 1/6, ('FLK',))
    e.glide(5, (m, x), (m + 1/24, y), (m + 1/8, tip), air=side)

# 71-72: the four flicks sit right on unjudged releases. Lift
# off the actual strip. Nothing else needs hitting on its end.
for m, k, side in ((71, 13, 'AUR'), (71.1875, 2, 'AUL'), (71.375, 8, 'AIR'), (72, 7, 'AIR')):
    e.cut(m, k)
    e.long(m, k, end=True).air = side

# 94.375 and 96.375: a long and a moving guide meet at the
# first strip's unjudged release. Span that tip with one segment
# so the two paths cannot get spliced by the c2s reader.
for m, x, y, tip in ((94.375, 12, 8, 0), (96.375, 0, 4, 12)):
    e.drop(m, x)
    e.glide(4, (m, x), (m + 1/8, y), (m + 3/8, tip))
# 95.75: the gold traces pulse in width under a stationary hand.
# Keep those pulses on the strip and lift at the actual up trace.
e.cut(95.75, 10)
e.clear(95.75, 96.25, ('FLK',))
e.slide((95.75, 8, 7), *((n.tick/384, *span(n.cell, n.width), n.tick % 48 == 0)
        for n in e.source.notes if n.trace and e.t(95.75) < n.tick <= e.t(96.125)), ex=True, air='AIR')

# 110: one gold pickup and eleven one-lane traces, 29 ms apart.
# Adjacent two-key taps overlap and can miss even on a full swipe.
# Keep the original motion across all twelve steps, showing every
# fourth one. The other hand takes the centre lift. Both final
# guides flash in the jump after the last double.
e.clear(110, 110.375)
e.glide(2, (110, 14), (110.125, 9), (110.25, 4), (110.34375, 0), ex=True)
n = e.note(110.375, 8)
n.kind, n.flick, n.air = 'CHR', '', 'AIR'
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(110.875):
        e.c.crushes.extend(trail(g))

# 22, 25, 31 and 41: the moving edge reaches a separate attack
# only 62 ms later. Keep the widths, slides and simultaneous accents,
# protecting the repeat tap against a premature hit.
for m, k in ((22.3125, 0), (25.3125, 8), (31.6875, 7), (41.6875, 7)):
    e.kind(m, k, 'CHR')

# 5 and 7: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((5.25, 12, 8), (7, 12, 8), (7.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 5, 7, 26, 62 and 99: alternate the flicks over the rests, starting on
# the left.
for m, x, y in ((5.5, 0, 0), (7.5, 12, 12), (26.625, 0, 0), (62, 9, 7), (62.25, 0, 3), (99.25, 8, 9)):
    e.line(m, x, m+0.25, y)
# 28: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(28.375, 9, 28.625, 8)
# 43 and 63: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((43, 0, 0), (43, 11, None), (63.875, 0, None), (63.875, 9, 13)):
    e.line(m, x, m+0.25, y)
# 64: carry the left slide release inwards to the next tap.
e.line(64.75, 0, 65, 0)

# 69.75: start on the zigzag release, then alternate the widening ups.
# Each hand has 400 ms between lifts and the next chord is on the
# downbeat.
e.air(69.75, 5)
e.air(69+5/6, 4)
save(e, 783, 32)
