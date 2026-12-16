"""NEO APPEND"""
from song import *
e = start()
# 20.5: a second long note struck on the keys of the one held: that one lets go a moment before
l = e.long(20.25, 8); l.points[-1] = (e.t(20.4375), *l.points[-1][1:])
# 53.75, 55.75: long notes whose edges twitch twelve times: an effect, kept as PJSK draws it.
save(e, 366, 32)
