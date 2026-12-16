"""超ナイト・オブ・ナイツ APPEND"""
from song import *
e = start()
T = e.t

# 9-11: two critical slides at the edges that grow over the whole field (the outline of a picture), two
# more from the middle at 10, taps on top and all four flick up at 11. Kept: a hand flat on each half
# holds the slides there (from 10.6 any touch is on all four) and strikes the taps with its free fingers,
# the heads at 10 with its thumb. check.py counts 3 hands at 10.6-10.9; they are two.

# 22-22.5, 33.875, 69-69.5, 69.875-70.125, 70.5-70.75, 90.5: slides that shake, or cross every 2 ticks:
# effects, kept as PJSK draws them.
# 22.625-22.75: four taps on the same keys 1/32 apart: the two halves of it by turns, a hand each.
for i, m in enumerate((22.625, 22.6667, 22.7083, 22.75)): e.place(m, 6, 4 if i % 2 == 0 else 8, 4)
# 23.75, 24.75: the same hand flicks up again 0.16 s later (23.875, 24.875): only the last is an AIR.
e.air(23.75, 9, ''); e.air(24.75, 0, '')

# 42.78-43: the right hand leaves its hold and sweeps 8 critical traces to the left edge, 0.04 s
# apart: one sweep, dense, so one SLIDE through them (draft wrote the two-key ones TAP, so not its own).
# The slide from 8-16 at 43 runs into its end while the right hand strikes the head at 43.25.
run = sorted((n for n in e.c.notes if T(42.78) <= n.tick <= T(43) and n.cell + n.width <= 13 and n.width <= 4), key=lambda n: n.tick)
e.c.notes = [n for n in e.c.notes if not any(n is x for x in run)]
e.slide(*((n.tick / 384, n.cell, n.width, n is run[0] or n is run[-1]) for n in run))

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

# 69.5, 69.625: a tap and two critical traces 0.016 s after it, one swipe: the second as a FLK
# (draft wrote the first one pointing the wrong way); the swipe at 69.625 goes to the left.
e.cut(69.515625, 4); e.cut(69.640625, 10)
e.note(69.65625, 8, ('FLK',)).flick = 'L'
# 70.75: the two meet in the middle and go up outwards; the critical trace there is that flick.
for l in [l for l in e.c.longs if l.tick == T(70.5)]: l.air = 'AUL' if l.points[-1][1] + l.points[-1][2] / 2 < 8 else 'AUR'
e.cut(70.75, 8)

# 78.5-78.75: the hands hold the edges and a disc of critical traces 1/64 apart fills the middle
# (a picture; draft made 8 FLKs of it, half of them dropped). The thumbs hold it: a wide hold, the
# disc drawn on it. 78.75: a full-width critical trace flicks up off it all, which draft lost (as a
# FLK after the others): AIRs on the three ends.
e.clear(78.51, 78.74, ('FLK',)); e.drop(78.5, 8)   # (a SLIDE through the disc in the draft)
e.hold(78.5, 78.75, 6, 4, ex=True, air='AIR')
for key in (1, 14): e.long(78.75, key, end=True).air = 'AIR'
write(e, 78.5156, 78.7344 - 78.5156, [arc(8, .5, 5.2, .5, 0, 2, 24)])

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
