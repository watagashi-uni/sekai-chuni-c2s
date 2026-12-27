"""酔いどれ知らず APPEND"""
from song import *
e = start()
# 12.75, 13.75, 16.75, 17.75, 41.25, 42.25, 45.25, 46.25: a key over the middle while one hand holds a
# slide on its own half: PJSK's own (check.py's notes on long notes). The holding hand reaches it, or the
# other hand takes it (41-42, 45-46: the free hand's flicks up, 0.26 s apart).
# m18 and 47: both 1000x pulses have trace heads on a full
# strip already held. Carry the first hold through the last
# release. Show the two gold flashes as unjudged lines.
for m in (18.75, 47.25):
    first = e.long(m+95/384, 8, end=True)
    pulse = e.long(m, 8)
    last = e.long(m+.25, 8)
    first.points[-1] = last.points[-1]
    for part in (pulse, last):
        e.draw((part.tick/384, .5), (part.tick/384, 15.5), color='BLK')
        e.c.longs.remove(part)
# 21, 25, 49.5, 53.5: holds whose ends flick outwards, guides to the four keys of the next beat: AIR
# lines, two from each hand's ends (draft), landing on the four keys.
# 22.4583-23, 26.4583-27, 50.9583-51.5, 54.9583-55.5: four slides start one after another beside the
# critical stair and all gather at the edge, fanning out at the very end: one hand holds the edge where
# they gather, the other strikes each head with the critical key beside it. As PJSK draws them.
# 51.625-51.708, 55.625-55.708: a slide that dips to the other half and back in 1/12: an effect, kept; the
# two hands resting on either half cover it.
# 57.7083-58.125, 59.7083-60: a critical trace pair in the middle a 1/24 before each side key: short
# ExTAP HOLDs (draft); the guides from the side keys to them only lead the hand: not drawn (draft).

# 57 and 59: alternate the flicks over the rests, starting on the left.
for m, x in ((57.5, 0), (59.5, 12)):
    e.line(m, x, m+0.125, x)
save(e, 441, 29)
