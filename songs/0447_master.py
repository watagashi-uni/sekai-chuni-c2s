"""folern MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])


def ground(notes, air=''):
    e.slide(*((n.tick/384, *span(n.cell, n.width), n in (notes[0], notes[-1]))
              for n in notes), ex=notes[0].trace or notes[0].crit, air=air)


def notes(a, b):
    return [n for n in source.notes if e.t(a) <= n.tick <= e.t(b)]


# m36-44. The two swipes move inwards opposite a lifted accent.
# Keep both traces and point them towards the centre. At 72 and
# 88 the hold releases into a sweep across the field.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(36.5) <= n.tick < e.t(45):
        n.flick = 'L' if n.cell + n.width/2 > 8 else 'R'
e.note(72 + 1/6, 5).flick = 'R'
e.note(88 + 1/6, 10).flick = 'L'

# m46.625-47. Each of the wide flicks can use the opposite hand
# from the last. Each hand gets 0.3 s between lifts.
e.air(46.75, 13, 'AUR')
e.air(46.875, 4, 'AUL')

# m54-62. Keep the real taps over the wide alternating holds.
# m64. Let the narrow release hang through the break. Both hands
# take the original pair of accents at 65.
e.line(64, 8, 65)

# m65-70 and 85. The outside hand lifts over a single opposite
# tap, landing on its own keys. Leave the faster alternating runs
# to both hands. At 75.75 and 91.75 the right hand returns onto
# a hold as the left hold releases.
for m, k in ((65.75, 1), (69.75, 14), (85.75, 1), (75.75, 13), (91.75, 13)):
    e.kind(m, k, 'CHR')
    e.line(m, k, m + .25, k)
    if m in (75.75, 91.75):
        e.long(m + .25, k).ex = True

# m68 and 84. Same-hand triples with taps on the other side.
# Keep the first and last flick, leaving the middle one grounded.
e.air(68, 12, 'AUR')
e.air(84, 2, 'AUL')

# m73-74 and 89-90. A tap leads the hand slowly out along the
# guide. Keep it down through all four traces. The other hand's
# hold starts as it arrives. The wide run can graze that head.
for m, key in ((73.5, 2), (74.5, 13), (89.5, 2), (90.5, 13)):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(m)]
    e.clear(m, m + .26)
    ground(notes(m, m + .25))
    if m > 89:
        e.long(m + .25, key).ex = True

# m91.625. As in 75.625, left flicks from the centre while right
# takes the outside up. Left comes down on the hold.
e.air(91.625, 6, 'AUL')

# m93-95. Lift the full-width hit on the side opposite the first
# tap of each run. Alternate the five taps and finish with the
# wide swipe, left then right. Keep the three quick swipes beside
# the hold tails at 99 and 103 and the short runs at 104.
for m in (93.75, 94.75):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m + .25):
            n.flick = 'L' if m == 93.75 else 'R'

# 100.625-101: each centre tap leads to two plain traces. Follow
# each guide once without rubbing into the next 16th. The opposite
# gold strike at each tip and the left re-strike at 100.8125 stay.
for m in (100.625, 100.875):
    e.cut(m, 7)
    e.clear(m + 1/16, m + 3/16, ('FLK',))
    ground([n for n in notes(m, m + 1/8) if n.tick == e.t(m) or n.trace])
# The hand arriving on the left can hit the same keys 75 ms early.
e.kind(100.8125, 1, 'CHR')

# m107-110. None of these three return guides starts with a
# flick. Follow each trace on the ground. At 107.625 leave the
# left release and its outward swipes alone. At 108.125 the
# left hold also leads into a return, opposite the real right
# tap. End the right sweep in time for the new outside hold.
e.c.lines = [l for l in e.c.lines if l.points[0][0] not in
             (e.t(107.625), e.t(108.125), e.t(110.5625))]
e.cut(107.625, 14)
e.cut(108, 14)
ground([n for n in notes(107.625, 108) if n.cell >= 5])
e.clear(108.125, 108.51)
left = e.long(108, 9)
left.kind = 'SLD'
right = notes(108.125, 108.125)
for i in range(1, 6):
    t = 108.125 + i/16
    a, b = sorted(notes(t, t), key=lambda n: n.cell)
    left.points.append((a.tick, *span(a.cell, a.width), False))
    right.append(b)
left.points.append((e.t(108.5), 8, 3, True))
ground(right)
e.long(108.5, 14).ex = True
e.cut(110.5625, 4)
e.cut(111, 1)
ground([n for n in notes(110.5625, 111) if n.tick < e.t(111) or n.trace], 'AIR')

# m109. Each hand travels inwards, even when the first trace is
# still on the same side. The middle run goes right from the hold.
for m, k, direction in ((109.1875, 9, 'L'), (109.3125, 4, 'R'), (109.375, 6, 'R'),
                        (109.5625, 12, 'L'), (109.625, 9, 'L')):
    e.note(m, k).flick = direction

# m112. Keep the rapid stepped zigzag. The last traces sweep
# right into an up flick. Let that hand hang until the music ends
# while the other starts the long left taper on a gold head.
for n in e.c.notes:
    if e.t(112.75) <= n.tick < e.t(112.9375):
        n.flick = 'R'
e.cut(112.9375, 12)
e.add('CHR', 112.9375, 8, 8)
e.long(112.9375, 1).ex = True
e.line(112.9375, 12, 115)

# 16: open out from the paired flicks to the next chord.
e.line(16.375, 0, 16.625, 0)
e.line(16.375, 8, 16.625, 12)
# 17-23: hold both hold releases through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((17.875, 4, None), (17.875, 12, 8), (18.875, 0, 4), (18.875, 8, None),
                (19.875, 4, None), (19.875, 12, 8), (21.875, 4, None), (21.875, 12, 8),
                (22.875, 0, None), (22.875, 8, 12), (23.875, 4, 0), (23.875, 12, None)):
    e.line(m, x, m+0.25, y)
# 57: keep the right hand up from the hold release to the next tap
# while the left takes the intervening tap.
e.line(57, 8, 57.375, 8)
save(e, 447, 32)
