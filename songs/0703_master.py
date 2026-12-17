"""バイオレンストリガー MASTER"""
from song import *
from draft import path
e = start()
source = load_pjsk(sys.argv[1])

# m7 and 39: the traces move a key outwards only four ticks
# after each attack. Follow the swipe without striking twice.
for m in (7, 39):
    e.add('FLK', m+.5+4/384, 3, 2, flick='L')
    e.add('FLK', m+.625+4/384, 11, 2, flick='R')

# m14: only the left half of the loop is judged. Keep the
# right mirror as an outline, including the sudden return
# to full width at the top. One hand lifts on that release.
g, = [g for g in source.longs if g.tick == e.t(14.875) and not g.head]
e.c.longs[:] = [l for l in e.c.longs if l.tick != g.tick or l.air]
for side in (0, 1):
    e.draw(*[(t/384, x+.5+side*(w-1)) for t, x, w, _ in path(g)])

# m48 and 50: the centre accents sit on the returning paths.
# m95-100: keep the stepped width changes and the full taps
# on top. The free hand can lift on the two wide flicks.
# m102: the single gold tap opens into two judged releases.
# Both strips take the same gold attack and diverge slowly.
e.cut(102.875, 7)
for l in e.c.longs:
    if l.tick == e.t(102.875):
        l.ex = True
save(e, 703, 31)
