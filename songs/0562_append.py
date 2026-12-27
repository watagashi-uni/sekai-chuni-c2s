"""アンヘル APPEND"""
from song import *
e = start()
# 4.5: the guide stays after the long note is let go and leads nowhere: no grey line.
e.c.crushes = []
# 28.5: the draft took a key off this one for each of the two held notes it touches. Whole, as at 27.5.
e.place(28.5, 0, 0, 4)
# 43, 83: an ExTAP and on it a cross an 1/8 tall, made of a long note nobody judges that jumps wide for a
# tick where an arm is. It is held, and the cross is drawn on the note. (The draft had two heads there.)
for a in (43, 83):
    for i, cell in enumerate((5, 4, 2, 1)):
        m = a + i/4
        n = e.note(m, cell + 3); c, w = n.cell, n.width; x = c + w / 2   # where the ExTAP lies
        e.c.notes.remove(n); e.drop(m, cell + 3); e.hold(m, m + 1/8, c, w, ex=True)
        for line in (((.012, 0), (.12, 0)), ((.05, -1.8), (.05, 1.8)), ((.094, -3), (.094, 3)), ((.068, -3.2), (.094, -2.4))):
            e.draw(*((m + up, x + over) for up, over in line), color='BLK')
# 52-59: the whole width struck, a guide over it for a quarter bar and traces at its end: the hands stay
# down. Half the field each, so held like that. From 56 on the guide is open in the middle, where a TAP comes
# before they lift: a hold at either edge and its own note between. (The draft took the line in the
# middle for an arm in the air and lost the ExTAP on the right.)
for m in range(52, 60):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(m)]
    e.c.longs = [l for l in e.c.longs if l.tick != e.t(m)]   # (the draft holds each TAP along its guide)
    if m < 56:
        e.clear(m, m+.01); e.clear(m+.25, m+.26)
        for cell in (0, 8): e.hold(m, m+.25, cell, 8, ex=True)
    else:
        e.clear(m, m+.01); e.clear(m+.25, m+.26, ('CHR',), (0, 5)); e.clear(m+.25, m+.26, ('CHR',), (11, 16))
        for cell in (0, 11): e.hold(m, m+.25, cell, 5, ex=True)
        e.add('CHR', m, 6, 5); e.kind(m+.25, 9 if m % 2 == 0 else 6, 'TAP')
# 60-68: two bars each with a guide that stands still at one edge and a trace on it every 1/8, a flick up on the
# last; the other hand plays. The finger just stays there: a long note with a node for each.
for m, m2, cell in ((60, 62, 12), (62, 64, 0), (64, 66, 12), (66, 67.875, 0)):
    on = sorted(n.tick / 384 for n in e.c.notes if e.t(m) < n.tick < e.t(m2) and n.kind == 'FLK' and n.cell == cell)
    if m == 66: on = [66 + i/8 for i in range(1, 15) if i != 8]
    assert len(on) > 10, (m, on)
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(m)]
    e.c.notes = [n for n in e.c.notes if not (n.cell == cell and n.width == 4 and (n.tick in (e.t(m), e.t(m2)) and n.kind != 'FLK' and (n.tick == e.t(m) or m == 66) or e.t(m) < n.tick <= e.t(m2) and n.kind == 'FLK'))]
    e.slide((m, cell, 4), *((t, cell, 4) for t in on), (m2, cell, 4), air='AIR')
# 92.25: the same for a quarter bar.
e.c.lines = []
e.drop(92.25, 8); e.c.notes.remove(e.note(92.5, 8, ('FLK',)))
e.slide(*((92.25 + t, 7, 2) for t in (0, 1/16, 1/8, 1/4)))

# 23: carry the right flick inwards to the next tap.
e.line(23.125, 13, 23.375, 8)
# 60: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(60.875, 3, 61.125, 0)
# 74: bring both hands in from the outer flicks to the narrower chord.
e.line(74.25, 0, 74.5, 4)
e.line(74.25, 8, 74.5, 8)
save(e, 562, 33)
