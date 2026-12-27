"""スマイル*シンフォニー MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 14, 15 and 37: both hands lift off a pair and nothing
# comes before the next pair, half a bar on. Up and down.
for m, x, y, u, v in ((14, 0, 1, 9, 12), (15, 0, 4, 9, 9), (37.75, 0, 0, 8, 11)):
    if m < 37:
        for k in (x, u): e.kind(m, k, 'CHR')
    e.line(m, x, m+.25, y)
    e.line(m, u, m+.25, v)

# 18.25: the right hand strikes a strip of its own as the
# left one ends beside it. Keep the tips a key apart, or
# the two are read as one long note.
arm = e.long(18, 5)
arm.points[-1] = (arm.last, 4, 3, True)

# 23 and 24: the swipe goes on out of the end of the strip.
# Leave the tail alone and flick over the keys beyond it.
e.place(23+1/96, 6, 11, 5)
e.place(24+1/96, 5, 4, 4)

# 25.4: ! and ? stand in the scroll stop with no strip under
# them, nine ticks at five times the speed. Nothing to play:
# drawn at their own ticks.
at = lambda t: 25+t/384
for x in (4.67, 11.33):
    e.draw((at(148), x-1.3), (at(148), x+1.3), color='YEL')
e.draw((at(150), 4.67), (at(156), 3.2), (at(156), 6.1), (at(150), 4.67), color='YEL')
e.draw((at(150), 11.33), (at(152), 11.33), (at(153), 12.4), (at(154), 12.8), (at(155), 12.4),
       (at(156), 11.33), (at(155), 10.4), (at(154), 10), color='YEL')

# 32 and 33: two halves struck together and flicked apart an
# eighth later. PJSK stretches the left strip over both. One
# strip a hand, and the right one gets its flick back.
for m in (32.625, 33.5):
    e.drop(m, 0)
    e.cut(m, 9)
    e.slide((m, 0, 8), (m+.125, 0, 8), air='AUL')
    e.slide((m, 8, 8), (m+.125, 8, 8), air='AUR')

# 43.25: a pair of wings. The two arms share one head, half
# of it a hand. The feathers below them are not judged: drawn
# along their lower edges, no strips of their own.
a = e.t(43.25)
e.c.crushes = [z for z in e.c.crushes if not a <= z.tick < a+48]
e.c.longs = [l for l in e.c.longs if not (a <= l.tick <= a+1 and l.last < a+48)]
for l in e.c.longs:
    if l.tick == a:
        x = 5 if l.air == 'AUL' else 8
        l.points[:1] = [(a, x, 3, True), (a+3, *l.at(a+3), False)]
for g in e.source.longs:
    if a <= g.tick <= a+1 and not g.end and g.last < a+48:
        right = g.points[-1][1] > 8
        ts = [a+3, *range(a+8, g.last, 6), g.last]
        e.draw(*((t/384, g.at(t)[0]+(g.at(t)[1]-.4 if right else .4)) for t in ts), color='YEL')

# 43.7: the letter cut out of the strip. Its diagonal keeps
# PJSK's one lane, inside the outline.
arm = e.long(43.6875, 12)
thin = iter((11, 12, 13.33, 14.67))
arm.points = [(t, next(thin), 1.33, s) if w == 2 else (t, x, w, s) for t, x, w, s in arm.points]

# 2: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(2, 11, 2.25, 11)
# 2: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(2.75, 0, 3, 0)
# 8, 38 and 40: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((8.125, 7, 12), (38.6875, 0, 0), (40.6875, 12, 8)):
    e.line(m, x, m+0.125, y)
# 29: hold both flicks up to the next chord.
e.line(29.125, 0, 29.25, 0)
e.line(29.125, 11, 29.25, 8)
# 41: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(41.4375, 3, 41.5625)
e.line(41.4375, 11, 41.5625, 8)
# 43: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(43.6875, 0, 43.8125, 3)
save(e, 577, 28)
