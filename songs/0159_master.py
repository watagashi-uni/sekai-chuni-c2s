"""STAGE OF SEKAI MASTER"""
from song import *

e = start()
# m14-15 and the mirror at m81-82: the outside taps in each
# of the first two pairs stay put. In each of the last two
# pairs they switch sides, freeing opposite hands to take
# both centre lifts even though the yellow key stays put.
for m in (14.75, 15.125, 81.75, 82.125):
    e.air(m, 7, 'AIR')
save(e, 159, 30)
