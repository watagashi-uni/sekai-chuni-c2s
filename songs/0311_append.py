"""夜明けと蛍 APPEND"""
from song import *
from draft import path
e = start()
# 0-4: each pair follows a short leftward guide, including those that
# begin on the centre line. At 12.75 both hands also sweep to the left.
for n in e.c.notes:
    if n.kind == 'FLK' and (n.tick < e.t(4) or n.tick == e.t(12.75) + 4):
        n.flick = 'L'

# 13-13.5 and 37.375: only one branch of each fork has a real head.
# Let that same strike catch the gold head of its unjudged partner.
for m, end in ((13, 1), (13.25, 11), (13.5, 0), (37.375, 0)):
    branch, = [l for l in e.c.longs if l.tick == e.t(m) and l.points[-1][1] == end]
    branch.ex = True

# 15.5: keep the two shaking strips and the crossing trails above them.
# 26: a plain tap leads three traces slowly to the left without a lift.
# Follow them on the ground, leaving the right-hand tap at the end.
line, = e.c.lines
assert line.points[0][0] == e.t(26)
e.c.lines.remove(line)
e.cut(26, 5)
e.cut(26.125, 2)
# One key per visible step, with the same outside edges as the guide.
e.slide(*((26 + i/24, 3 - i, 5) for i in range(4)))

# 33: the two critical hits open along curved guides to one full-width
# up trace. Let the left hand lift while the right sets up for 33.625.
source = load_pjsk(sys.argv[1])
guides = [l for l in source.longs if l.tick == e.t(33) and l.kind == 'GUIDE']
assert len(guides) == 2
e.cut(33, 2)
e.cut(33, 12)
e.cut(33.5, 8)
for g in guides:
    air = 'AIR' if g.points[0][1] == 0 else ''
    e.c.longs.append(Long('SLD', path(g), ex=True, air=air))

# m12: a four-tick guide connects the right release to a
# trace-headed hold. Stay on the right through the bend,
# with no second press before the two separate left swipes.
arc = e.long(12.125, 10)
rest = e.long(12.25 + 4/384, 13)
arc.points.extend(rest.points)
e.c.longs.remove(rest)

# 4 and 32: carry the right-hand releases to the next hits while the
# left hand takes the long notes.
for m, x, y in ((4, 8, 12), (32, 12, 8)):
    e.line(m, x, m+0.125, y)
# 13: bring both hands in from the outer slide releases to the narrower
# chord.
e.line(13.75, 0, 13.875, 3)
e.line(13.75, 12, 13.875, 9)
# 21 and 37: alternate the flicks over the rests, starting on the
# centre.
for m, x, y in ((21.875, 7, 7), (37.875, 4, 7)):
    e.line(m, x, m+0.25, y)
# 40: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(40, 9, 40.125, 8)
# 40: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(40.25, 1, 40.5, 5)
# 44: carry the left flick straight up to the next slide.
e.line(44.25, 0, 44.375, 0)
# 44: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(44.75, 12, 45, 7)
save(e, 311, 24)
