"""blender MASTER"""
from song import *
e = start()
e.flow()

# m5-8: the left strip opens across the field, then keeps
# closing back to the centre. No new attack in the guide.
e.cut(5, 8)
e.follow(5, 0)
save(e, 404, 27)
