"""キラー（REMIX） APPEND"""
from song import *
from draft import trail

e = start()


def strike(m, x):
    """Let the critical tap start the unheaded strip underneath it."""
    e.cut(m, x)
    e.long(m, x).ex = True


# m1, 133. Both pairs of narrow traces stay in place for 100 ms. Use
# matching held pairs on each side with the two original fading guides.
for m, x in ((1.5, 10), (133.5, 13)):
    e.cut(m, x)
    e.cut(m + .125, x)
    e.hold(m, m + .125, x, 2, ex=True)
    g, = [l for l in e.source.longs if l.kind == 'GUIDE' and l.tick == e.t(m + .125)]
    e.c.crushes.extend(trail(g))

# m2. The right finger can leave the thin hold directly into the fan.
# The left traces grow around one fixed finger. Lift from both tips.
e.clear(2.125, 2.76)
e.drop(1.875, 14)
e.slide((1.875, 14, 2), (2.5, 14, 2), (2.5625, 8, 5), (2.6875, 8, 7),
        (2.75, 8, 8), air='AIR')
e.slide((2.125, 6, 2), (2.25, 5, 3), (2.375, 4, 4), (2.5, 3, 5),
        (2.625, 1, 7), (2.75, 0, 8), ex=True, air='AIR')

# m3-9. The outer finger stays at the edge despite the swelling strip.
# Confine its growth to that column so the inner rolls keep all four
# keys each, including the trills just before the two releases.
for m, end, x, y in ((3, 6.5, 0, 0), (7, 9, 13, 12)):
    arm = e.long(m, x)
    arm.points = [(arm.tick, x, 3, True), (arm.last, y, 4, True)]
    for n in e.c.notes:
        if e.t(m) < n.tick < e.t(end) and n.kind == 'TAP' and n.cell in (4, 5, 8):
            n.cell, n.width = (4 if n.cell < 8 else 8), 4

# m12, 39. Real taps followed by a 100 ms sweep. No need to catch
# a second slide head at the turnaround, just swipe out on either side.
for m, x, way in ((12.625, 5, 'L'), (12.75, 7, 'R'), (39, 5, 'L')):
    e.swipe(m, x, way, head='CHR')

# m18. The right hand holds the widening body through all four pulses.
# Leave the left half for the repeated lifts, with plates only on the
# actual up-flicks between the first lift and the release.
e.clear(18.5, 19, ('FLK',))
arm = e.long(18, 11)
arm.points[1:] = [(t, 8, 8, True) for t, x, w, _ in arm.points[1:]]
e.add('CHR', 18.5, 0, 8)
e.line(18.5, 0, 19)
e.plates(*((18.5 + i/8, 0, 8, 5) for i in (1, 2, 3)))

# m22, 41, 65, 99, 141-148. The critical notes are the heads of the
# crossed, shaking or tapering paths. Each gets just one ground attack.
# Keep both outside fingers down at m41.5. The centre cannot lift then.
for m, key in ((22.25, 8), (41, 0), (41, 7), (41, 11), (65, 0),
               (99, 0), (141, 4), (143, 4), (147, 4)):
    strike(m, key)

# m26. One right-hand pulse train under the same finger, with an upward
# release alongside the new left-hand chord. Keep each width accent.
e.clear(26.5, 27.01, keys=(9, 16))
e.slide(*((26.5 + i/16, 9 + 2*(i%2), 7 - 3*(i%2)) for i in range(9)),
        ex=True, air='AIR')

# m39, 139. The left hand can lift on all three accents with the right
# playing the interleaved singles. The three short right-hand shutters
# in the reprise each have a real attack, a trace tip and an eighth rest.
e.air(39.625, 3)
e.air(139.625, 3, 'AUL')
for m in (139.25, 139.5):
    arm = e.long(m, 13)
    arm.points[-1] = (arm.last - 2, 13, 3, True)

# m47-50. One played head opens into two arms on the same keys. Start
# the fingers side by side and open the fork on the original bend. The
# other hand hits the uncovered part of the broad outside tap.
for m, right in ((47, False), (48, True), (49, False), (49.5, True)):
    outer, inner = sorted((l for l in e.c.longs if l.tick == e.t(m)),
                          key=lambda l: abs(l.points[-1][1] - 5), reverse=True)
    for arm, x, width, turn, size in ((outer, 0, 3, 5, 3), (inner, 3, 2, 8, 4)):
        x = 16 - x - width if right else x
        turn = 16 - turn - size if right else turn
        arm.points[:2] = [(arm.tick, x, width, True), (e.t(m + .125), turn, size, False)]
        arm.ex = True
        arm.air = 'AIR'
e.place(47.75, 8, 12, 4)
e.place(48.75, 0, 0, 4)
for m in (50.25, 50.5):
    e.air(m, 11)

# m62, 94, 118. Fast runs from the right. Keep the grounded leftward
# swipes across centre and protect the following taps against overshoot.
for m, end in ((62, 63), (94, 94.625), (118, 118.75)):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick < e.t(end):
            n.flick = 'L'
for m, x in ((94.25, 0), (118.75, 5)):
    e.kind(m, x, 'CHR')

# m65. Two flashes on the held screen, both before the jump. The centre
# opens into a wedge. The sides stand still first, then bend inward.
for m in (65, 65.5):
    for side in (-1, 1):
        e.draw((m + 183/384, 8 + side), (m + 185/384, 8 + 4*side), color='BLK')
        x = 8 + 4*side
        y = x if m == 65 else 8 + 2*side
        e.draw((m + 187/384, x), (m + 188/384, y), (m + 189/384, x), color='BLK')

# m68. The hands separate and lift together before the centre accent.
# m69. Keep the single-lane pickup in the gap between the outer strips.
e.air(68.25, 11, 'AUR')
arm = e.long(69.625, 6)
arm.points[0] = (arm.tick, 7, 2, True)

# m84, 88. The hand on the rattling strip follows its taper. Reserve
# the other edge of the full-width hit for the separate rising hand.
# Its repeated traces move the AIR line. The first plates fit in
# the space the taper has already opened, the last above the gap
# beside the next hit at 85 and 89.
for m, pulses in ((84, ((1/6, 6), (2/6, 8), (3/6, 7), (4/6, 8), (5/6, 5))),
                  (88, ((1/12, 4), (2/12, 6), (3/12, 8), (3/8, 7),
                        (1/2, 7), (11/16, 8), (7/8, 3)))):
    arm = e.long(m - 1, 5)
    for i, (t, x, w, shown) in enumerate(arm.points):
        if t >= e.t(m):
            if m == 84 and x < 4:
                arm.points[i] = (t, 4, round(x + w - 4, 3), shown)
            if m == 88 and x + w > 12:
                arm.points[i] = (t, x, round(12 - x, 3), shown)
    e.clear(m, m + 1)
    key = 0 if m == 84 else 12
    e.add('CHR', m, key, 4)
    steps = [(m + dt, 0 if m == 84 else 16 - w, w, 5) for dt, w in pulses]
    last, x, w, h = steps[-1]
    e.line(m, key, last, via=steps[:-1])
    e.c.lines[-1].points[-1] = (e.t(last), x, w, h, True)
    e.plates(*steps[:-1])

# m90. All eight up-flicks are on the same raised hand. End on the
# last accent and keep the outside landing visible beyond the line.
e.clear(90.55, 91.01)
e.kind(90.5, 4, 'CHR')
e.line(90.5, 4, 91)
e.action_span(91, 5, 6)
e.plates(*((90.5 + i/16, 5, 6, 5) for i in range(1, 8)))

# m96-97, 106. The diagonal lifts alternate hands, then the centre
# lift gives both hands a beat before the simultaneous accent.
for m, x, way in ((96.625, 0, 'AUL'), (96.75, 9, 'AUR'), (97, 4, 'AIR'), (106, 0, 'AIR')):
    e.air(m, x, way)

# m99-103. Stay on the centre strip through the original speed jump.
# Keep all four pairs of unplayed side flashes, including the first.
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(99) <= g.tick < e.t(99.1):
        e.c.crushes.extend(trail(g))

# m115-116. A single full-width accent precedes two sets of unheaded
# shutters. Start both outside fingers there and let them stay down
# while the gaps jump about. No re-attack one eighth later.
e.cut(115, 0)
for key, x, w in ((0, 0, 3), (9, 7, 9)):
    arm = e.long(115.125, key)
    arm.points[:0] = [(e.t(115), x, w, True), (e.t(115.125) - 2, x, w, False)]
    arm.points[-1] = (*arm.points[-1][:3], True)
    arm.ex = True

# m148. The last left-hand traces continue the narrowing centre strip
# out to the edge. Both hands lift on m149, with no extra tap on the tip.
e.drop(148.8125, 5)
arm = e.long(147, 4)
arm.points.extend((e.t(148.75 + i/16), x, w, True)
                  for i, (x, w) in enumerate(((5, 3), (4, 3), (3, 3), (0, 4)), 1))
arm.air = 'AIR'

# m27-34. One finger can hold the middle of each thin rattling strip,
# but following its centre with a wider contact brushes the next key.
# Protect the adjacent attacks without flattening the shakes or the rolls.
for m, x in ((27.25, 1), (27.375, 8), (27.75, 8), (28.5, 3), (28.75, 3),
             (29.375, 9), (30, 11), (31.375, 5), (31.75, 11), (31.875, 4),
             (32.125, 4), (33.75, 1), (33.875, 1), (34.0625, 8)):
    e.kind(m, x, 'CHR')

# m37, 63, 146. Three-panel contact on the two-key lead-in can catch
# the following note 50 ms early. Keep the second strike on its beat.
for m, x in ((37.3125, 5), (63.0625, 5), (146.1875, 13)):
    e.kind(m, x, 'CHR')

# m62. Let the final trace reach another half-panel inwards. The long
# sweep now keeps moving all the way to the last flick.
e.place(62.625, 7, 6, 5)

# 116: hold both slide releases up to the next chord.
e.line(116.5, 0, 117, 1)
e.line(116.5, 8, 117, 12)
save(e, 778, 35)
