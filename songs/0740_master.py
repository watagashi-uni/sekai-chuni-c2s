"""羽歌 MASTER"""
from song import *
e = start()
# m69.25: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m44: the repeated up traces follow the flicks within 12 ticks.
# m60: both tails already lift through the full-width up trace.
e.cut(60 + 196/384, 8)
save(e, 740, 28)
