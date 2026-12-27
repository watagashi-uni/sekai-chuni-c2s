"""アイ・メイカー！ MASTER"""
from song import *
from draft import path, span, trail
e = start()
p = e.source

# 11.25: twelve ups narrow onto the right edge. Lift once and
# follow that edge. The last two inner ups ride the line without
# plates so the leftward hit at 12 remains visible.
ups = [n for n in p.notes if e.t(11.25) <= n.tick < e.t(12)]
assert len(ups) == 12 and all(n.flick == 'U' for n in ups)
assert e.clear(11.25, 12) == 12
e.add('CHR', 11.25, 0, 16)
e.plates(*[(n.tick/384, *span(n.cell, n.width), 5) for n in ups[1:9]])
e.c.lines = [Line('CHR', [(n.tick, *span(n.cell, n.width), 5, n is ups[-1]) for n in ups])]

# 18.75: left lifts off the centre, then right from the broad hit.
e.air(18.75, 7, 'AUL')

# 20.75: the long branch continues the right edge. The three
# short branches share a gold hit on the left. Mark the split
# on the beat and put each outward flick beyond its own tip.
for l in e.c.longs:
    if e.t(20.75) <= l.tick <= e.t(20.75) + 1:
        x, w = (12, 4) if l.last == e.t(21.75) else (0, 12)
        l.ex = True
        l.points[:1] = [(e.t(20.75), x, w, True), (e.t(20.75) + 2, 0, 16, False)]
for m, x, w in ((21, 11, 2), (21.25, 12, 3), (21.5, 13, 3)):
    n = e.note(m + 3/384, x)
    n.cell, n.width, n.flick = x, w, 'R'

# 27.5, 39, 62.5 and 82: the gold taps already start the
# headless strips. Keep the opposite hands' hits and lifts.
for m, x in ((27.5, 6), (39, 4), (39.5, 9), (62.5, 8), (82, 3), (82.5, 12)):
    e.cut(m, x)
    e.long(m, x).ex = True

# 29 and 30: the jagged inner outline has neither attack nor
# release. Keep every width change as artwork on the real slide.
for m in (29, 30):
    g = next(g for g in p.longs if g.tick == e.t(m + 1/32) and not g.head and not g.end)
    e.drop(g.tick/384, 7)
    e.c.crushes.extend(trail(g))

# 43.75: the fast right sweep reaches the wide pickup only
# 30 ms before it lands. Keep all eleven flicks and split the
# gold pickup so one hand stays down as the other lifts.
e.swipe(43.75, 1, 'R')
e.drop(44, 7)
e.hold(44, 44.25, 8, 8, ex=True)
left = e.long(45, 1)
left.ex = True
left.points[:0] = [(e.t(44), 0, 8, True), (e.t(44.25), 0, 8, True),
                   (e.t(45) - 2, 0, 8, False)]
# 44.25-45: the right arm repeats the up over the sustained
# left half. Only actual ups supply plates, ending on the real
# final one as the left strip opens into the shake.
ups = [n for n in p.notes if e.t(44.25) < n.tick <= e.t(45)]
assert len(ups) == 24 and all(n.trace and n.flick == 'U' for n in ups)
e.clear(44.26, 45 + 1/384, ('FLK',))
e.line(44.25, 12, 45)
e.plates(*[(n.tick/384, 8, 8, 5) for n in ups[:-1]])

# 48: the left tap sends a quick out-and-back swipe over the
# centre hold. There is no up on the guide. Leave the hold full
# width and the actual lift on its end.
l = e.long(48, 6)
l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
e.cut(48.375, 2)
for n in p.notes:
    if e.t(48.125) < n.tick <= e.t(48.375) and n.trace:
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='R' if n.tick <= e.t(48.25) else 'L')

# 65.5 and 66: alternate the side rub with the opposite
# gold strike. Keep the middle held. The two holds at 66.516
# catch the hands moving outwards from that strip.
e.place(65.5, 2, 1, 4)
e.place(66, 14, 12, 4)
for x in (1, 13): e.long(66 + 33/64, x).ex = True
# 77-78.5: the expanding roll leaves three fast hits after
# every side flick. Both hands alternate until the final up.
for i in range(5): e.air(77 + i/4, 8, '')

# 84.75: the two holds sweep into a shared tip in 27 ms
# and then cross. Stay on the floor through both inward swipes.
for x, goal in ((0, 1), (11, 14)):
    h = e.long(84.5, x)
    r = e.long(85.125, goal, end=True)
    h.kind, h.air = 'SLD', r.air
    h.points.extend([(e.t(84.75) + 4, 3 if x == 0 else 8, 5, False),
                     (e.t(84.75) + 8, 5, 6, True)])
    h.points.extend(r.points[1:])
    e.c.longs.remove(r)

# 86.75: the centre trace is the release. Sweep with both
# hands to the two gold slide heads, not a third middle flick.
e.cut(86.75 + 2/384, 6)
for x in (1, 13): e.long(86.75 + 8/384, x).ex = True

# 88: a gold tap, a frozen wide strip and two unjudged
# branches. Take both halves on the original beat. No pickup
# under the speed jump at 89.25. Both ends lift at 90.
e.cut(88, 8)
body, second = e.long(88, 8), e.long(89.25, 8)
stem = [q for q in body.points if q[0] <= e.t(89.25)]
for x, l in ((0, body), (8, second)):
    l.ex = True
    l.points = [(t, x, 8, v) for t, _, _, v in stem] + [(e.t(89.25) + 2, 0, 16, False)] + [
        q for q in l.points if q[0] > e.t(89.25) + 2]

# 90.25 and 90.625: each narrow tap brushes inwards. The
# right tap at 90.75 coincides with the first up trace of
# a fast left sweep. Keep its attack once and lift on 91.
e.swipe(90.25, 13, 'L', head='TAP')
e.swipe(90.625, 2, 'R', head='TAP')
e.cut(90.75, 12)
e.swipe(90.75, 13, 'L', head='CHR')

# 97: each up trace duplicates a real gold key. Repeat the
# actual width on both hits and lift out on the second pair.
e.clear(97, 98)
for i in range(3):
    for j in (0, 1):
        m = 97 + 3*i/8 + j/8
        for n in p.notes:
            if n.tick == e.t(m) and not n.trace:
                e.add('CHR', m, *span(n.cell, n.width), air=('AUL' if n.cell == 0 else 'AUR') if j else '')

# 0: sustain the central flick over the rest and land on the tap.
e.line(0, 0, 0.25, 0)
# 7: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(7.375, 11, 7.625, 11)
# 31: sustain the central slide release over the rest and land on the
# tap.
e.line(31.5, 7, 31.75, 3)
# 38 and 81: carry the left-hand flicks to the next slides while the
# right hand takes the offbeats.
for m, x in ((38.75, 3), (81.75, 0)):
    e.line(m, x, m+0.25, x)

# 92.5: the up trace is the release of the fourth shaker.
# Let the right lift there and the left start the broad contraction.
e.cut(92.5, 11)
e.long(92.5, 11, end=True).air = 'AIR'
e.handoff(92.5, 0, 11)

# 31.25: lift on the up trace where the diamond fills
# the field. Save the hand on the taper for its own lift.
e.kind(31.25, 3, 'CHR')
e.air(31.25, 3)
save(e, 741, 31)
