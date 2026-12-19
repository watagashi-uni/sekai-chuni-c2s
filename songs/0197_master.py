"""ラストスコア MASTER"""
from song import *

e = start()
# m37-38: preserve the alternating narrow pulses and the last pair.
# m52: four ups on the right move out while the left keeps the
# in-between taps. Lift on the second and fourth, 448 ms apart.
e.air(52 + 9/16, 9, 'AIR')
save(e, 197, 30)
