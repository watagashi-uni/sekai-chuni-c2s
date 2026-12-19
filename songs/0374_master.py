"""チームメイト MASTER"""
from song import *

e = start()
# m1-11 and 77.46875-end: preserve both interlocking strips,
# including the changing inner edges of the repeated figures.
# m46: retain the two separate arcs either side of the divider.
# m54.5-55.5: each lifted tip hands off to the opposite side.
# Keep the four alternating outward lifts on the actual ends.
save(e, 374, 30)
