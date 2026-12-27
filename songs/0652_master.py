"""カレシのジュード MASTER"""
from song import *
from draft import approach
e = start()

# 3.75: keep holding through the gold pulses after the shaking strip.
# Show the widening contact and the final up flick on the ground.
e.c.lines.clear()
e.cut(3.75, 7)
e.cut(4, 7)
l = e.long(3, 8)
l.ex, l.air = True, 'AIR'
l.points[-1] = (e.t(3.75), 5, 6, True)
l.points.extend((e.t(3.75 + j/32), 5, 6, True) for j in range(1, 9))

# 20.5: the two stationary columns of traces are each one contact.
for a, x, b in ((20.5, 4, 20.75), (20.53125, 8, 20.6875)):
    e.cut(b, x)
    e.long(a, x).points[-1] = (e.t(b), x, 4, True)

# 21.25: all three quick swipes head left, including the rightmost one.
e.note(21.28125, 10).flick = 'L'

# 23, 27, 51, 55 and 71-84: each gold strike already supplies the
# attack of the headless curve. Keep the other hand's tap and lift.
for m, x in ((23.25, 5), (27.25, 7), (51.75, 0), (55.75, 12),
             (71, 12), (71.5, 7), (75, 0), (75.5, 5), (79, 12),
             (79.5, 7), (80, 12), (83, 7), (83.5, 5), (84, 0)):
    e.cut(m, x)
    e.long(m, x).ex = True

# 29.75: the right attack arrives in the middle as a real left tap
# starts an independent guide. Follow the two short diagonals separately.
e.drop(29.75, 13)
e.cut(29.875, 1)
e.glide(4, (29.75, 12), (29.875, 7), ex=True)
e.glide(4, (29.875, 0), (30, 5), ex=True)

# 30, 47 and 58: protect the repeats just off the moving ends.
for m, k in ((30.1875, 9), (30.4375, 5), (47.1875, 12), (58.9375, 5)): e.kind(m, k, 'CHR')

# 31, 87, 88: restore the first halves of the side doubles (182 ms).
# 86.75: lift left on the outside turn as the other hand starts its arc.
for m, k, d in ((31, 9, 'AUR'), (31.5, 1, 'AUL'), (87.75, 6, 'AUL'),
                (88.25, 1, 'AUL'), (88.25, 10, 'AUR')):
    e.air(m, k, d)
e.long(86.5, 1).air = 'AUL'
e.long(86.75, 13).air = 'AUR'

# 31 and 49: the held pulses begin with actual critical strikes.
for m, k in ((31.75, 7), (49.5, 2), (49.625, 13)): e.long(m, k).ex = True

# 68: the crossing traces have no fresh tap at the right edge.
# Enter on gold, then ride the full-width release up through exactly
# the four following up traces at 70.5625-70.75.
e.long(68.25, 13).ex = True
e.bounce(70.5, 7, 70.75)

# 74: one centre attack opens the two halves of the loop.
for l in e.c.longs:
    if l.tick == e.t(74.25):
        x = 5 if l.at(l.tick + 48)[0] < 5 else 8
        l.points[:9] = approach(l.points[:9], x, 3, e.c.notes)
        l.ex = True

# 62, 66, 84: the gold pickups move just four keys in 182 ms. Each
# straight stroke starts next to a tap or ends beside the next attack.
# Follow the guides through the pulses instead of rubbing to get the
# last flick. Keep the quick free swipes at 21, 49 and 50.
for m, a, b, w in ((62.25, 8, 4, 4), (66.25, 4, 8, 4), (84.5, 0, 11, 5)):
    e.clear(m, m + .251, ('FLK',))
    for t, x in ((m, a), (m + .125, b)):
        dx = 4 if x in (0, 8) else -4
        e.cut(t, x)
        e.glide(w, (t, x), (t + .0625, x + dx//2), (t + .125, x + dx), ex=True)

# 21: the two successive right-hand starts each send a brush
# left. The first trace is still on the right half.
e.flow(21.25, 21.55)

# 0, 1 and 15: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((0.75, 8, 13), (1.75, 3, 0), (15.25, 9, 11)):
    e.line(m, x, m+0.25, y)
# 4: sustain the central slide release over the rest and land on the
# tap.
e.line(4, 5, 4.25, 5)
# 10, 11 and 39: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((10.875, 0, 0), (11.375, 11, 12), (39.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 54 and 64: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((54.25, 4, 0), (54.25, 8, 11), (64.25, 0, 0), (64.25, 9, 12)):
    e.line(m, x, m+0.25, y)
# 82: keep both hands up from the slide releases to the next pair of
# hits.
e.line(82.5, 0, 82.75, 0)
e.line(82.5, 11, 82.75, 12)
save(e, 652, 30)
