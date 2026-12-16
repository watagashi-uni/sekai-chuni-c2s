"""おぎゃりないざー APPEND"""
from song import *
e = start()


def straight(m, key, end=None, air=None):
    """A long note that shakes every few ticks, an effect: a HOLD on its head's keys (to `end`)."""
    l = e.long(m, key)
    l.kind, l.points = 'HLD', [l.points[0], (e.t(end) if end else l.last, *l.points[0][1:3], True)]
    if air is not None: l.air = air
    return l


# 1: each hand strikes a critical note at the edge and the head of the slide beside it at once, then
# follows the slide: it cannot lift, so the side flicks on the edge notes are ExTAPs alone (as at 3).
e.air(1, 1, ''); e.air(1, 14, '')
# 5, 33, 35, 37, 38: a critical note with a side flick that is the head of a slide without one. Drawn
# as both, it is a note struck on the slide's own head, and an AIR from a hand that holds on: the
# slide with an ExTAP head.
for m in (5, 33, 35, 37, 38):
    for l in [l for l in e.c.longs if l.tick == e.t(m)]:
        e.c.notes = [n for n in e.c.notes if not (n.tick == l.tick and (n.cell, n.width) == tuple(l.points[0][1:3]))]
        l.ex = True
# 8.25-9: four holds over the whole field that go on as slides shaking across half of it every 1/32.
# The draft cut them at 8.5 into four new heads; they are four HOLDs, two a hand, all lifted at 9.
for key in (1, 5, 9, 13): e.drop(8.25, key); e.drop(8.5, key)
for cell in (0, 4, 8, 12): e.hold(8.25, 9, cell, 4, air='AIR')
# Slides that shake a key or so every 1/64 to 1/32: an effect, plain HOLDs.
for m, keys in ((9.875, (1, 14)), (11.875, (1, 14)), (94, (1, 14)), (94.375, (1, 14)), (97.375, (1, 14)),
                (98, (1, 14)), (98.25, (6, 9)), (98.5, (3, 12)), (120, (6, 9))):
    for key in keys: straight(m, key)
# 45.25-45.5: the same at the edges, released into a critical trace over the whole field that flicks
# up: both hands lift off the HOLDs. A FLK there would be rubbed while letting go.
straight(45.25, 1, air='AUL'); straight(45.25, 14, air='AUR')
e.cut(45.5, 8)
# 49.5-50.25: shaking slides over each half, and a third over the middle half (4-12) at 50, on both of
# them. Straight, and as wide as they end: a hand holds each side, the one in the middle lies
# between them for the thumbs (an ExTAP: the hands are there), and all three lift together.
for m, key in ((49.5, 1), (49.75, 14), (50, 8)): e.drop(m, key)
e.hold(49.5, 50.25, 0, 6, air='AUL'); e.hold(49.75, 50.25, 10, 6, air='AUR'); e.hold(50, 50.25, 6, 4, ex=True, air='AIR')
# 56.5-57.25: the field in four critical notes that flick, a hand on each half. Thinning one hand's
# AIRs (0.25 s apart) left one of the two notes it strikes together with an AIR and not the other:
# both or neither. Left: 56.5, 56.875, 57.25; right: 56.75, 57.25.
for m, keys, air in ((56.5, (1, 5), 'AIR'), (56.5, (9, 13), ''), (56.875, (1, 5), 'AUL'), (57.125, (1, 5, 9, 13), '')):
    for key in keys: e.air(m, key, air)
# 73-73.5: a trace in the middle every 1/24 that never moves, a finger kept there, while critical
# notes fall to either side by turns. As 12 FLKs in one place it is a third hand rubbing; it is a
# HOLD between the two sides, held by the inner edge of a hand.
e.clear(73, 73.51, ('FLK',), keys=(6, 10))
e.hold(73, 73.5, 5, 6)
# 75-75.5: a note and two slides that start on it and shake ever wider out to each half: the slides
# from the note, widening straight.
for key in (6, 9): e.cut(75, key); e.drop(75, key)
e.slide((75, 5, 3), (75.1875, 5, 3, False), (75.5, 0, 8))
e.slide((75, 8, 3), (75.1875, 8, 3, False), (75.5, 8, 8))
# 87.625: the left hand lets go of two slides with a flick and strikes again with one 0.235 s later:
# the AIR is the last one's (thinning had left it on one of the two slides).
e.long(87.625, 1, end=True).air = ''
# 92, 100: a hold over the whole field with a picture of 0.06 s flashes on it, released with a flick
# up: a HOLD, both hands up.
for m in (92, 100):
    l = e.long(m, 8); l.kind, l.points, l.air = 'HLD', [l.points[0], l.points[-1]], 'AIR'
# 98.75-100: the two shaking slides at the edges go on under a run of 16 keys, 0.059 s apart, half of
# them 3 to 5 keys from what is held (MarbleBlue. 93): they are let go of when the run starts.
for key in (1, 14): straight(98.75, key, end=99)
# 109: a slide over the whole field shaking, that closes to the middle at the end
e.drop(109, 8); e.slide((109, 0, 16), (109.3125, 0, 16, False), (109.5, 7, 3))
# 111.5: the middle one shaking between the critical notes at the sides, released with a flick up
straight(111.5, 8, air='AIR')
save(e, 486, 37)
