"""化けの花 MASTER"""
from song import *
from draft import trail
e = start()
source = load_pjsk(sys.argv[1])

# m9 and 48: stationary traces on one uninterrupted narrow guide.
# Hold from the first trace, marking the rhythm without asking for
# three extra rubs or reattacks in the middle.
for m in (9, 48):
    e.drop(m+.1875, 8)
    e.drop(m+.75, 8)
    e.clear(m+.375, m+.75)
    e.slide(*[(n.tick/384, 7, 2) for n in source.notes
              if e.t(m) <= n.tick < e.t(m+1) and n.trace], ex=True)

# m20: keep the wide hit over the vibrating strip. m24: the
# guide breaks into fragments after the gold hit. Draw each
# block once, avoiding any playable heads in the gaps.
g, = [l for l in source.longs if l.kind == 'GUIDE' and l.tick == e.t(24)]
for (a, x, w, _), (b, _, _, _) in zip(g.points, g.points[1:]):
    if b > a:
        if w > 2:
            e.draw(((a+b)/768, x+.5), ((a+b)/768, x+w-.5), color='YEL')
        else:
            e.draw((a/384, x+w/2), (b/384, x+w/2), color='YEL')

# m28/36/71: one gold strike fans out into four arcs with
# staggered releases. Keep both real inward swipes across them.
# m64 similarly has three flickering branches under a single hit.
for m in (28.5, 36.5, 64, 71.5):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.ex = True

# m38.5: protect the headless right branch on its shared start.
for l in e.c.longs:
    if l.tick == e.t(38.5) and l.air == 'AUR':
        l.ex = True

# m60: all three copies of the critical trace sit exactly on
# the two full-width unjudged ends. No new attack on those tails.
e.cut(60, 8)

# m68: right takes the slide release and left the full up.
e.long(68, 12).air = 'AUR'

# m84: the full-width hit runs straight into four more hits
# 83 ms apart. Keep them all down. The last gold tap carries an
# unjudged curtain which contracts during the jump, so draw its
# edges and leave that attack alone. This is the early release
# listed by compare, with neither a judged head nor a tail.
e.air(84, 7, '')
e.drop(84.75, 7)
e.c.crushes.extend(trail(next(l for l in source.longs if l.tick == e.t(84.75))))
save(e, 549, 31)
