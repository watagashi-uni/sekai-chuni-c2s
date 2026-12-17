"""Brand New Day MASTER"""
from song import *
e = start()
# m25-26 and 33-34. The outer gold pairs use the same hand,
# the other being on the curved slide. Likewise at 29-30 it takes
# the intervening tap. Keep the lift on the second hit in each pair.

# m52 and 92. Four wide triplet accents walk across the field.
# The overlap leaves room to alternate R-L-R-L and its mirror.
# That gives each hand 0.432 s between lifts. Keep all four.
for m, key in ((52, 12), (52 + 1/3, 9), (92, 2), (92 + 1/3, 6)):
    e.air(m, key)
save(e, 128, 32)
