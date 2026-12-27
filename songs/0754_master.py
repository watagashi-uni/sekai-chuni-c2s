"""光 MASTER"""
from song import *
from draft import path, span
e = start()

# 9: the two guides off the up at 8 come down on one trace, which is an
# up itself.
e.air(9, 7)

# 17, 21 and 61: one centre tap opens into two arms. Give each arm its
# half of that head instead of three heads on the same keys.
for m in (17.625, 21.625, 61.75):
    e.cut(m, 6)
    for arm in e.c.longs:
        if arm.tick == e.t(m):
            x = 5 if arm.at(arm.tick+24)[0] < 5 else 8
            arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
            arm.ex = True
# 54: two gold taps start two headless strips. They are their heads.
for x in (0, 8):
    e.cut(54, x)
    e.long(54, x).ex = True

# 38.25: the strip changes hands on a wide head in the middle, as the
# left is back at the edge on 38.5. Joined into one path that head was
# lost. Two strips again, a key apart so that they stay two: the left
# ends on 4-6, the right starts on 8-11.
e.drop(38.25, 0)
e.drop(38.375, 4)
e.slide((38.25, 0, 4), (38.375, 4, 3))
e.slide((38.375, 8, 4), (38.5, 12, 4), ex=True)
# 38.75: the way back runs left all along, on both guides. The wide tap
# between them is reached 58 ms after a flick on the same keys: gold.
for m, x in ((38+19/24, 11), (38+5/6, 8)):
    e.note(m, x).flick = 'L'
e.kind(38.875, 5, 'CHR')
# 39.5: the right hand flicks up and is on the right edge again for the
# next beat, as at 39.
e.air(39.5, 5, 'AUR')

# 40-46: four guides stand in the quiet bars and close in on the middle.
# Nothing on them is played. Draw each once, whole. The two inner ones
# end on the opening strip.
e.c.crushes.clear()
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(40) <= g.tick <= e.t(44):
        e.draw(*((t/384, x+w/2) for t, x, w, _ in path(Long('GUIDE', g.points, ease=g.ease))))

# 58.25: two gold taps, each with four gold traces 44 ms apart running
# right. The left hand is back at the edge right after its half.
e.drop(58.25, 0)
e.add('CHR', 58.25, 0, 3)
for n in e.source.notes:
    if n.trace and e.t(58.25) < n.tick <= e.t(58.5):
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='R')

# 64-67: a gold trace 22 ms after each gold tap or strip, one step
# outwards along a short guide. One flick out, not a second tap.
# Behind a strip only the keys outside its tip are left to flick.
for m, x, way in ((64.25, 0, 'L'), (64.75, 11, 'R'), (65.25, 0, 'L'), (65.75, 11, 'R'),
                  (67.25, 0, 'L'), (67.75, 11, 'R')):
    n = e.note(m+1/64, x)
    n.kind, n.flick = 'FLK', way
for m, x, to in ((64.25, 0, 0), (66.25, 0, 0), (66.75, 14, 13)):
    e.place(m+1/64, x, to, 3)

# 65.75 and 66.25: a gold tap on a strip cut in two. The two pieces
# swell over each other from the middle, three times, and the second
# has no head. One hand holds both. Keep both as PJSK moves them and
# give each its half of the gold head, so that no head is added later.
for m, x in ((65.75, 3), (66.25, 8)):
    e.cut(m, x+1)
    whole = e.long(m, x)
    piece = e.long(m+1/16, 3 if x == 3 else 11)
    rest = []
    for t, c, w, seen in whole.points:
        if t > e.t(m+1/16):     # never past the five keys of the outline
            lo, hi = max(c, x), min(c+w, x+5)
            rest.append((t, lo, hi-lo, seen))
    whole.points = [(e.t(m), 5, 3, True) if x == 3 else (e.t(m), 8, 3, True)]+rest
    piece.points = [(e.t(m), 3, 2, True) if x == 3 else (e.t(m), 11, 2, True)]+piece.points[1:]
    whole.ex = piece.ex = True

# 24-29: every half bar one hand goes up on the beat while the other
# plays the gold pair, then comes down on its next key.
for m, x, end, y in ((24.5, 0, 25, 7), (25.5, 11, 25.75, 11), (26.5, 0, 27, 0),
                     (27.5, 11, 28, 11), (28.5, 11, 29, 7), (29.5, 0, 30, 0)):
    e.kind(m, x, 'CHR')
    if end in (25, 25.75, 29):
        e.long(end, y).ex = True
    e.line(m, x, end, y)
# 40-46: one hand holds a strip for two bars, the other stays up from its
# flick until the next strip is its own.
e.line(40, 8, 42, 9)
e.line(42, 3, 44, 5)
e.line(44, 8, 46.125, 7)
for m, x in ((42, 9), (44, 5)):
    e.long(m, x).ex = True

# 4 and 23: carry the right-hand flicks to the next taps while the left
# hand takes the long notes.
for m, x, y in ((4, 12, 12), (23, 13, 8)):
    e.line(m, x, m+0.375, y)
# 17: bring both hands in from the outer slide releases to the narrower
# chord.
e.line(17.875, 0, 18.125, 3)
e.line(17.875, 12, 18.125, 9)
# 32 and 34: carry the right-hand flicks to the next taps while the
# left hand takes the long notes.
for m, x, y in ((32.75, 13, 12), (34, 11, 11)):
    e.line(m, x, m+0.25, y)
# 60: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(60.875, 11, 61.125, 12)
# 68: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((68, 0, 4), (68.375, 11, 7)):
    e.line(m, x, m+0.25, y)
save(e, 754, 29)
