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

# 2 and 4: hold both flicks through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((2.25, 1, None), (2.25, 12, 8), (4.25, 1, 5), (4.25, 12, None)):
    e.line(m, x, m+0.1875, y)
# 10, 15, 19 and 74: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x in ((10.875, 11), (15.375, 9), (19.125, 0), (74.375, 9)):
    e.line(m, x, m+0.25, x)
# 49: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(49.875, 8, 50.125, 12)
# 51: bring both hands in from the outer flicks to the narrower chord.
e.line(51.75, 1, 52, 4)
e.line(51.75, 12, 52, 9)

# 62-63: change hands on the three broad starts beyond the
# narrow tips. The last one contracts to the centre for the up.
for m, x in ((62, 0), (62.5, 5), (63, 0)): e.handoff(m, x, 11)
# 66: all four wedges come back to the middle. Strike the free
# side on each change and carry the final wedge into the lift.
for m, x in ((66, 9), (66.125, 0), (66.25, 9)): e.handoff(m, x, 7)
save(e, 549, 31)
