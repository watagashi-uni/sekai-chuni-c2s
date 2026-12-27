"""アルティメットセンパイ MASTER"""
from song import *
from draft import path, span
e = start()
e.c.lines.clear()


def guide(m, key):
    """The source guide that starts there."""
    return min((g for g in e.source.longs if g.kind == 'GUIDE' and abs(g.tick-e.t(m)) <= 1),
               key=lambda g: abs(g.points[0][1]+g.points[0][2]/2-key))


def follow(m, key, air='', turn=None, head=True):
    """The tap (or the soft trace) at m is dragged along its guide to the end:
    one SLIDE. Its traces go; turn: where the way back starts, shown."""
    g = guide(m, key)
    pts = [p for i, p in enumerate(g.points) if not i or p[:3] != g.points[i-1][:3]]
    g.points = [(t, x, w, show or turn is not None and t == e.t(turn)) for t, x, w, show in pts]
    way = path(g)
    way[-1] = (*way[-1][:3], True)
    gold = not head or e.note(m, key).kind == 'CHR'
    if head: e.cut(m, key)
    e.clear(g.last/384, g.last/384+.003, ('FLK',))
    arm = Long('SLD', way, ex=gold, air=air)
    e.c.longs.append(arm)
    return arm


# 0-4: the scroll runs at 10000x, so each short guide on the
# held full-width strip is a beam that flashes for as long as
# it lasts. Draw the two edges of every beam on the strip.
beams = {(g.tick, g.last, g.points[0][1]) for g in e.source.longs
         if g.kind == 'GUIDE' and g.tick < e.t(4) and g.points[0][2] < 3}
for a, b, x in sorted(beams):
    for side in (.2, 2.5):
        e.draw((a/384, x+side), (b/384, x+side), color='BLK')

# A tap or a tail with a trace six ticks on is a quick swipe:
# it goes the way of its guide, gold traces too.
for g in e.source.longs:
    if g.kind != 'GUIDE' or g.last-g.tick > 12: continue
    way = g.points[-1][1]+g.points[-1][2]/2-g.points[0][1]-g.points[0][2]/2
    for n in e.c.notes:
        x, w = g.at(n.tick)
        if g.tick < n.tick <= g.last and n.kind in ('FLK', 'CHR') and abs(x+w/2-n.cell-n.width/2) < 1.5:
            n.kind, n.flick = 'FLK', 'R' if way > 0 else 'L'
# Off a tail only the keys beside it are swiped.
for m, x, y, w in ((28.5, 4, 3, 2), (29.5, 12, 11, 2), (31.5, 12, 11, 2), (32.5, 4, 3, 2),
                   (40.5, 12, 11, 2), (41.5, 4, 3, 2), (58.5, 12, 11, 2), (60.5, 5, 4, 3),
                   (61.5, 12, 11, 2), (69.5, 4, 3, 2), (70.5, 12, 11, 2),
                   (27.75, 4, 2, 2), (27.75, 11, 12, 2), (47.75, 12, 9, 3)):
    e.place(m+1/64, x, y, w)
e.place(47.78125, 8, 7, 5)

# 15 and 23: from the wide tip both hands brush outwards, two
# traces a side. At 23.75 the right one lands on a new head.
e.c.crushes = [p for p in e.c.crushes if not (e.t(15.6) < p.tick < e.t(15.76) or e.t(23.6) < p.tick < e.t(23.76))]
for m in (15.6875, 23.6875):
    e.clear(m, m+.003)
    e.add('FLK', m, 3, 2, flick='L')
    e.add('FLK', m, 11, 2, flick='R')
e.long(23.75, 12).ex = True

# 17: in from the edge and back along the arc in one stroke,
# then the other hand to its edge, where it stays.
e.clear(17.51, 18.01, keys=(0, 11))
e.add('CHR', 17.75, 4, 5)
follow(17.5, 13, 'AUR', turn=17.625)
e.c.longs = [l for l in e.c.longs if l.tick != e.t(17.875)]
e.cut(17.75, 5)
e.cut(17.75, 12)
e.slide((17.75, 4, 5), (17.8125, 2, 5, False), (17.875, 0, 4), (18, 0, 4), ex=True)

# 25 and 49: the tap runs over the partner's strip and lifts
# at the far end. 53: the same out of the strip itself, on a
# soft trace; the strip turns to the other side.
follow(25.5, 4, 'AIR')
follow(49, 12, 'AIR')
follow(53, 8, 'AIR', head=False)
e.c.crushes = [p for p in e.c.crushes if not e.t(53) <= p.tick < e.t(53.5)]
e.clear(54, 54.003, ('FLK',))
e.long(54, 10, end=True).air = 'AIR'

# 28-33, 41, 58-62 and 70: while one hand slides into the
# middle the other crosses the whole field and flicks out.
for m, key, air in ((28, 2, 'AUR'), (29, 14, 'AUL'), (31, 14, 'AUL'), (32, 2, 'AUR'), (33, 14, 'AUR'),
                    (41, 2, 'AUR'), (58, 14, 'AUL'), (60, 2, 'AUR'), (61, 14, 'AUL'), (62, 2, 'AUL'),
                    (70, 13, 'AUL')):
    follow(m+.625, key, air)

# 34: the right finishes beside the left. Keep the second
# slide's own critical attack so the hands change at the corner.
e.long(34.625, 4).ex = True

# 37, 38 and 46-47: a flick on the tail is the lift of that
# tail, to the side it points to.
for m, x, air in ((37.75, 8, 'AUR'), (38.75, 8, 'AUL'), (46, 2, 'AUL'), (46.5, 13, 'AUR'),
                  (47, 2, 'AUL'), (47.25, 13, 'AUR'), (47.5, 2, 'AUL')):
    e.clear(m, m+.003, ('FLK',))
for m, x, air in ((37.5, 13, 'AUR'), (38.5, 1, 'AUL'), (45.875, 13, 'AUL'), (46.375, 1, 'AUR'),
                  (46.875, 13, 'AUL'), (47.125, 1, 'AUR'), (47.375, 13, 'AUL')):
    e.long(m, x).air = air

# 43 and 72-74: gold pairs. One hand is flicked up and stays
# up for the beat, the other follows the two gold traces. The
# next pair swaps them.
for m in (43, 43.25, 43.5, 72, 72.25, 72.5, 73, 73.25, 73.5, 74, 74.25, 74.5):
    mid, tip = (next(n for n in e.c.notes if n.tick == e.t(t)) for t in (m+1/16, m+1/8))
    head = next(n for n in e.c.notes if n.tick == e.t(m) and not n.air)
    for n in (head, mid, tip): e.c.notes.remove(n)
    e.slide(*((n.tick/384, n.cell, n.width) for n in (head, mid, tip)), ex=True)
# 74.75: both arms open from one gold tap, half of it each.
e.cut(74.75, 7)
for arm in e.c.longs:
    if arm.tick == e.t(74.75):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True
for m, x, y in ((43, 13, 13), (43.25, 1, 2), (43.5, 13, 9), (72, 1, 1), (72.25, 13, 13),
                (73, 13, 13), (73.25, 1, 2), (74, 1, 1), (74.25, 13, 13), (74.5, 2, 6)):
    e.line(m, x, m+.25, y)

# 56: the trembling hold is never let go of: the last holds
# are the same strip, their traces its steps.
e.clear(56.3, 56.45, ('FLK',))
arm = e.long(55, 7)
e.c.longs = [l for l in e.c.longs if not e.t(56) < l.tick < e.t(56.75)]
arm.points = [p for p in arm.points if p[0] < e.t(56)]
for g in e.source.longs:
    if e.t(56) <= g.tick < e.t(56.75) and g.kind == 'HLD':
        x, w = span(*g.points[0][1:3])
        arm.points += [(g.tick, x, w, True), (g.last-2, x, w, False)]
arm.points[-1] = (e.t(56.75), 0, 16, True)

# 65-67: one hand shakes in the middle, the other sweeps over
# it to the far edge and back, and flicks out. The traces are
# the sweep's: the strip below keeps its own shape.
for m, key, air in ((65, 13, 'AUR'), (66, 2, 'AUL'), (67, 13, 'AUR')):
    e.clear(m+.51, m+.76)
    arm = e.long(m+.375, 13 if m == 66 else 2)
    g = next(g for g in e.source.longs if g.kind != 'GUIDE' and g.tick == arm.tick)
    arm.points = path(g)
    follow(m+.5, key, air, turn=m+.625)

# 76: the scroll stands still from 75 and shows the word that
# waits behind it, fourteen source ticks at 32x. That is three
# ticks here: give each source tick one of ours, just before
# the scroll goes on, and spread the same way over them.
last = round((76.5*1920+14)/5)
first = last-14
left = sum(min(t+d, last)-max(t, first) for t, d, v in e.c.sfl if t < last and t+d > first)
far = sum((min(t+d, last)-max(t, first))*v for t, d, v in e.c.sfl if t < last and t+d > first)
assert left == 14
e.c.sfl = [(t, min(t+d, first)-t, v) for t, d, v in e.c.sfl if t < first]+[
    (first, 14, round(far/14, 6))]+[s for s in e.c.sfl if s[0] >= last]
for line in (((10, 0), (12, 5.6), (9, 4.5)), ((13, 1.5), (8, 1.5), (7, 2.6), (7, 5)),        # SE
             ((12, 7.2), (11, 9.6)), ((7, 8.5), (10, 10), (13, 11.5)),                       # N
             ((0, .5), (4, 1.5)), ((0, 4.5), (5, 3.5)), ((4, 5.5), (5, 4.2), (6, 5.5), (5, 6.8), (4, 5.5)),  # PA
             ((2, 7.5), (6, 11.5)), ((0, 9.5), (3, 9.5))):                                   # I
    e.draw(*(((first+y)/384, x*4/3) for y, x in line), color='YEL')

# 7: sustain the central slide release over the rest and land on the
# tap.
e.line(7.75, 4, 8, 8)
# 17: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(17.75, 11, 18, 11)
# 25: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(25.6875, 11, 26, 12)
# 30: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(30.75, 0, 31, 0)
# 48 and 49: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((48.5, 13, 11), (49.5, 3, 3)):
    e.line(m, x, m+0.5, y)
save(e, 731, 29)
