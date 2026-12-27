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

# 24-29: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((24.25, 11, 12), (24.75, 11, 12), (25.25, 0, 0), (25.75, 0, 0), (26.75, 11, 12),
                (27.25, 0, 0), (28.75, 11, 12), (29.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 26 and 28: hold both lifts up to the next chord.
for m, x, y in ((26.25, 0, 0), (26.25, 8, 12), (28.25, 0, 4), (28.25, 11, 9)):
    e.line(m, x, m+0.25, y)
# 51: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(51.375, 0, 51.625, 0)
# 52, 85 and 89: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x in ((52.25, 0), (85.25, 11), (89.25, 0)):
    e.line(m, x, m+0.25, x)
# 89: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(89, 11, 89.25, 11)
# 91: carry the paired flicks over the gap to the two new heads.
e.line(91.875, 0, 92.25, 3)
e.line(91.875, 8, 92.25, 8)
save(e, 703, 31)
