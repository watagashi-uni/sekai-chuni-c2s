"""エメラルド APPEND"""
from song import *
from draft import span, trail
e = start()
pjsk = load_pjsk(sys.argv[1])
T = e.t
# 0.4375: a guide that only carries the hand on from a slide's end to the traces it flicks over: a line
# behind a note, not drawn.
e.c.crushes = [z for z in e.c.crushes if not e.t(0.43) <= z.tick < e.t(0.45)]
# 1.25, 2.25 and on: taps over the short holds of the other hand, and 2.875 three notes over the whole
# field (0-3, 4-12, 13-16): PJSK's own; two hands, each palm on an outer note and half the middle one.
# 21.5-22: the left hand slides right onto 12-16 while the right one, just up from 9-16, takes the slide
# that starts at 0-8 and carries it back right to its flick at 22: the hands cross, as in PJSK (hands.py
# found only a tight leap at 22 in the draft). Kept; for the playtester.
# 24.86-25.5: three critical traces, the middle one the head of a slide that opens into a funnel while the
# scroll leaps (10000x, from 24.89 to 25.5). The slide has no head in PJSK and the hand comes onto it in
# the same sweep: an ExTAP head. The full-width critical trace on its unjudged end at 25.5 is that end,
# not a CHR to strike. (The rungs PJSK draws inside the funnel go by in the leap; not drawn.)
e.long(24.875, 8).ex = True
e.cut(25.5, 8)
# 26-27.25: a slide swinging over the whole field with the other hand's wide critical taps on it: PJSK's
# own (check.py's notes on a long note).
# 27.25-31.5: the edge slide jumps from side to side, the middle one swells and shakes: an effect, kept as
# PJSK draws it. 28, 28.5, 29: a short hold ends, unjudged, under a critical trace flicked up. Both hands
# hold the jumping slides then (the hold's hand keeps the edge one), so the hand cannot go up: no AIR
# (as held_down()), and no FLK on the tail either. 29.25: the critical trace on the middle slide's
# unjudged end is that end, not a TAP.
for m, key in ((28, 4), (28.5, 10), (29, 4)): e.cut(m, key)
e.cut(29.25, 7)
# 31.86-31.89: three critical traces flicked right one after another, 1/64 apart, over the long note the
# other hand holds (a hold that turns into a slide, kept as one): one swipe to the right, from the end of
# the slide that came over from the right. The draft lifted the hand into an AIR line at the middle one,
# off a guide; but the hand is still sweeping along the floor 0.016 s later. A FLK as the others.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != T(31.875)]
e.kind(31.875, 8, 'FLK'); e.note(31.875, 8, ('FLK',)).flick = 'R'
# Those four guides fan out from it to the edges: a splash over the held note, drawn as yellow trails
# along the middle of each, as PJSK draws them.
fan = [g for g in pjsk.longs if g.kind == 'GUIDE' and T(31.87) <= g.tick <= T(31.88)]
assert len(fan) == 4
for g in fan:
    ts = [g.tick + (g.last - g.tick) * k // 8 for k in range(9)]
    e.draw(*((t / 384, g.at(t)[0] + g.at(t)[1] / 2) for t in ts), color='YEL')
# 32.25-32.75: a critical slide inside the held one, drawn as black trails on it (draft).
# 36: both hands flick the full-width critical taps left as a slide with no head in PJSK begins under them
# and swings left: one hand has to stay on it. The left one (the slide comes its way): no AIR there; the
# right one goes up. The slide's head is struck with the taps: an ExTAP.
e.air(36, 1, '')
e.long(36, 10).ex = True
# 38.25, 38.75: critical traces on the unjudged ends of a slide and a hold: those ends, not CHRs.
e.cut(38.25, 13); e.cut(38.75, 9)
# 38.375: a tap and four traces 1/64 apart sweep from the right edge to the left one, over the critical
# hold of the other hand. The draft made the two traces over the hold its steps (stairs() takes steps of
# 9 ticks and more). Put all four on the swiping hand, leaving the HOLD plain.
e.drop(38.25, 9)
e.hold(38.25, 38.75, 8, 4, ex=True)
run = [n for n in pjsk.notes if T(38.375) <= n.tick <= T(38.4375) and n.cell + n.width > 4]
assert len(run) == 5 and e.clear(38.37, 38.44) == 3
e.add('TAP', 38.375, 12, 4)
for n in run[1:]: e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='L')
# 39.375: three long notes end and traces flicked right go on from the hold at 0-4 to 12-16 in 1/48s:
# the draft's SLIDE through them. Its head is the end of that hold (the finger stays down): one slide
# from the hold's head.
sweep = e.long(39.375, 1); e.drop(39.25, 1)
sweep.points = [(T(39.25), 0, 4, True)] + sweep.points
# 46.4, 47.4: a tap and traces moving right (46) and left (47) onto the other hand's slide: the FLKs go
# the way the hand moves.
for m in (46.4062, 46.4375): e.note(m, 5, ('FLK',)).flick = 'R'
for m in (47.4062, 47.4375): e.note(m, 10, ('FLK',)).flick = 'L'
# 50.6-51: notes in the middle between two slides at the edges: each thumb strikes its side (PJSK's).
# 52: two full-width slides and a critical one with no heads in PJSK begin under the taps there (the
# draft gives them heads): ExTAPs, struck with the taps.
for l in e.c.longs:
    if l.tick == T(52) and l.kind == 'SLD': l.ex = True
# 54.5 and 55.5: six narrow traces run straight across the tip
# of the held strip. Keep the two swipes on the free hand.
e.swipe(54.5 - 9/384, 4, 'R')
e.swipe(55.5 - 9/384, 12, 'L')
# 58, 58.375: stars drawn on the holds (draft).
# 59.04-59.19: after both hands fling up at 59, critical long notes nobody judges burst over the field
# (with shards of guides): the draft made two SLIDEs with heads of them, to strike 0.08 s after the AIRs.
# Drawn as yellow trails instead.
e.c.longs = [l for l in e.c.longs if not T(59.04) <= l.tick <= T(59.13)]
for l in pjsk.longs:
    if l.kind != 'GUIDE' and T(59.04) <= l.tick <= T(59.13): e.c.crushes += trail(l, color='YEL')
# 69-70: a quaver drawn by a guide while the scroll slows: trails (draft).
save(e, 730, 30)
