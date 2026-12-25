"""Gimme more! MASTER"""
from song import *
e = start()

# m45.125: Keep the source lifts on the original hits and releases.
e.air(45.125, 5, 'AIR')
e.air(51.375, 4, 'AUR')
e.air(51.5, 7, 'AUR')
e.air(55.375, 9, 'AUR')
e.air(55.5, 7, 'AUR')

# m14.125: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(14.125, 3, 14.375, 0)
e.line(14.125, 9, 14.375, 7)
e.line(16.125, 0, 16.375)
e.line(16.125, 7, 16.375, 8)
save(e, 756, 28)
