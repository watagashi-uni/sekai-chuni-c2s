"""NEO APPEND"""
from song import *
e = start()
# 20.5: a second long note struck on the keys of the one held: that one lets go a moment before
l = e.long(20.25, 8); l.points[-1] = (e.t(20.4375), *l.points[-1][1:])
# 53.75, 55.75: long notes whose edges twitch twelve times, an effect: plain HOLDs
for m, key in ((53.75, 5), (55.75, 9)): l = e.long(m, key); l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
# 71.375: rounding laid it over the slide beside it by a key
l = e.long(71.375, 11); l.points = [(t, 10, 3, True) for t, *_ in l.points]
save(e, 366, 32)
