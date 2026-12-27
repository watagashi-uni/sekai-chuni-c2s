"""ダイダイダイダイダイキライ MASTER"""
from song import *
from draft import path, trail
e = start()

# 8: both real taps move in to the same trace-headed holds. Join each
# to its own guide so the second hand never has to re-hit the first.
e.clear(8.5, 8.75)
e.drop(8.5625, 7)
e.drop(8.6875, 7)
e.slide((8.5, 0, 3), (8.53125, 3, 4), (8.5625, 5, 6), (9, 5, 6), air='AIR')
e.slide((8.625, 13, 3), (8.65625, 9, 4), (8.6875, 5, 6), (9, 5, 6))

# 17-20: no retriggers for three measures. Carry the slow traces in
# one three-key stroke, crossing the other hand on the two fast guides.
# Its width distinguishes it from the two-key step of the original.
e.clear(17.375, 20.5, ('FLK',))
e.glide(3, (17.375, 0), (17.5, 0), (17.6875, 1), (17.9375, 3),
        (18, 10), (18.1875, 12), (18.375, 13), (18.5, 13), (18.6875, 11),
        (18.875, 8), (19, 8), (19.1875, 11), (19.375, 13), (19.5, 13),
        (19.6875, 12), (19.9375, 10), (20, 3), (20.1875, 1), (20.375, 0))

# 24: the stationary critical trace between the two outward gestures.
e.kind(24.375, 7, 'CHR')

# 26, 28: the centre keeps ringing while the other hand sweeps from
# each real gold attack across it to a short side hold. The four-tick
# centre flashes belong to the sustained part, not to new presses.
for m, side in ((26, 11), (28, 0)):
    e.c.longs = [l for l in e.c.longs if not e.t(m - .125) <= l.tick < e.t(m + .625)]
    e.clear(m, m + .625)
    e.slide(*[(m + dt, 5, 6) for dt in (-.125, 0, .25, .5, .625)], ex=True)
    for i, x in enumerate((side, 11-side, side)):
        a = m + i/4
        end = a + (.1875 if i == 2 else .125)
        e.slide((a, x, 5), (a + 4/384, 5, 6, False),
                (a + 8/384, 11-x, 5), (end, 11-x, 5),
                ex=True, air='AIR' if i < 2 else '')
    # The first trace, just one tick from each tip, overlaps its held
    # keys. The directed flick one tick later covers the rest of the sweep.
    e.cut(m + 241/384, 12 if side else 4)
    e.cut(m + 265/384, 6 if side else 9)
    for n in e.c.notes:
        if e.t(m + .625) < n.tick < e.t(m + .75):
            n.flick = 'R' if side else 'L'

# 30, 32: five quick strokes against a widening slide, all going out.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(32) <= n.tick < e.t(32.6):
        n.flick = 'L'

# 33: the short centre tap supplies both arms of the fork. Separate
# the two fingers on the shared hit and restore the full paths above.
e.cut(33, 6)
for l in e.c.longs:
    if l.tick == e.t(33):
        x = 5 if l.air == 'AUL' else 8
        l.points[:1] = [(l.tick, x, 3, True), (l.tick+2, 5, 6, False)]

# 41, 42, 45, 46: keep the tiny outward strokes from the real taps.
for m in (42, 46):
    e.add('FLK', m - .0625 + 3/384, 0, 4, flick='L')
    e.add('FLK', m + .0625 + 3/384, 12, 4, flick='R')

# 46: the narrow centre and the two flashing panels each start on a
# gold tap. Draw the inset lines over them without extra ground heads.
e.cut(46.5, 7)
centre = e.long(46.5, 7)
centre.ex = True
centre.points[:1] = [(centre.tick, 5, 6, True), (centre.tick+2, 7, 2, False)]
e.c.longs = [l for l in e.c.longs if not e.t(46.75) <= l.tick < e.t(47)]
e.clear(46.75, 47)
for g in e.source.longs:
    if e.t(46.75) <= g.tick < e.t(47):
        if g.points[0][2] > 10:
            span = path(g)
            span[:1] = [(g.tick, 0 if g.tick == e.t(46.75) else 11, 5, True),
                        (g.tick+2, *span[0][1:3], False)]
            e.c.longs.append(Long('SLD', span, ex=True))
        else:
            e.c.crushes.extend(trail(g, color='BLK'))

# 47-49: the gold taps are already the heads of the headless figures.
# Keep the shake, the alternating lifts and the final widening stop.
for m, key in ((47, 1), (48, 6), (48.5, 0), (48.6875, 11), (48.875, 6)):
    e.cut(m, key)
    e.long(m, key).ex = True

# 57-58: both sides stay held through the alternating shakes and the
# speed jumps. Preserve every sampled edge and join the straight spans.
e.clear(57, 58.25)
for l in e.c.longs:
    if l.tick >= e.t(57):
        l.kind = 'SLD'

# 9, 10 and 13: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((9.5, 8, 13), (10, 5, 5), (13.875, 8, 11)):
    e.line(m, x, m+0.1875, y)
# 12 and 16: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((12.25, 11, 8), (16.25, 3, 5)):
    e.line(m, x, m+0.1875, y)
# 17: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(17, 0, 17.375, 0)
# 21: hold both slide releases up to the next chord.
e.line(21, 0, 21.25, 0)
e.line(21, 8, 21.25, 12)
# 25-33: hold both lifts through the rest. Only the side with a new hit
# needs to land.
for m, x, y in ((25, 0, 0), (25, 8, None), (27, 0, None), (27, 8, 11), (29, 0, 0), (29, 8, None),
                (31, 0, None), (31, 8, 11), (33.25, 0, 0), (33.25, 8, None)):
    e.line(m, x, m+0.1875, y)
# 42: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(42.125, 0, 42.375, 4)
save(e, 722, 30)
