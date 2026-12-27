"""Sage MASTER"""
from song import *
from draft import path, span, trail
e = start()
source = load_pjsk(sys.argv[1])


def sweep(a, b, ex=False, air='', final_trace=False):
    ns = [n for n in source.notes if e.t(a) <= n.tick <= e.t(b)
          and (not final_trace or n.tick != e.t(b) or n.trace)]
    e.slide(*((n.tick/384, *span(n.cell, n.width), n in (ns[0], ns[-1]))
              for n in ns), ex=ex or ns[0].crit or ns[0].trace, air=air)

# m9 and 13. The outside hand flicks, then starts the short
# slide. The opposite hand is free for the next centre flick.
e.air(9.3125, 9)
e.air(13.3125, 5)

# m29.625. One real crossing with a delayed, unjudged echo.
# Draw the echo. Both branches at 33.75 and 65, on the other
# hand, have distinct flicks to hit, so retain both paths.
echo = next(l for l in e.c.longs if l.tick == e.t(29.625) and not l.air)
e.c.longs.remove(echo)
g = next(l for l in source.longs if l.tick == e.t(29.625) and not l.head)
e.c.crushes.extend(trail(g))
for l in e.c.longs:
    if l.tick == e.t(33.75) and l.kind == 'SLD' or l.tick == e.t(65) and l.points[-1][1] == 0:
        l.ex = True

# m43-46. All seven narrow runs move right in four steps, 69 ms
# apart. Even when they cross the widening left slide they are
# played with the other hand. Restore that slide's own outline,
# without duplicate visible nodes for the right-hand runs.
wide = e.long(42.875, 2)
wide.points = path(next(g for g in source.longs if g.tick == wide.tick))
e.clear(43.25, 46.5, ('FLK',))
for i in range(7):
    m = 43.25 + i/2
    sweep(m, m + .125)

# m50, 54 and 63. The first two swipes travel left. The last
# moves right towards a separate gold hit. Keep the real outward
# flicks at the tips of the two returning slides in 51 and 59.
for m in (50.53125, 54.53125):
    e.note(m, 9).flick = 'L'
for n in e.c.notes:
    if e.t(63.1875) < n.tick <= e.t(63.25) and n.kind == 'FLK':
        n.flick = 'R'
for m in (50.75, 58.75):
    e.long(m, 1).air = 'AUL'

# m60.125. Right takes the new hold. Lift left on the release
# and again at 60.375, keeping the intervening strike grounded.
e.long(60.125, 5, end=True).air = 'AIR'

# m70. The free hand sweeps side to side over the centre hold.
# Continue the sweep through every trace, including the wide
# marker at the other slide's release. No swipe on the tail.
e.drop(70.03125, 2)
e.clear(70.03125, 70.5)
sweep(70.03125, 70.46875, ex=True)

# m72.75. A ground tap starts the six steps towards the middle.
# Keep the adjacent tap at 73 separate.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(72.75)]
e.clear(72.75, 72.98)
sweep(72.75, 72 + 368/384)

# m75.9375. The new slide holds the left hand down. Wait for
# 76.0625 to lift right. Once the slide reaches the middle it can
# change hands under each of the alternating wide ups.

# m79. Five distinct leftward runs, widening from two lanes to
# half the field. Keep each real tap and take the last flick on
# the left tail together with the separate right-hand accent.
e.clear(79.125, 79.625)
for i in range(4):
    m = 79.125 + i/8
    sweep(m, m + 3/32)
last = e.long(79.625, 9)
last.ex, last.air = True, 'AUL'

# m82.25. Five side flicks go straight into short guides. Keep
# the taps down and swipe inwards to the traces. The three short
# runs after the trill also go inwards, into a fresh gold head.
for i in range(5):
    m = 82.25 + i/8
    e.air(m, (5, 11, 4, 13, 2)[i], '')
    f = next(n for n in e.c.notes if n.tick == e.t(m) + 16)
    f.flick = 'L' if i % 2 else 'R'
for n in e.c.notes:
    if e.t(83.5) < n.tick < e.t(83.875) and n.kind == 'FLK':
        n.flick = 'L' if e.t(83.625) < n.tick < e.t(83.75) else 'R'
e.long(83.875, 9).ex = True

# m84.125. Ride the wave out, pause at the right edge and
# return to the gold marker. The simultaneous left tap starts
# a second, narrower curve. Preserve both turns and the new
# right tap at 85.344. End with two separate rightward runs.
e.clear(84.125, 85.32)
sweep(84.125, 84.75, final_trace=True)
e.slide((84.75, 0, 3), *((n.tick/384, *span(n.cell, n.width), n.tick == e.t(85.3125))
                         for n in source.notes if e.t(84.75) < n.tick <= e.t(85.3125)), ex=True)
for m in (85.75, 85.875):
    e.clear(m, m + .12)
    sweep(m, m + 3/32)
e.long(86, 2).ex = True

# 36: follow the three turns of the moving traces in one continuous
# rub. The last left flick runs into the centre hold 52 ms later.
e.swipe(36, 3, 'RRRLLLLRRRRLL', head='TAP')
e.long(36.4375, 5).ex = True

# 11 and 15: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((11, 0), (15, 12)):
    e.line(m, x, m+0.25, x)
# 20: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(20, 0, 20.4375, 0)
# 57: keep the left hand up from the flick to the next slide while the
# right takes the two taps.
e.line(57, 0, 57.25, 0)

# 27.625: the two brushes change direction at the wall. Protect the
# new attack on the way back through the same keys.
e.kind(27.625, 4, 'CHR')
save(e, 448, 32)
