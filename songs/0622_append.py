"""超ナイト・オブ・ナイツ APPEND"""
from song import *
e = start()
T = e.t

# 9-11: two critical slides at the edges that grow over the whole field (the outline of a picture), two
# more from the middle at 10, taps on top and all four flick up at 11. Kept: a hand flat on each half
# holds the slides there (from 10.6 any touch is on all four) and strikes the taps with its free fingers,
# the heads at 10 with its thumb. check.py counts 3 hands at 10.6-10.9; they are two.

# 22-22.5: a slide a hand that shakes its inner edge every 6 ticks (an effect): two holds.
e.drop(22, 9); e.hold(22, 22.25, 9, 7, air='AIR')
e.drop(22.25, 0); e.hold(22.25, 22.5, 0, 7)
# 22.625-22.75: four taps on the same keys 1/32 apart: the two halves of it by turns, a hand each.
for i, m in enumerate((22.625, 22.6667, 22.7083, 22.75)): e.place(m, 6, 4 if i % 2 == 0 else 8, 4)
# 23.75, 24.75: the same hand flicks up again 0.16 s later (23.875, 24.875): only the last is an AIR.
e.air(23.75, 9, ''); e.air(24.75, 0, '')

# 33.875: a slide whose left edge shakes 4 keys every 6 ticks: a hold.
e.drop(33.875, 12); e.hold(33.875, 34.125, 11, 5)

# 42.78-43: the right hand leaves its hold and sweeps 8 critical traces to the left edge, 0.04 s
# apart: one sweep, all FLK (draft wrote the two-key ones TAP). The left hand, up at 42.75, takes the
# last ones and the slide from 8-16 at 43 runs into it while the right hand strikes the head at 43.25.
for m, key in ((42.78125, 11), (42.875, 7), (42.96875, 3)): e.kind(m, key, 'FLK')
for n in e.c.notes:
    if n.kind == 'FLK' and T(42.78) <= n.tick <= T(43): n.flick = 'L'

# 43.25-47, 44-46: a slide 8 keys wide in the middle with beats on both sides: a hand covers a half,
# its thumb on the slide, its outer fingers on the beats (charting.md 7). check.py's 3 hands at 44.5,
# 45 and 46.25 are these two.

# 51-57: the time stop. Knives (holds of 2 ticks nobody judges) appear one by one on the held slide
# while the field stands still, and fly at 52.5, 54.5 and 56.5. draft drops them as flashes; they are
# a picture on a held note: black strokes, each where its knife was.
for l in load_pjsk(sys.argv[1]).longs:
    if T(51) < l.tick < T(57) and l.last - l.tick < 20:
        t, cell, w = l.points[0][:3]
        e.draw((t / 384, cell + .15), (t / 384, cell + w - .15), color='BLK')

# 59.875: a critical tap on two slides on the same keys, which part to the edges: the tap is their
# two heads, a half each; each keeps to its side of the middle.
e.cut(59.875, 8)
for l in [l for l in e.c.longs if l.tick == T(59.875)]:
    left = l.points[-1][1] < 8
    l.points = [(t, c, min(c + w, 8) - c, s) if left else (t, max(c, 8), c + w - max(c, 8), s) for t, c, w, s in l.points]
    l.ex = True

# 69-69.5: two slides that shake over half the field every 4 ticks (an effect), each ending in a
# flick off its own side: straight, each on its side (compare.py: PJSK's shake leaves that line 42% of
# the time, which is the effect taken out).
e.drop(69, 3); e.slide((69, 3, 4), (69.25, 0, 7), air='AUL')
e.drop(69.25, 9); e.slide((69.25, 9, 4), (69.5, 9, 7), air='AUR')
# 69.5, 69.625: a tap and two critical traces 0.016 s after it, one swipe: the second as a FLK
# (draft wrote the first one pointing the wrong way); the swipe at 69.625 goes to the left.
e.cut(69.515625, 4); e.cut(69.640625, 10)
e.note(69.65625, 8, ('FLK',)).flick = 'L'
# 69.875-70.125: two slides at the edges whose inner edges shake: holds.
for key, cell in ((1, 0), (13, 12)): e.drop(69.875, key); e.hold(69.875, 70.125, cell, 4)
# 70.5-70.75: two slides from the edges that cross every 2 ticks on the way to the middle, where
# one flicks right and a critical trace flicks left: a hand each, they meet in the middle and go up
# outwards. The trace is that flick (a FLK on the slide ends would have to be rubbed while lifting).
for key in (1, 13): e.drop(70.5, key)
e.slide((70.5, 0, 4), (70.75, 4, 4), air='AUL'); e.slide((70.5, 12, 4), (70.75, 8, 4), air='AUR')
e.cut(70.75, 8)

# 78.5-78.75: the hands hold the edges and a disc of critical traces 1/64 apart fills the middle
# (a picture; draft made 8 FLKs of it, half of them dropped). The thumbs hold it: a wide hold, the
# disc drawn on it. 78.75: a full-width critical trace flicks up off it all, which draft lost (as a
# FLK after the others): AIRs on the three ends.
e.clear(78.51, 78.74, ('FLK',)); e.cut(78.5, 8)
e.hold(78.5, 78.75, 6, 4, ex=True, air='AIR')
for key in (1, 14): e.long(78.75, key, end=True).air = 'AIR'
write(e, 78.5156, 78.7344 - 78.5156, [arc(8, .5, 5.2, .5, 0, 2, 24)])

# 90.5: a slide that shakes a key every 6 ticks: a hold.
e.drop(90.5, 13); e.hold(90.5, 91, 12, 4)

# 97-99: two slides cross from edge to edge and come back to the middle with two more. Kept: at the
# crossing they lie over each other, and each hand takes the one on its side (any touch holds one).
# 99: the critical trace on the ends of the four is their end, not a key to strike.
e.cut(99, 8)

# Everywhere: a tap or a head struck on keys a long note holds still (10.9, 12.75, 25.4-25.75, 43.5-46.9):
# guard() only sees the slides that move. ExTAPs.
for x in e.c.notes + e.c.longs:
    long = isinstance(x, Long)
    if long and x.ex or not long and x.kind != 'TAP': continue
    t, cell, w = x.points[0][:3] if long else (x.tick, x.cell, x.width)
    for l in e.c.longs:
        if l is x or not l.tick + 2 < t < l.last - 2: continue
        a, v = l.at(t)
        if min(a + v, cell + w) - max(a, cell) > 0.3:
            if long: x.ex = True
            else: x.kind = 'CHR'
            break
save(e, 622, 36)
