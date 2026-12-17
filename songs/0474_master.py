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
save(e, 474, 31)
