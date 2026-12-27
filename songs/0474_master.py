"""キラー MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m3.125: sweep in from the right edge, moving left on both traces.
for m, x in ((3 + 4/24, 11), (3 + 5/24, 8)):
    e.note(m, x).flick = 'L'

# m26-29: all four gold hits lie across the deliberately shaking
# strips in PJSK. Keep the full width and every four-tick reversal.

# m55, 57, 63 and 65: plain taps walk one lane every 77 ms.
# Follow all six traces on the ground, crossing the other hand
# in the last pair. Lift outwards on the real side flicks at the
# ends, together with the up releases on the other side.
e.c.lines.clear()
for m in (55.5, 57.5, 63.5, 65.5):
    a, b = e.t(m), e.t(m + .375)
    run = [n for n in source.notes if a <= n.tick <= b]
    e.clear(m, m + .38)
    pts = [(n.tick/384, *span(n.cell, n.width), n.tick in (a, b)) for n in run]
    e.slide(*pts, air='AU' + run[-1].flick)

# 1: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(1.75, 0, 2, 0)
e.line(1.75, 8, 2)
# 6: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(6, 11, 6.25, 8)
# 20: keep both hands up from the flicks to the next pair of hits.
e.line(20.75, 3, 21, 0)
e.line(20.75, 8, 21, 8)
# 45: sustain the central slide release over the rest and land on the
# tap.
e.line(45.75, 4, 46, 7)
# 68 and 69: carry the left-hand flicks to the next hits while the
# right hand takes the long notes.
for m in (68, 69):
    e.line(m, 0, m+0.25, 0)
save(e, 474, 31)
