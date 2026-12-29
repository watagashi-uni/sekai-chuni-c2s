"""キラー（REMIX） MASTER"""
from song import *
import json

from draft import stroke

e = start()
e.c.lines.clear()


def gather(m, width, cells, step=1/16, ex=True):
    """A finger already inside each successive trace, on one even-width path."""
    for i, x in enumerate(cells):
        e.cut(m + step * i, x)
    e.glide(width, *((m + step * i, x) for i, x in enumerate(cells)), ex=ex)


def strike(m, x):
    """Use the one real critical attack as the head of its headless body."""
    e.cut(m, x)
    e.long(m, x).ex = True


# m2. The right hand is already on the four traces as the two arms fan out.
# Lift from the two tips themselves. A flick under either tip needs a re-hit.
e.cut(2.125, 8)
e.drop(2.25, 8)
right = e.long(2.5, 8)
right.points[:0] = [(e.t(2.125 + i/8), 8, 3, True) for i in range(3)]
right.ex = True
e.clear(2.75, 2.76, ('FLK',))
for x in (0, 8):
    e.air(2.75, x)

# m3-8. The tap starts the taper. The other hand follows four slow ground
# positions, not an aerial shortcut between the two outer notes.
for m, x, cells in ((3, 5, (7, 5, 4, 3)), (7, 0, (13, 12, 11, 9))):
    strike(m, x)
    e.cut(m + 1.125, cells[0])
    e.cut(m + 1.5, cells[-1])
    e.glide(3, *((m + 1.125 + i/8, k) for i, k in enumerate(cells)))

# m10, 42, 63, 142. Four shallow steps fit under a single hand. Keep the
# two attacks distinct and use the original intermediate beats as relays.
for m, width, cells in (
        (10, 5, (0, 1, 3, 4)), (10.25, 5, (11, 9, 8, 7)),
        (42.5, 5, (5, 4, 2, 1)), (42.75, 5, (6, 8, 9, 10)),
        (63, 4, (12, 11, 9, 8)), (63.25, 4, (0, 1, 3, 4)),
        (63.5, 5, (11, 9, 8, 7)), (63.75, 5, (0, 1, 3, 4)),
        (142, 5, (6, 8, 9, 10)), (142.25, 5, (5, 4, 2, 1))):
    gather(m, width, cells)

# m12. Right in, then left in while the right takes the outside tap.
# The following 25 ms pulses change width about one stationary centre.
e.drop(12.25, 12)
e.cut(12.375, 0)
e.glide(4, (12.25, 12), (12.3125, 9), (12.375, 7), ex=True)
e.glide(4, (12.375, 0), (12.4375, 3), (12.5 - 2/384, 5), ex=True)
e.clear(12.625, 12.89)
e.slide(*((12.625 + i/32, 5 - i%2, 6 + 2*(i%2)) for i in range(9)))

# m14, 38, 138. The long diagonal swipes are playable as single strokes.
# Keep the centres at least two keys apart, including the approach to an
# edge, so a continuous swipe still moves at the final trace.
for m, x in ((14.125, 1), (14.375, 10), (38.5625, 10), (38.8125, 1),
             (138.5625, 1), (138.8125, 10)):
    e.place(m, x + 1, x, 5)
for m in (38.6875, 38.9375, 138.6875, 138.9375):
    e.place(m, 5, 4, 8)
e.kind(14.5, 0, 'CHR')
for m, way in ((38.5, 'L'), (38.75, 'R'), (138.5, 'R'), (138.75, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick < e.t(m + .25):
            n.flick = way

# m17-19. Three increasingly wide rightward runs. The last five upward
# pulses are all over the right edge while the left hand lands independently.
gather(17, 3, (3, 5, 8, 11), step=1/8)
gather(17.5, 4, (0, 4, 8, 12), step=1/8)
gather(18, 5, (0, 3, 5, 8, 11), step=1/8)
e.line(18.5, 11, 19)
e.plates(*((18.5 + i/8, 11, 5, 5) for i in (1, 2, 3)))

# m26. Each tap starts its own stationary run. The other hand plays the
# inside singles. The left pulse train ends in a lift beside the right tap.
for m, x, start in ((26, 0, 26.0625), (26.25, 9, 26 + 1/3)):
    e.cut(m, x)
    e.drop(start, x)
    e.hold(m, m + .25, x, 7)
e.clear(26.5, 27.01, keys=(0, 7))
e.slide(*((26.5 + i/16, i%2, 7 - 3*(i%2)) for i in range(9)), ex=True, air='AIR')

# m34-38, 135-138. Each shutter is a new strike. Start the second fan
# opposite the first tip, and give each outside finger its own lane through
# the broad accents. Keep the trace at the inside edge of each accent.
fan = e.long(34.75, 0)
fan.points[0] = (fan.tick, 0, 12, True)
fan.ex = True
for base, flip in ((35, False), (135, True)):
    def shutter(offset, left, width, end, size):
        x = 16 - left - width if flip else left
        y = 16 - end - size if flip else end
        l = e.long(base + offset, x)
        l.points = [(l.tick, x, width, True), (l.last, y, size, True)]

    shutter(.875, 4, 8, 5, 7)
    shutter(1.25, 7, 5, 8, 4)
    for i, (left, width) in enumerate(((3, 5), (5, 8), (8, 11), (11, 12))):
        shutter(2.125 + i/4, 0, left, 0, width)

    # A full eighth rest at 300 BPM is exactly the auto-join window.
    # Release two ticks sooner so the intervening attack stays distinct.
    for f in (.5, .625, .75, 1, 1.875, 2, 2.125, 2.375, 2.625):
        arm, = [l for l in e.c.longs if l.tick == e.t(base + f)]
        arm.points[-1] = (arm.last - 2, *arm.points[-1][1:])
for m, x in ((34.75, 0), (67.875, 7)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last - 2, *arm.points[-1][1:])

# m40, 140. The interleaved singles use the other hand, leaving the
# original three directional lifts 200 ms apart on the same side.
e.air(40.125, 7, 'AUR')
e.air(140.375, 5, 'AUL')

# m41, 141. Start the unheaded sweep on the first real tap. The second
# attack sits beside the centre step, on the side the moving hand leaves.
for m, x in ((41, 4), (141, 9)):
    e.cut(m, 5)
    arm = e.long(m, 7)
    arm.points[:1] = [(arm.tick, 5, 6, True), (arm.tick + 2, 7, 2, False)]
    e.place(m + .5, 4, x, 3)

# m43-46, 65. One critical hit per shaking strip, including the broad
# screen at the break. Preserve all of the original oscillations.
for m, x in ((43, 0), (44, 1), (45, 3), (45.5, 4), (46, 4), (46.5, 4), (65, 0)):
    strike(m, x)

# m62-64. Small left-hand shifts against the high taps, then a stationary
# pulse just like the seven other pairs in this alternating roll.
gather(62, 5, (3, 1, 0), ex=False)
gather(62.5, 5, (0, 1, 3), ex=False)
e.clear(64.25, 64.36)
e.hold(64.25, 64.3125, 7, 6, ex=True)

# m64. Protect the right attack from a wide left hand at the previous tip.
e.long(64, 8).ex = True

# m67. Both hands sweep in parallel and reverse together. Give each
# 33 ms stroke a landing before the two flicks so it works from rest.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(67) <= n.tick < e.t(67.5):
        if n.tick % 96:
            n.flick = 'L' if n.tick < e.t(67.25) else 'R'
        else:
            n.kind, n.flick = 'CHR', ''

# m78, 110. Two-panel traces at the ends of the fast outer flick runs
# belong to the same swipe. A tap here would need a new finger in 17 ms.
for m, x, direction in ((78, 3, 'L'), (110, 11, 'R')):
    tip = e.note(m + 13/24, x)
    tip.kind, tip.flick = 'FLK', direction

# m83-89. Six guide strands converge on one repeated upward gesture.
# A single carried line follows each fan. Each plate marks an actual lift,
# with the final one left to the line's action. No landing tap at either tip.
e.c.crushes = [z for z in e.c.crushes if not e.t(87) <= z.tick < e.t(89)]
for m, x, pulses in ((83, 7, (0, 1/6, 2/6, 3/6, 4/6, 5/6)),
                     (87, 1, (0, 1/12, 2/12, 3/12, 3/8, 1/2, 11/16, 5/6))):
    e.clear(m + 1, m + 2)
    e.line(m, 0, m + 1 + pulses[-1], via=[(m + 1, x, 8, 5)])
    e.c.lines[-1].points[-1] = (e.t(m + 1 + pulses[-1]), x, 8, 5, True)
    e.plates(*((m + 1 + f, x, 8, 5) for f in pulses[:-1]))
# 84 and 88: the next stairs approach from the opposite edge.
# Keep both last ups on the exposed side of the respective fans.
e.action_span(84+5/6, 11, 4)
e.action_span(88+5/6, 1, 7)

# m98. The two broad pulls start at opposite edges. Leave the new head
# clear of the preceding tip, then keep the two sharp V turns into the stop.
e.clear(98, 98.5, keys=(8, 16))
e.clear(98.25, 98.5)
e.glide(8, (98, 8), (98.0625, 7), (98.125, 5), (98.1875, 4))
e.slide((98.25, 0, 4), (98.3125, 1, 7), (98.375, 3, 7), (98.4375, 4, 7))
e.clear(98.75, 99)
e.slide((98.75, 0, 5), (98.8125, 3, 7), (98.875, 5, 8), (98.9375, 3, 7), ex=True)
e.kind(99, 0, 'CHR')

# m105. The outside edges stay fixed as the two hands close in turn.
# The following broad lifts have a separate hand available for each.
for m, right in ((105.5, True), (105.75, False)):
    e.clear(m, m + .25)
    e.slide(*((m + i/16, 16 - w if right else 0, w)
              for i, w in enumerate((11, 8, 5, 3))), ex=True)
e.air(106, 4)

# m114. Four wide traversals alternate under the speed cuts. Each has
# enough horizontal travel for one sweep. Turn at the four real strikes.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(114) <= n.tick < e.t(115):
        n.flick = 'LR'[(n.tick // 96) % 2]

# m115, 129.75. Keep the incoming hit safe if the preceding swipe
# carries one key farther into the broad head.
e.long(115, 0).ex = True
e.long(129.75, 9).ex = True

# m124. Four taps followed by traces narrowing under that finger in 25 ms.
# Hold each to the last pulse instead of rubbing across the next attack.
e.clear(124.5, 125)
for i, x in enumerate((3, 8, 0, 5)):
    m = 124.5 + i/8
    e.hold(m, m + 1/32, x, 8)

# m133. The two stationary one-lane trace pairs are mirror images.
e.clear(133.5, 133.75)
e.hold(133.5, 133.625, 1, 2, ex=True)

# m143-148. The outer hand releases its held edge while the free hand
# swipes across the exposed part of the trace. Leave both tips clear.
e.place(143.5, 4, 4, 3)
e.place(145.5, 7, 7, 5)
e.place(147.5, 5, 8, 3)
e.place(148.5, 0, 4, 5)
for m, x in ((143.5, 4), (144.5, 5), (145.5, 7), (147.5, 8), (148.5, 4)):
    start_note = e.note(m, x)
    start_note.kind, start_note.flick = 'CHR', ''

# m65-66, 99, 101, 103. These flashes are made of unplayed strokes only
# 1-8 source ticks long. Rounding both ends independently would erase them
# or stretch them across a 10000x jump. Fit each distinct edge just before
# that jump, in the pause. Neither played ticks nor jump times move.
def flashes():
    with open(sys.argv[1], encoding='utf-8') as f:
        raw = json.load(f)
    notes = {n['id']: n for n in raw['NoteList']}
    events = {a['ticks']: a['changeValue'] for a in raw['MusicScoreEventDataList']
              if a['eventType'] == 1}
    speeds = {k: v for t, d, v in e.c.sfl for k in range(t, t + d)}

    def centre(n):
        return (n['laneStart'] + n['laneEnd'] + 1) * 2/3

    for a, rate in sorted(events.items()):
        m = a // 1920
        if rate != 32 or m not in (65, 66, 99, 101, 103):
            continue
        b = min(t for t, v in events.items() if t > a and v == 10000)
        strokes = [(n, notes[n['nextConnectionId']]) for n in notes.values()
                   if n['noteBaseType'] == 9 and a <= n['ticks'] < b]
        edges = sorted({a, b} | {n['ticks'] for pair in strokes for n in pair})
        jump = round(b/5)
        assert edges[-1] == b and speeds[jump] > 1000
        at = {b: jump}
        for u, v in reversed(list(zip(edges, edges[1:]))):
            at[u] = min(round(u/5), at[v] - 1)

        # Keep the integrated travel of each stroke and that of the whole
        # frame. The last word at m66 also switches from 32x to 16x.
        total = sum(speeds.get(k, 1) for k in range(at[a], jump + 1))
        for u, v in zip(edges, edges[1:]):
            travel = 0
            for t in range(u, v):
                rate = events.get(t, rate)
                travel += rate/5
            for k in range(at[u], at[v]):
                speeds[k] = travel / (at[v] - at[u])
        # At m66 the held screen ends ON the jump. Put the rounding
        # balance in the blank lead-in so its release stays put as well.
        adjust = at[a] if m == 66 else jump
        speeds[adjust] += total - sum(speeds[k] for k in range(at[a], jump + 1))
        for p, q in strokes:
            e.c.crushes.append(stroke(at[p['ticks']], centre(p), at[q['ticks']], centre(q),
                                      'BLK' if m < 99 else 'AQA'))

    e.c.sfl = []
    for t, v in sorted(speeds.items()):
        v = round(v, 6)
        if v == 1:
            continue
        if e.c.sfl:
            k, length, last = e.c.sfl[-1]
            if k + length == t and last == v:
                e.c.sfl[-1] = (k, length + 1, v)
                continue
        e.c.sfl.append((t, 1, v))


flashes()

# 27: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(27, 0, 27.375, 3)
# 61: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(61.5, 0, 62, 3)
save(e, 778, 33)
