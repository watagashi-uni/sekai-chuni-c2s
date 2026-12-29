"""Internet Junk Junkie MASTER"""
from song import *
from draft import path, span
e = start()
source = load_pjsk(sys.argv[1])

# 0: the gold attack already starts the centre motion. Follow the
# vibrating guide into the headless strip through the opening jump
# without a second attack. Keep the flares and the narrowing outline.
g = next(g for g in source.longs if g.kind == 'GUIDE' and g.tick == 0)
e.cut(0, 7)
l = e.long(.25, 7)
l.points[:0] = path(g)[:-1]
l.ex = True

# 6.75 and 62.75: stationary up traces on the right. The line's
# action takes the last pulse. The left can tap independently, with
# no matching ground stroke required underneath a plate.
for m in (6.75, 62.75):
    e.cut(m + .25, 12)
    e.clear(m, m + .25, ('FLK',))
    for i in (1, 2, 3): e.plates((m + i/16, 9, 7, 5))

# 9.875, 10.25 and 90.75: both hands brush out immediately,
# within 30 ms. Keep them on the floor until the brushes finish.
for m in (9.875, 10.25):
    for k in (5, 11): e.air(m, k, '')
e.air(90.75, 7, '')
# 10.758: two wide traces lead away from the common tip. Both
# hands can follow outwards without striking a gold note there.
n = e.note(10 + 97/128, 12)
n.kind, n.flick = 'FLK', 'R'

# 17, 92 and 94: pairs of plain traces move only a few keys while
# the other hand strikes or lifts. Keep each pickup, follow the
# narrow guides at 17 and their wider answers at 92 and 94.
for m, width, x, mid, tip in (
        (17.125, 3, 8, 11, 13), (17.375, 3, 5, 2, 0),
        (17.625, 3, 8, 11, 13), (17.875, 3, 5, 2, 0),
        (92.125, 5, 4, 7, 9), (92.375, 5, 7, 4, 2),
        (94.125, 5, 4, 7, 9), (94.375, 5, 7, 4, 2)):
    e.cut(m, x)
    e.clear(m + 1/16, m + 3/16, ('FLK',))
    e.glide(width, (m, x), (m + 1/16, mid), (m + 1/8, tip))
# The right hand reaches these wide offbeats a 16th early at
# the end of the slide. Keep the strikes there as gold taps.
for m in (17.3125, 92.3125, 94.3125): e.kind(m, 12, 'CHR')

# 30.375: the free hand closes to the left and both hands lift.
# 31.5 and 33.5: the trace side is on a held strip. Keep its
# flick as a rub while the other hand takes the gold tap.
e.clear(30.375, 30.51)
e.slide((30.375, 3, 8), (30.4375, 1, 8, False), (30.5, 0, 8), ex=True, air='AIR')
# 34.75: a trace starts the zigzag, the end flicks out to the right.
l = e.long(34.75, 1)
l.ex, l.air = True, 'AUR'

# 50.375: the right arc has the only head and release. The left
# mirror is unjudged. Draw its two edges and the gold boundary
# around the slow centre pattern without adding a second attack.
left = next(l for l in e.c.longs if l.tick == e.t(50.375) and not l.air)
e.c.longs.remove(left)
border = next(g for g in source.longs if g.tick == e.t(51) and g.kind == 'GUIDE')
for side in (0, 1):
    e.draw(*((t/384, x + .5 + side*(w - 1)) for t, x, w, _ in left.points), color='YEL')
    # Keep the boundary outside the rounded holds at 53 and 55.
    e.draw(*((t/384, x + .05 + side*(w - .1)) for t, x, w, _ in path(border)), color='YEL')
# 54: the narrow second trace only 12 ms after the first is the
# end of the left brush, not a new tap.
for m in (54, 54.5):
    n = e.note(m + 1/96, 4)
    n.kind, n.flick = 'FLK', 'L'

# 70.125: two genuine taps already cover the slightly wider traces
# on them. A parallel hold would double the action.
e.drop(70.125, 7)
# 70.75 and 82.75: the line takes the stationary hand through the
# two plain traces at +1/32 and +3/32. They have no flick or new
# ground attack, so compare lists those four. Use plates only for
# the actual repeated up strokes. At 82.75 restore the rest of the
# full tap for the right hand.
for m, x in ((70.75, 11), (82.75, 0)):
    e.clear(m, m + .26, ('FLK',))
    if x == 0: e.place(m, 0, 5, 11)
    e.add('CHR', m, x, 5)
    e.line(m, x + 1, m + .25)
    for n in source.notes:
        if not (n.trace and n.flick == 'U' and e.t(m) < n.tick < e.t(m + .25)): continue
        # 71.125 has a tap ending at 13. Keep the last two plates
        # inside the same flick but clear of its landing keys.
        a = 13 if m == 70.75 and n.tick >= e.t(70.9375) else x
        e.plates((n.tick/384, a, x + 5 - a, 5))
# 71: keep the final up on the same three exposed keys.
e.action_span(71, 13, 3)

# 76.75: the left strip crosses a gold right pickup, then returns
# to its starting edge for the up flick. Keep both full trajectories.
e.drop(76.78125, 4)
e.clear(76.75, 77.01)
l = e.long(76, 1)
l.points.extend([(e.t(76.875), 11, 5, False), (e.t(77), 0, 5, True)])
l.air = 'AIR'
e.slide((76.75, 11, 5), (76.875, 0, 5, False), (77, 11, 5), ex=True)

# 84-96: at 205 BPM each quarter is 293 ms. Keep alternating
# accents over paired eighths, but stay grounded through the groups
# where the same hand must return for three quick centre taps.
for m in (84.75, 89.5): e.air(m, 12, 'AUR')
for m in (87.5, 87.75, 95.5, 95.75): e.air(m, 1, 'AUL')
for m in (86.75, 88.5, 88.75, 89.75): e.air(m, 7, '')
# 98.375-98.75: PJSK's alternating full traces are already covered
# by the two shifting strips. Preserve all their width changes.

# 26 and 74: keep both hands up from the slide releases to the next
# pair of hits.
for m, x, y in ((26.75, 0, 0), (26.75, 8, 8), (74.75, 0, 0), (74.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 28, 30 and 32: keep both hands up from the lifts to the next pair of
# hits.
for m in (28.5, 30.5, 32.5):
    e.line(m, 0, m+0.5, 0)
    e.line(m, 8, m+0.5, 8)
# 34: both hands rise on the chord. Land the left on the slide and let
# the right finish in the air.
e.line(34.5, 0, 34.75, 0)
e.line(34.5, 8, 34.75)
# 41: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(41, 3, 41.25, 1)

# 7.5-8.625: take the inner of each pair with the free hand and finish
# on the outside. The next middle tap is back on the first hand, 293 ms
# later.
e.air(7.5, 7, 'AUR')
e.air(8, 1, 'AUL')
e.air(8.5, 4, 'AUR')
save(e, 697, 33)
