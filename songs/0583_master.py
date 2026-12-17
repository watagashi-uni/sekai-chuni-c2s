"""アクセラレイト MASTER"""
from song import *
e = start()
# m8 and 50.5: one gold tap opens into two headless curves.
# Strike once on the gold starts, keeping their full width.
# m10.75: the inward side flicks travel along the two slides
# to the shared middle. Lift on their outward releases only.
for m, keys in ((8, (7,)), (10.75, (1, 12)), (50.5, (7,))):
    for x in keys:
        e.cut(m, x)
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.ex = True

# m26.875: the two-cell critical trace straddles the seam of
# the original strips. Leave it for a thumb, keeping both widths.

# m42: the 10000x jump brings a full-width trace head on
# the unjudged end of the same hold. Keep the hand down,
# mark the change of colour and lift only at m43.
e.drop(42, 7)
e.drop(42.5, 7)
e.hold(42, 43, 0, 16, air='AIR')
e.draw((42.5, .5), (42.5, 15.5), color='BLK')

# m44-56: the tiny guides are single swipes with a FLK at
# the tip. m57: keep the steps as the strip opens to full width.

# m67.5: the tight alternating traces reverse on every step
# without travelling. Keep the rub, lifting on the last full up.
e.kind(68, 7, 'CHR')
e.air(68, 7)
save(e, 583, 31)
