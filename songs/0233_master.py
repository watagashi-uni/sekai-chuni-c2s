"""コスモスパイス MASTER"""
from song import *
e = start()
# m9.625. The two full-width swipes can alternate hands.
# Right takes the first, left takes the answer 182 ms later.
e.air(9.625, 12, 'AUR')

# m40.375. The three stars are separate pairs, lifting only
# on the last. At 64.9375 the moving boundaries themselves
# draw the stars. Keep both outlines without extra hits.
# m72.375. Preserve all 112 source points as the pulse
# accelerates and then slows again before the up.
save(e, 233, 31)
