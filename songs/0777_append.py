"""レグルス（REMIX） APPEND"""
from song import *
e = start()


def heads(m, m2=None):
    """The long notes whose heads are at m (to m2), by where they end, left to right."""
    a, b = e.t(m), e.t(m2 if m2 is not None else m)
    return sorted((l for l in e.c.longs if a <= l.tick <= b), key=lambda l: l.points[-1][1])


def head(l, cell, w, ex=True):
    l.points[0] = (l.tick, cell, w, True); l.ex = ex


# 1: one tap starts four slides on the same keys that shake from side to side every few ticks and
# then fan out to the four quarters, each flicking up at 1.75: an effect, kept (a hand a half, two
# slides each). The tap is their heads.
e.cut(1, 8)
for l in heads(1): l.ex = True
# 9.8125: one critical TAP on two headless slides that part to both sides: a head each, half of it.
e.cut(9.8125, 6)
for l, cell in zip(heads(9.8125), (4, 8)): head(l, cell, 4)
# 13.5: a critical TAP and four headless slides fanning out from it, ending a 1/16 apart from right
# to left. The two that end on the right are the right hand's, the two on the left the left hand's:
# the TAP is their heads, half of it each.
e.cut(13.5, 8)
for l in heads(13.5, 13.51): head(l, 8 if l.points[-1][1] >= 8 else 5, 3)
# A critical TAP on a slide or hold whose own head PJSK does not judge: one ExTAP head, not two notes.
for m, key in ((18, 12), (18.1875, 11), (20, 12), (20.1875, 11), (20.75, 12), (21, 13), (21.25, 14), (23.875, 9),
               (64, 2), (64, 12), (87, 13), (87.5, 1), (88.125, 1), (88.125, 13)):
    e.cut(m, key); e.long(m, key).ex = True
# 88.125: the two middle slides start on zero-length holds under TAPs: those are their heads.
for key in (5, 9): e.cut(88.125, key)
# 22.875-23.125: a critical TAP and four slides from it, two to each edge and back, heads and ends not
# judged: an eye, kept as PJSK draws it, a hand a side. The TAP is their heads, the critical trace at
# 23.125 their end.
e.cut(22.875, 8); e.cut(23.125, 8)
for l in heads(22.875, 22.88): l.ex = True
# 32.375: a TAP on a zero-length hold that starts two slides parting to both sides: a head each.
e.cut(32.375, 8)
for l, cell in zip(heads(32.375), (6, 8)): head(l, cell, 2, ex=False)
# 38.875, 76.875: two headless slides at the edges under four TAPs across the field: those are their
# heads, a half each.
for m in (38.875, 76.875):
    for key in (1, 5, 9, 13): e.cut(m, key)
    for l, cell in zip(heads(m), (0, 8)): head(l, cell, 8)
# 40-41.5, 78-79.5: every half measure a critical hit over the field that flicks to one side, on a
# full-width slide that is gone to the other edge in a moment. The slide's half is its head (one hand
# rides it); the other half is struck with the AIR. On the next hit that hand is still on the end of
# the slide before: the AIR goes on that end (it cannot strike the keys it holds).
for m, key in ((40, 4), (78, 4)):
    a, b, c = (e.long(m + q, 8) for q in (0, .5, 1))
    head(a, 8, 8); head(b, 0, 8); head(c, 8, 8)
    if m == 40:
        e.place(40, 4, 0, 8)
        e.cut(40.5, 4); e.cut(41, 4)
    else:
        e.cut(78, 12)
        for q in (.5, 1):
            for k in (4, 12): e.cut(78 + q, k)
    a.air, b.air = 'AUL', 'AUR'
# A trace on the end of a hold or slide (a stair of them, or the next one starting there): the end.
for m, key in ((24.1667, 3), (33.75, 6), (71.625, 4), (71.625, 12), (72, 12)):
    e.c.notes = [n for n in e.c.notes if not (abs(n.tick - e.t(m)) <= 1 and n.cell <= key < n.cell + n.width)]
# 63.75: both edge holds end with a flick up; the trace flicking up between them is that same lift.
e.cut(63.75, 8)
# 55.5: the right hand flicks up again 1/8 later (0.2 s): only the last AIR (its twin had lost it).
e.air(55.5, 9, '')
# 60: a full-width critical hold, then a guide over it with three critical traces 0.025 s apart and
# one that flicks up at 60.25: the hands stay down on it and lift. One hold to 60.25 with an AIR.
l = e.long(60, 8); l.points[-1] = (e.t(60.25), 0, 16, True); l.air = 'AIR'
# 60.14: the draft also holds the three traces separately. The extended
# hold already covers them, so the resting hand needs no second head.
e.drop(60.140625, 8)
e.clear(60.13, 60.26, ('FLK',))
# The guides on the field after 60.125 and 92 are the long notes going on past their ends: not drawn.
e.c.crushes = [z for z in e.c.crushes if z.tick not in (e.t(60.125), e.t(92))]

# 37 and 38: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((37.25, 8, 11), (37.5, 4, 0), (38, 0, 1)):
    e.line(m, x, m+0.1875, y)
# 39 and 77: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m in (39.5, 77.5):
    e.line(m, 0, m+0.25)
    e.line(m, 8, m+0.25, 9)
# 41: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(41.5, 0, 41.6875)
e.line(41.5, 13, 41.6875, 8)
# 59: the paired flicks lead to a single wide hit. Keep both hands up
# to that beat.
e.line(59.8125, 0, 60)
e.line(59.8125, 11, 60, 11)
# 68: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(68, 0, 68.1875, 4)
# 76: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(76, 0, 76.25, 1)
save(e, 777, 35)
