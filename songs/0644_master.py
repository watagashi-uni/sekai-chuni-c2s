"""生きる MASTER"""
from song import *
e = start()
e.flow()

# m6.5: carry the lifts across the gap to the next keys.
e.line(6.5, 5, 6.75, 4)
e.kind(6.5, 8, 'CHR')
e.line(6.5, 8, 6.75, 9)
save(e, 644, 27)
