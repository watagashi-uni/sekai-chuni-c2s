"""IMAWANOKIWA MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])


def step(m, key, dest):
    # The short guide reaches the next strip in six ticks.
    tap = e.note(m, key)
    e.c.notes.remove(tap)
    dest.kind = 'SLD'
    dest.ex = dest.ex or tap.kind == 'CHR'
    dest.points.insert(0, (tap.tick, tap.cell, tap.width, True))


def split(t):
    return sorted(span(n.cell, n.width) for n in source.notes if n.tick == t and n.trace)


# m6 and 34-35. The gold trace is the tip of the short swipe,
# not a second tap 21-26 ms later. At m70.875 and 71 the swipes
# start from releases, mirroring 36.875 and 37.
for m, k, direction in ((6, 4, 'L'), (6.25, 11, 'R'), (6.5, 4, 'L'),
                        (34.5, 3, 'L'), (35, 13, 'R'), (35.5, 3, 'L'),
                        (70.875, 5, 'L'), (71, 10, 'R')):
    n = e.note(m + 6/384, k)
    n.kind, n.flick = 'FLK', direction

# m11-19. A tap leads out to each short hold, including the
# narrow trace on its head. Keep each as its own small slide.
# The pairs in 17 and 91 also reach both outer heads in 6 ticks.
for m, k, side in ((11.75, 11, 14), (11.875, 5, 1), (19.5, 11, 14),
                   (19.75, 5, 1), (19.875, 11, 14), (17.75, 5, 1),
                   (17.75, 11, 14), (91, 5, 1), (91, 10, 14)):
    step(m, k, e.long(m + 6/384, side))

# m13-25 and 95. The gold taps at the starts of the headless
# strips are their attacks. At 20.875 both hands close together.
for m, k in ((13.75, 7), (17.25, 5), (20.875, 2), (20.875, 13),
             (21.75, 7), (25.25, 10), (95.5, 13)):
    e.cut(m, k)
    e.long(m, k).ex = True

# m24. The upper two echoes of the right slide have no judgements.
# Draw them without two extra heads at the same position.
for l in e.c.longs[:]:
    if l.tick == e.t(24) and not l.air:
        e.c.longs.remove(l)
for l in source.longs:
    if l.tick == e.t(24) and not l.head:
        e.c.crushes.extend(trail(l))

# m30 and 72. The wide up fans out to a pair of real side
# flicks in 6 ticks. Split the gold start and lift at the tips.
for m in (30, 72):
    e.clear(m, m + .02)
    for i, tip in enumerate(split(e.t(m) + 6)):
        e.slide((m, 4 + 4*i, 4), (m + 6/384, *tip), ex=True, air=('AUL', 'AUR')[i])

# m37.5 and 71.5. Both hands sweep the same way from a slide
# tail and a tap. Finish the flicks together after both steps.
for m, k, pickup, air in ((37.5, 8, 13, 'AUL'), (71.5, 7, 2, 'AUR')):
    old = e.long(m, k, end=True)
    tap = e.note(m, pickup)
    new = Long('SLD', [(tap.tick, tap.cell, tap.width, True)], ex=tap.kind == 'CHR')
    e.c.longs.append(new)
    e.clear(m, m + .04)
    for dt in (6, 12):
        for l, tip in zip((old, new) if m < 40 else (new, old), split(e.t(m) + dt)):
            l.points.append((e.t(m) + dt, *tip, dt == 12))
            l.air = air

# m38, 64 and 79. The two curves meet, then flick apart
# immediately. Carry both hands out on the original guides.
for start, m, length in ((37.75, 38, 6), (63.5, 64, 6), (79.25, 79.375, 6),
                         (79.75, 79.875, 12)):
    arms = sorted((l for l in e.c.longs if l.tick == e.t(start)), key=lambda l: l.points[0][1])
    e.clear(m, m + .04)
    for dt in range(6, length + 1, 6):
        for l, tip, air in zip(arms, split(e.t(m) + dt), ('AUL', 'AUR')):
            l.points.append((e.t(m) + dt, *tip, dt == length))
            l.air = air

# m68-69. The unjudged tail widens before the next half of
# the same arc. The other hand takes the gold tap and flicks
# outwards, without interrupting the held hand.
for m, k, air in ((68.5, 4, 'AUR'), (69, 11, 'AUL'), (69.5, 4, 'AUR')):
    held, after = e.long(m, k, end=True), e.long(m, k)
    held.points.append((e.t(m) + 2, *after.points[0][1:3], False))
    held.points.extend(after.points[1:])
    e.c.longs.remove(after)
    tap = e.note(m, 7)
    e.clear(m, m + .02)
    e.slide((m, tap.cell, tap.width), (m + 6/384, *split(e.t(m) + 6)[0]), ex=True, air=air)

# m75. The swipes beside the outward flicks travel inwards.
e.note(75.515625, 4).flick = 'R'
e.note(75.765625, 10).flick = 'L'
e.note(75.78125, 7).flick = 'L'

# m80-81. Each widening gold hit has a middle trace and a
# right flick. Keep all eight short strokes and their original
# widths. Left keeps tapping outside the moving right hand.
for i in range(8):
    m = 80.1875 + i*3/16
    run = [n for n in source.notes if e.t(m) <= n.tick <= e.t(m) + 8]
    e.clear(m, m + .03)
    e.slide(*((n.tick/384, *span(n.cell, n.width), n != run[1]) for n in run), ex=True, air='AUR')
e.long(81.6875, 13).ex = True

# m83.75. Two gold attacks close in on the same trace. Keep
# both short strokes with a shared tip and no extra swipe.
e.clear(83.75, 83.79)
for x, mid in zip((0, 11), split(e.t(83.75) + 6)):
    e.slide((83.75, x, 5), (83.765625, *mid, False), (83.78125, 5, 6), ex=True)

# m88. The full hit immediately sheds its left half, which
# flicks up while the right half stays on the shrinking slide.
e.cut(88, 3)
e.add('CHR', 88, 0, 8, air='AIR')
right = e.long(88, 12)
right.points[0] = (right.tick, 8, 8, True)
right.ex = True

# m93. Both hands swipe right. The left release then runs to
# the middle beside the next rightward swipe. Protect the hold
# and both fresh heads of the final shaking pair from the swipes.
for k in (6, 13):
    n = e.note(93.140625, k)
    n.kind, n.flick = 'FLK', 'R'
left = e.long(93.75, 2)
e.cut(93.96875, 4)
e.cut(94, 7)
left.points.extend([(e.t(93.96875), 3, 4, False), (e.t(94), 5, 6, True)])
for m, key in ((94, 14), (96.21875, 14), (97.25, 1)):
    e.long(m, key).ex = True

# 0 and 4: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((0, 8, 8), (0.875, 0, 0), (4.875, 0, 4)):
    e.line(m, x, m+0.25, y)
# 17 and 89: carry the paired lifts over the gap to the two new heads.
for m, x, y in ((17.5, 4, 3), (17.5, 8, 9), (89.75, 0, 0), (89.75, 8, 9)):
    e.line(m, x, m+0.25, y)
# 25, 92 and 94: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((25, 8, 8), (92.375, 12, 12), (92.75, 0, 0), (94.375, 4, 0)):
    e.line(m, x, m+0.25, y)
# 40: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(40, 0, 40.25, 3)
# 76: open out from the paired flicks to the next chord.
e.line(76, 0, 76.25, 0)
e.line(76, 8, 76.25, 12)
# 76 and 77: carry the right-hand flicks to the next hits while the
# left hand takes the offbeats.
for m, x, y in ((76.75, 8, 9), (77.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 84 and 85: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((84.75, 12, 8), (85.75, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 584, 32)
