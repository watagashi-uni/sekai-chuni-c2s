"""NEO APPEND"""
from song import *
e = start()
# 20.5: a second long note struck on the keys of the one held: that one lets go a moment before
l = e.long(20.25, 8); l.points[-1] = (e.t(20.4375), *l.points[-1][1:])
# 20.4375: the trace reaches two keys left of that shortened hold.
# Keep the outward flick off the keys still under the palm.
e.place(20.4375, 3, 3, 2)
# 53.75, 55.75: long notes whose edges twitch twelve times: an effect, kept as PJSK draws it.
# 25.15625: follow the widening traces through the final left
# flick in one motion while the other hand still holds the right.
e.swipe(25 + 5/32, 9, 'L')
save(e, 366, 32)
