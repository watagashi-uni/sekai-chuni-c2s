"""Beyond the way APPEND"""
from song import *
e = start()
def flick(way, *at):
    """FLKs that point the way the hand moves (the draft points them to their side of the field)."""
    for m, key in at: e.note(m, key, ('FLK',)).flick = way
def swept(*at):
    """Long-note heads a swipe reaches 0.015-0.06 s before them: ExTAP, so its touch is no early hit."""
    for m, key in at: e.long(m, key).ex = True
# 2.94, 6.94: a tap with a guide two traces long to its left: a swipe left.
flick('L', (2.9688, 11), (3, 9), (6.9688, 7))
# 4.25-4.78: a tap, a trace a lane on and a slide head 1/64 later, each further right: swipes right into
# the slides.
flick('R', (4.5156, 5), (4.7656, 3))
swept((4.28125, 11), (4.53125, 8), (4.78125, 5))
# 8-8.5: each hand in turn strikes a critical tap at its edge, swipes in to a short hold in the middle
# and flicks up at its end, as the other hand strikes at the other edge. The draft takes the holds,
# all in the middle, for one hand's and keeps only the last AIR (0.24 s apart); each hand flicks up
# every 0.48 s: all four ends lift.
flick('L', (8.0156, 8), (8.2656, 8), (8.5156, 8))
flick('R', (8.1406, 3), (8.3906, 3))
swept(*((8.03125 + k / 8, 6) for k in range(5)))
for m in (8.125, 8.25, 8.375): e.long(m, 6, end=True).air = 'AIR'
# 16-17: one hand zigzags across the field: a tap at an edge, two traces and a slide head 1/128
# apart, a slide to the other edge and back the same way, three times a half bar. FLKs point the way
# it goes; the heads it swipes onto are ExTAP.
flick('L', (16.0156, 5), (16.2422, 8), (16.25, 5), (16.6172, 8), (16.625, 5))
flick('R', (16.1172, 3), (16.7422, 3))
swept((16.0234, 3), (16.1328, 8), (16.2578, 3), (16.5234, 8), (16.6328, 3), (16.7578, 8))
# 24.5-24.75: a slide's end in the middle flicked right, a tap there flicked left, then right, each
# with traces swiping out to that side: the right hand, the left, the right. The draft keeps only the
# last AIR (the three in the middle look like one hand's); each hand's are 0.48 s apart.
e.long(24.5, 7, end=True).air = 'AUR'
e.air(24.625, 7, 'AUL')
# 25.7, 27.7, 29.7: a tap swiping on into a slide.
swept((25.7188, 9), (27.7188, 0), (29.7188, 9))
# 26, 28, 30: the hands strike at the edges in turn and swipe in to the middle slide: FLKs point
# inwards; the slide heads they reach are ExTAP. 26.69, 28.69, 30.69: both hands swipe on into the
# next slides.
for m in (26, 28, 30):
    first, second = (3, 8) if m != 28 else (8, 3)   # 28 starts on the right
    flick('R' if first == 3 else 'L', (m + .0156, first), (m + .2656, first), (m + .5156, first))
    flick('R' if second == 3 else 'L', (m + .1406, second), (m + .3906, second))
    swept((m + .0312, 5), (m + .5312, 5))
swept((26.7188, 1), (26.7188, 7), (28.7188, 5), (28.7188, 9), (30.7188, 1))
# 26.703 and 28.703: one hand stays on the inside strip up to
# the next curve, carrying the gold trace. The other still swipes.
e.cut(26.703125, 10)
e.cut(28.703125, 4)
# 43.5: two slides end and swipe on, the right one leftwards, into two short holds.
flick('L', (43.5156, 8))
swept((43.5312, 0), (43.5312, 5))
# m48: four fingers already hold the four trace starts
# staggered across the speed jump. Carry each one into its
# own curve, preserving the three lifts and the silent end.
for i, m in enumerate((48.3125, 48.25, 48.125, 48)):
    key = 4*i+1
    l = e.long(m, key)
    r = e.long(48.5+i/64, key)
    l.kind, l.air = 'SLD', r.air
    l.points[1:] = r.points
    e.c.longs.remove(r)
# 53: both slides meet in the middle and burst out to the edges 1/128 later over traces onto two
# crossing slides: the hands stay on the floor, so the critical one's up-flick there is no AIR.
# 53.375-53.5: the hands come back across over the traces to the next slides.
for l in e.c.longs:
    if l.last == e.t(53) and l.air: l.air = ''
swept((53.0156, 0), (53.0156, 11), (53.5, 3), (53.5, 8))
flick('R', (53.4062, 0), (53.4375, 1))
flick('L', (53.4062, 11), (53.4375, 9), (53.4688, 4))
# 9-13, 33-37: a hand taps an edge key over the wide zigzag slide the other holds; 51.25: the
# critical key over the slide's turn: PJSK's own (check.py's notes on long notes).
# 22.875-24: the same hand flicks again 0.24 s later: the draft keeps the later AIR of each pair.
# 52.5-52.875: up-flicked traces beside two held slides: FLKs (draft), both hands hold.

# 10: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(10.75, 11, 10.9375, 8)
# 12: carry the right flick straight up to the next tap.
e.line(12.75, 11, 13, 11)
# 40: bring both hands in from the outer flicks to the narrower chord.
e.line(40.5, 0, 40.875, 4)
e.line(40.5, 8, 40.875, 8)

# 52.5-53: the arcs close together. Cover both in the
# middle while the free hand takes each outer up, right,
# left, right. Both hands are down again for the next fork.
for m, x in ((52.5, 9), (52.6875, 0), (52.875, 9)):
    e.kind(m, x, 'CHR')
    e.air(m, x)

# 49.25 and 49.75: each edge hit moves to the middle, pauses, and
# goes back out and in. Carry the short holds through the trace
# heads. Do not take away the opposite hand’s two real taps.
for m, edge, mid in ((49.25, 11, 8), (49.75, 0, 3)):
    e.lead_in(m, edge, 6, 5)
    for dt, x, y in ((.125, 5, edge), (.25, edge, 5)):
        e.carry(m+dt-3/384, x, (m+dt, mid, 5), (m+dt+3/384, y, 6 if y == 5 else 5))
save(e, 398, 29)
