"""アンノウン・マザーグース MASTER"""
from song import *

e = start()
# m8: the six short strokes alternate hands, with a separate
# attack on each triplet subdivision. Lift on the last one.

# m48: four right-hand ups over the left-hand taps. No need
# to lose the entire run: lift on two and four (360 ms apart).
e.air(48+1/6, 12, 'AIR')
# m95-96: both hands release together for a full eighth rest
# before the next accent. Keep the three distinct attacks.
save(e, 115, 30)
