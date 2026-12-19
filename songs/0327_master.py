"""SnowMix♪ MASTER"""
from song import *

e = start()
# m51/59: the sixteenths end on the right/left respectively.
# Start the two full-width ups with the free hand and alternate.
# m83/91: repeat with the original outward directions.
for m, air in ((51, 'AIR'), (59, 'AIR'), (83, 'AUL'), (91, 'AUR')):
    e.air(m + .5, 8, air)
# m81.5: here both beats are doubles, just 162 ms apart.
# Keep the first pair on the ground and lift on the second.
save(e, 327, 30)
