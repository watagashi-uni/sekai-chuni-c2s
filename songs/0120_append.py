"""いかないで APPEND"""
from song import *
e = start()
# A hold that ends on a flick up, a guide that stays over it and the same flick every 1/8
# on it, while the other hand follows a slide: one AIR line, and a plate on it for each flick.
for m, key, m2 in ((18.25, 2, 18.75), (19.25, 5, 19.75), (20.25, 8, 21.75), (22.25, 13, 22.75), (23.25, 10, 23.75), (24.25, 8, 25.75), (68.25, 11, 69.5)):
    e.bounce(m, key, m2)
save(e, 120, 27)
