"""みかぼし MASTER"""
from song import *
from draft import trail

e = start()

# m0/3: stay on the original edge taps through all 12 traces
# on each side. The guides have no up flicks.
e.c.lines.clear()
for m, x in ((0, 0), (3, 13)):
    e.cut(m, x)
    e.cut(m + 1.5, x)
    e.hold(m, m + 1.5, x, 3)

# m12: the right loop branches from the two held centre keys.
# Bring its unjudged head back to the original attack so neither
# hand must re-strike at the fork. Offset the hidden control by
# two ticks to keep the paths distinct when the chart is read.
loop = e.long(12.5, 7)
loop.points[:1] = [(e.t(12), 7, 2, True), (e.t(12.5)-2, 7, 2, False)]
loop.ex = True

# m33-37: both halves of the wide fan share the same landing
# after the full-width up flick. Preserve their opposed easing.
e.line(33.75, 0, 34.5)
for l in e.c.longs:
    if l.tick == e.t(34.5):
        l.ex = True

# m41/44: the right hand waits above the moving left hand.
# m46/53: extend the actual releases up to the next landings.
for m, x, end, key in ((41.25, 11, 42, 7), (44.25, 11, 45, None), (53, 12, 53.5, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, end, key)
e.line(46.5, 6, 47, 0)
e.line(53, 6, 53.5, 6)

# m67: outline the taper hanging in the silent break. It has
# no trace or release at the far end and carries no judgement.
g = next(g for g in e.source.longs if g.tick == e.t(67.5) and g.kind == 'GUIDE')
e.c.crushes.extend(trail(g))

# m91-93: all fifteen narrowing traces ride the actual slides.
save(e, 518, 30)
