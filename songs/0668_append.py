"""ネクラチューンサーカス APPEND"""
from song import *
e = start()
# 3.25: a guide that only leads the hand on from the end of a hold: a grey stroke after a note
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(3.25)]
# 4, 47.75, 95.75: slides shaken from side to side as they start, for the look of it: an effect, kept.
# Two keys of one hand that go up together: the draft takes the AIR off one of them only. At 254 a
# beat is 0.236 s, too short for an AIR on each: in a row of them every second one, from the last back.
for m, *keys in ((4.75, 1, 5), (14.75, 8, 12), (65, 9, 13), (78.25, 9, 13), (110.25, 9, 13), (110.75, 1, 5)):
    for key in keys: e.air(m, key, '')
for m, key, air in ((7.75, 1, 'AUL'), (11.75, 14, 'AUR'), (48, 1, 'AUL'), (48.5, 1, 'AUL'), (52, 14, 'AUR'), (52.5, 14, 'AUR'), (56.75, 1, 'AUR'),
                    (60.75, 14, 'AUL'), (84.5, 12, 'AUR'), (84.625, 8, 'AUL'), (96, 1, 'AUL'), (96.5, 1, 'AUL'), (99, 1, 'AUR'), (99, 14, 'AUR'),
                    (100, 14, 'AUR'), (100.5, 14, 'AUR'), (110, 14, 'AUR'), (110.5, 1, 'AUL'), (111, 1, 'AUR'), (111, 14, 'AUR')): e.air(m, key, air)
# 87.5, 87.75, 88: three flicks up, wider each time: one hand, the other, and the first again beside the holds
for m in (87.5, 87.75): e.air(m, 8, 'AIR')
e.split(88, 1); e.air(88, 14, '')
# 89: the slide flashes full width above the new holds. Keep the flash,
# since the other hand can start those holds underneath it.
# 14, 15: flicks on the heads of slides: the hand stays on them
for m, *keys in ((14, 1, 14), (15, 2, 8)):
    for key in keys: e.note(m, key).air = ''
# 21-33: a TAP over the whole width with a trace flick on one half, or both: the draft leaves one key
# of the TAP under the FLK. Each half is one note, the FLK where it is flicked, the TAP in the other.
for n in [n for n in e.c.notes if e.t(21) <= n.tick <= e.t(33.25) and n.width == 1]:
    e.c.notes.remove(n)
    free = [c for c in (0, 8) if not any(x is not n and x.tick == n.tick and x.cell < c + 8 and c < x.cell + x.width for x in e.c.notes)]
    for cell in free: e.add('CHR' if n.kind == 'CHR' else 'TAP', n.tick / 384, cell, 8)
# 27.25, 27.75, 31.25, 31.75: the half flicked is the end of a hold: it lifts there, nothing to rub
for m, key, air in ((27.25, 1, 'AIR'), (27.75, 14, 'AIR'), (31.25, 14, 'AIR'), (31.75, 1, 'AIR')):
    e.c.notes.remove(e.note(m, key, ('FLK',))); e.air(m, key, air)
# 27.75 and 31.75: the other half of that accent starts the
# new hold. Give its head the strike while the first hand lifts.
for m, key in ((27.75, 1), (31.75, 14)):
    e.cut(m, key)
    e.long(m, key).ex = True
# 27.5, 31.5 come 0.236 s after with the same hand
for m, key in ((27.5, 1), (31.5, 14)): e.air(m, key, '')
# 43.75, 55.75, 103.75: both hands go up together, and a beat after one of them is asked up again: the pair stays
for m, key, air, key2 in ((43.75, 14, 'AUR', 13), (55.75, 14, 'AUR', 13), (103.75, 1, 'AUL', 1)): e.air(m, key, air); e.note(m + .25, key2).air = ''
# 34-42, 67-75: the background slide jumps around the gold notes.
# Keep the continuous path under the hands so the gaps stay visible and
# there are no extra heads each time it returns to full width.
# 74.64: a cat's head, broad strokes in PJSK: its outline instead of their middles (the whiskers stay)
e.c.crushes = [z for z in e.c.crushes if not (e.t(74.6) < z.tick < e.t(74.9) and (z.duration > 8 or abs(z.cell - z.cell2) > 3 or z.tick > e.t(74.73)))]
e.draw(*((m, 8 + s * x) for s, side in ((-1, 1), (1, -1)) for m, x in ((74.6354, 1.33), (74.7188, 6.67), (74.8021, 5.33), (74.875, 3.33), (74.8021, 1.33))[::side]), (74.6354, 6.67), color='BLK')
# 69.5-70.25: the moving slide already forms the cheeks. Keep the taps
# beside it and draw the eyes over the original face.
for m, x, w in ((69.578, 2.67, 2), (69.828, 13.33, 2), (103.578, 8, 3.33)): e.draw((m, x), (m + .047, x - w), (m + .094, x), (m + .047, x + w), (m, x), color='BLK')
# 70.5: six steps along the guide. Let the two longer ones cross the
# centre together so the same hand can lift smoothly at the right edge.
e.cut(70.5, 1); e.c.notes.remove(e.note(71, 14, ('FLK',)))
e.glide(8, *((70.5 + i/12, x) for i, x in enumerate((0, 1, 2, 4, 6, 7))),
        (71 - 2/384, 8), ex=True, air='AUR')
# 73.375-74: the board and the side slide exchange places under stationary
# hands. Leave both paths intact and let the side slide lift on the left.
# 46.75: five critical traces sweep right from the CHR every 0.039 s.
# Keep the draft slide through all five, including the two narrow steps.
# 65.5, 113.5: a hold over the whole width with a wide trace, or flick, every 1/64 on it. And 75.75, 82:
# such traces alone, 1/48 and 1/24. What is played is a scrub: FLKs every 1/16, left and right.
e.drop(65.5, 8); e.hold(65.5, 66, 0, 16, ex=True, air='AIR')
# 75.75: two of the four taps have become slides through the same
# traces as the scrub. Restore both taps, including the gold left one.
e.unhold(75.75, 0, 'CHR')
e.unhold(75.75, 9)
for m, m2 in ((65.5, 66), (75.75, 76), (82, 82.5), (113.5, 114)):
    e.clear(m + .01, m2 - .01)
    e.c.longs = [l for l in e.c.longs if not (e.t(m) < l.tick < e.t(m2) and l.kind == 'SLD')]   # (sweeps() in the draft)
    for i in range(1, round((m2 - m) * 16)): e.add('FLK', m + i / 16, 0 if i % 2 else 5, 11)
# 82: no hand goes up before the scrub; both do after it
e.air(82, 8, ''); e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(82.5) and n.width == 16)]
for cell, air in ((0, 'AUL'), (8, 'AUR')): e.add('CHR', 82.5, cell, 8, air)
# 84, 86: a hold struck again halfway, by the other hand: PJSK lets the first go without a judgement, and the draft made one of the two
for m, m2 in ((84, 84.5), (86, 86.5)):
    l = e.long(m, 8); again = e.note(m + .25, 8)
    l.kind, l.points, air, l.air = 'HLD', [l.points[0], (e.t(m + .25) - 12, *l.points[0][1:])], l.air, ''
    e.hold(m + .25, m2, again.cell, again.width, air=air)
# 40.5, 64: critical traces that only mark the end of long notes: PJSK gives them to the hand that is there.
# As ExTAPs they would have to be struck on the keys still held.
for m, *keys in ((40.5, 5), (64, 1, 5, 9, 13)):
    for key in keys: e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(m) and n.cell <= key < n.cell + n.width)]
# 46.5: two rightward stairs, the second from a gold tap.
# Sweep all five traces in each before the full-width lift.
e.swipe(46.5, 1, 'R', head='TAP')
e.swipe(46.75, 1, 'R', head='CHR')

# 3.25: both brushes travel right. 51 and 63: the hand
# opposite the lift crosses the field on three traces. Follow
# the same sequence in the faster return at 99 and 111.
e.flow(3.25, 3.375)
for m in (51, 63, 99, 111):
    e.flow(m, m+.5625)

# 75 and 92: sustain the broad lifts across the two long rests.
# The first ends over the whole chord before the scrub. Keep
# the four attacks distinct. The second returns to one wide hit.
e.line(75, 0, 75.75)
e.line(92, 1, 92.75, 1)

# 6: lift from the full-width hold with the left. It has a beat to
# reach its slide while the other hand takes both right flicks.
e.air(6, 0)

# 30.75 and 32.75: strike across the whole field, then stay
# down on the moving half and let the other hand take the taps.
e.taper(30.75, 12)
e.taper(32.75, 1)
save(e, 668, 37)
