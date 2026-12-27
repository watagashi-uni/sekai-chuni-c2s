"""征け MASTER"""
from song import *
from draft import stroke, trail
e = start()
e.c.lines.clear()

# 1, 3, 9 and 11: the chord starts the unheaded arms.
# Keep both hands down on the double entries. When only
# one stays down, the other takes the original lift.
for m in (1, 3):
    e.cut(m, 0)
    e.cut(m, 8)
e.cut(3.5, 11)
for m, x, y, way in ((9.875, 5, 0, 'AUR'), (11, 0, 11, 'AUL')):
    e.cut(m, x)
    e.air(m, y, way)

# 8-9: follow the widening ups through the slowdown.
# The burst after the last pulse is a picture, not a hit
# in the instantaneous scroll.
e.clear(8.25, 9.01, ('FLK',))
e.line(8, 5, 8.75, via=((8.25, 4, 8, 5, True), (8.5, 3, 10, 5, True)))
e.c.lines[-1].points[-1] = (e.t(8.75), 1, 14, 5, True)
e.add('CHR', 9, 0, 16, air='AIR')
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(9) <= g.tick < e.t(9.1):
        e.c.crushes.extend(trail(g))

# 12: the first two outside lifts lead into the centre
# stack. Keep the original split at the release.
for x, m in ((0, 12.5), (11, 12.25)):
    e.kind(12, x, 'CHR')
    e.long(m, x).ex = True
    e.line(12, x, m, x)

# 13-17: the six shrinking beams spread out across the
# field. Trace both edges without asking for another hit.
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(13.875) <= g.tick < e.t(17):
        e.c.crushes.extend(trail(g))

# 19-20: a single wide accent sits below both outward
# swipes. Strike one half with each hand and take the
# exposed edges; no extra one-panel hit in the middle.
for m, x in ((19.25, 4), (19.5, 3), (19.75, 3), (20, 0), (20.25, 0)):
    e.cut(m, x)
    for n in e.c.notes:
        if n.tick == e.t(m) and n.kind == 'FLK':
            n.kind, n.flick = 'CHR', ''

# 20-27: preserve both diagonal runs. For the following
# unheaded curves use the actual critical taps as heads.
for m in (20.5, 20.75):
    e.drop(m, 0)
    width = 4 if m == 20.5 else 5
    # Keep both edges parallel on the guide, with four
    # equal subdivisions instead of uneven panel jumps.
    e.glide(width, *((m+i/16, round((16-width)*i/4)) for i in range(5)),
            ex=True, air='AIR' if m == 20.75 else '')
for m, x in ((21.25, 5), (23, 5), (24.75, 5), (25.25, 5), (27, 5), (27.5, 7)):
    e.cut(m, x)
    e.long(m, x).ex = True
for m, x, y in ((22.5, 5, 5), (22.5, 12, 12), (26.5, 0, 0), (26.5, 5, 5)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
e.line(28.5, 1, 29, 0)

# 31-32: two short stationary rows alternate. Each
# played hand lasts three pulses, its partner two.
e.clear(31, 32.51, ('FLK',))
for m, x, w, y, v in ((31, 11, 2, 3, 2), (31.5, 5, 3, 13, 3), (32, 8, 3, 0, 3)):
    e.cut(m, x)
    e.slide((m, x, w), (m+.25, x, w), (m+.5, x, w))
    e.hold(m+.125, m+.375, y, v, ex=True)

# 34: the same two raised hands already cover the
# widening flashes. Show the moving edges under the ups.
e.clear(34.25, 34.6, ('FLK',))
def edges(m, end):
    ns = [n for n in e.source.notes if e.t(m) < n.tick < e.t(end) and n.trace]
    head = min((n for n in e.source.notes if n.tick == e.t(m)),
               key=lambda n: abs(n.cell-ns[0].cell))
    for a, b in zip([head] + ns, ns):
        for i in (0, 1):
            e.c.crushes.append(stroke(a.tick, a.cell+i*a.width, b.tick, b.cell+i*b.width, 'YEL'))

edges(34.25, 34.4)
edges(34.5, 34.65)

# 35-38: the narrow ripples are on the ground. Keep
# every anchor tap and trace turn, leaving room for the
# other hand's independent hits on the adjacent panels.
e.clear(37, 38.27, ('FLK',))
e.cut(35.75, 11)
e.cut(37, 3)
for m, x, y, count in ((35, 11, 9, 6), (36, 3, 4, 8), (37, 11, 9, 2),
                       (37.25, 5, 4, 2), (37.5, 8, 9, 2), (37.75, 3, 4, 2),
                       (38, 11, 9, 2)):
    e.cut(m, x)
    e.slide(*((m+i/8, x if i%2 == 0 else y, 2) for i in range(count+1)))

# 41-47: the outside traces lead into short holds in
# just 25 ms. Start each strip on its first flash, keeping
# the long centre lane clear and its pulse rhythm intact.
for m, x, y in ((41, 11, 13), (41.5, 0, 3), (42, 13, 11), (42.5, 3, 0),
                (43, 0, 3), (43.5, 3, 5), (44, 5, 8), (44.5, 13, 11),
                (45, 11, 8), (45.5, 8, 5), (46, 0, 5), (46.5, 3, 8), (47, 8, 13)):
    e.clear(m, m+1/64)
    arm = e.long(m+1/64, y)
    arm.kind, arm.ex = 'SLD', True
    a = 9 if x == 8 else x
    b = 9 if y == 8 else y
    w = 3 if b in (0, 13) else 2
    arm.points = [(e.t(m), a, 3 if a in (0, 13) else 2, True),
                  (arm.tick, b, w, True), (arm.last, b, w, True)]

# 49-53: the moving hand stays down. Lift the releasing
# hand on the side changes and keep all the offbeat hits.
for m, x in ((49, 8), (50, 0), (51, 8), (51.5, 0), (52, 8), (53, 0)):
    e.cut(m, x)
    e.long(m, x).ex = True
for m, x, way in ((49, 8, 'AUL'), (50, 0, 'AUR'), (51, 8, 'AUL'), (51.5, 0, 'AUR')):
    e.long(m, x).air = way
e.air(53, 11, 'AUL')
for m in (52.8125, 53.8125):
    e.kind(m, 5, 'CHR')

# 55: continue the taper directly into the broad return
# stroke, keeping its sharp reversal and the opposite up.
e.cut(55, 0)
arm = e.long(55, 0)
arm.ex = True
arm.points[:1] = [(arm.tick, 0, 8, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
e.clear(55.28, 55.76, ('FLK',))
arm.points.extend([(e.t(55.35), 4, 5, True), (e.t(55.5), 9, 7, True),
                   (e.t(55.65), 4, 5, True), (e.t(55.75), 0, 3, True)])

# 57-58: raise across the open intervals and return to
# the next group of three hits.
for m, x, y in ((57, 0, 8), (57.5, 5, 0), (58, 1, 8)):
    e.line(m, x, m+.25, y)

# 59-60: two superimposed ribbons outline one held path.
# Keep the second as an outline and give the other hand
# the original changes of direction in the air.
e.cut(59, 0)
arm = e.long(59, 0)
arm.ex = True
for m, x in ((59, 8), (59.25, 3), (59.5, 4), (59.75, 3), (60, 4)):
    e.drop(m, x)
    other = next(g for g in e.source.longs if g.tick == e.t(m) and round(g.points[0][1]) == x)
    e.c.crushes.extend(trail(other))
e.clear(59.2, 60.1, ('FLK',))
e.line(59, 8, 60.375, 8, via=((59.25, 0, 12, 5, True), (59.5, 4, 12, 5, True),
                              (59.75, 0, 12, 5, True), (60, 4, 12, 5, True)))
e.cut(60.5, 4)
e.long(60.5, 4).ex = True
e.air(60.4375, 0, 'AUR')

# 62: sweep from the converging tips on the open sides.
e.place(62.75+1/128, 3, 2, 3)
e.place(62.75+1/128, 9, 11, 3)

# 63-66: alternate the original directional lifts. At
# the end each contraction belongs to that same lift.
for m in (63.25, 63.75, 64.25, 64.75):
    for i in range(5):
        t = m+i/16
        n = next(n for n in e.source.notes if n.tick == e.t(t))
        e.air(t, round(n.cell+1), 'AUL' if n.flick == 'L' else 'AUR')
e.clear(65.25, 66.1, ('FLK',))
e.air(65.4375, 1, 'AUL')
e.air(65.6875, 3, 'AUL')
for m in (65.25, 65.4375, 65.5, 65.6875, 65.75, 65.9375, 66):
    edges(m, m+.06)

# 21 and 25: alternate the slide releases over the rests, starting on
# the left.
for m, x in ((21.5, 0), (25, 12)):
    e.line(m, x, m+0.25, x)
# 49: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(49, 0, 49.25, 0)
# 58: carry the left flick straight up to the next slide.
e.line(58.75, 0, 59, 0)
save(e, 600, 29)
