"""Hand edits on a draft, by measure and key. Every call fails loudly when the
note it names is not there, so a script cannot silently miss.

  e = Edit(chart, offset=0)      offset: measures to take off the numbers given
  e.line(67, 13, 67.375, 13)     an AIR HOLD / SLIDE from one note to the next
"""
from math import ceil
from c2s import RES, Crush, Line, Long, Note
from draft import APART, CURVE, STEP, stroke


class Edit:
    def __init__(self, chart, offset=0, source=None):
        self.c, self.off, self.source = chart, offset, source

    def t(self, m): return round((m - self.off) * RES)

    def note(self, m, key, kinds=('TAP', 'CHR', 'FLK', 'AIR'), slack=2):
        t = self.t(m)
        found = [n for n in self.c.notes if abs(n.tick - t) <= slack and n.cell <= key < n.cell + n.width and n.kind in kinds]
        if not found: raise LookupError(f'no note at {m} key {key}: ' + ', '.join(f'{n.kind} {n.cell}+{n.width} @{n.tick / RES + self.off:.4f}' for n in self.c.notes if abs(n.tick - t) <= 24))
        return min(found, key=lambda n: abs(n.tick - t))

    def long(self, m, key, end=False, slack=2):
        t = self.t(m)
        for l in self.c.longs:
            p = l.points[-1 if end else 0]
            if abs(p[0] - t) <= slack and p[1] <= key < p[1] + p[2]: return l
        raise LookupError(f'no long note at {m} key {key}')

    def any(self, m, key):
        """(tick, cell, width, kind, object) of a note, or of a long note's end or head."""
        try:
            n = self.note(m, key); return n.tick, n.cell, n.width, n.kind, n
        except LookupError as missing:
            for end in (True, False):
                try:
                    l = self.long(m, key, end); return (*l.points[-1 if end else 0][:3], l.kind, l)
                except LookupError: pass
            raise missing

    def line(self, m, key, m2, key2=None, via=(), height=5.0, ex=True):
        """From the note at (m, key) to the note at (m2, key2), which becomes an
        ExTAP (ex); key2 None: it ends in the air over the same keys. via:
        (measure, cell, width, height) in between; a fifth True: an ACTION."""
        t, cell, w, kind, obj = self.any(m, key)
        obj.air = ''
        if key2 is None: end = (self.t(m2), cell, w)
        else:
            e = self.any(m2, key2); end = e[:3]
            # Straight up over a landing note that covers those keys.
            if not via and (end[1] <= cell and cell + w <= end[1] + end[2] or abs(end[1] + end[2] / 2 - cell - w / 2) <= 1.5): end = (end[0], cell, w)
            if ex and isinstance(e[4], Note) and e[3] == 'TAP': e[4].kind = 'CHR'
        points = [(t, cell, w, height, False)]
        points += [(self.t(v[0]), v[1], v[2], v[3], len(v) > 4 and v[4]) for v in via]
        points.append((*end, height, True))
        self.c.lines = [l for l in self.c.lines if l.points[0][:3] != (t, cell, w)]
        self.c.lines.append(Line(kind, points))

    def air(self, m, key, air='AIR'): self.any(m, key)[4].air = air
    def kind(self, m, key, kind): self.note(m, key).kind = kind
    def place(self, m, key, cell, w):
        n = self.note(m, key); n.cell, n.width = cell, w

    def add(self, kind, m, cell, w, air='', flick=''):
        self.c.notes.append(Note(kind, self.t(m), cell, w, air=air, flick=flick or ('L' if kind == 'FLK' and cell + w / 2 < 8 else 'R' if kind == 'FLK' else '')))

    def cut(self, m, key): self.c.notes.remove(self.note(m, key))

    def restrike(self, m, key):
        """Leave the actual tap on the beat and release its unjudged
        predecessor a little earlier, without losing a bend or an AIR."""
        n = self.note(m, key, ('TAP', 'CHR'), slack=0)
        l = self.long(m, key, end=True, slack=0)
        if l.points[-1][1:3] != (n.cell, n.width) or l.air or l.last - l.points[-2][0] < APART + STEP:
            raise ValueError(f'cannot separate a strike at {m} key {key}')
        l.points[-1] = (n.tick - APART, *l.points[-1][1:])

    def clear(self, m, m2, kinds=('TAP', 'CHR', 'FLK'), keys=(0, 16)):
        """Takes the notes starting in [m, m2) whose middle is in keys away."""
        a, b = self.t(m), self.t(m2)
        gone = [n for n in self.c.notes if a <= n.tick < b and n.kind in kinds and keys[0] <= n.cell + n.width / 2 < keys[1]]
        self.c.notes = [n for n in self.c.notes if n not in gone]
        return len(gone)

    def stairs(self, kind, m, m2, steps, cell, cell2, w, last=None):
        """`steps` notes from m, evenly up to (not at) m2."""
        for i in range(steps):
            self.add(last if last and i == steps - 1 else kind, m + (m2 - m) * i / steps, round(cell + (cell2 - cell) * i / (steps - 1)), w)

    def hold(self, m, m2, cell, w, ex=False, air=''):
        self.c.longs.append(Long('HLD', [(self.t(m), cell, w, True), (self.t(m2), cell, w, True)], ex=ex, air=air))

    def drop(self, m, key, end=False): self.c.longs.remove(self.long(m, key, end))

    def slide(self, *points, ex=False, air=''):
        """points: (measure, cell, width[, shown])."""
        self.c.longs.append(Long('SLD', [(self.t(p[0]), p[1], p[2], p[3] if len(p) > 3 else True) for p in points], ex=ex, air=air))

    def glide(self, width, *nodes, ex=False, air=''):
        """A constant-width SLIDE through visible (measure, key) nodes.
        Blend changes of pace along a stroke. A reversal has two independent
        tangents so the corner stays sharp."""
        knots = [(self.t(m), x) for m, x in nodes]
        if len(knots) < 2 or any(a[0] >= b[0] for a, b in zip(knots, knots[1:])):
            raise ValueError('a glide needs at least two nodes in time order')
        # A control point on another SLIDE's tip would splice both paths
        # together when the player reads the file (オーダーメイド 24.75).
        taken = {(t, round(x, 3), round(w, 3)) for l in self.c.longs if l.kind == 'SLD' for t, x, w, _ in l.points}
        speeds = [(y - x) / (b - a) for (a, x), (b, y) in zip(knots, knots[1:])]
        points = []
        for i, ((a, x), (b, y)) in enumerate(zip(knots, knots[1:])):
            points.append((a, x, width, True))
            v = speeds[i]
            if not v: continue
            # Monotone cubic Hermite interpolation. Use the harmonic mean
            # of like-signed slopes so a slow interval cannot overshoot.
            def tangent(j):
                if not 0 <= j < len(speeds) or speeds[j] * v < 0: return v
                return 2 * speeds[j] * v / (speeds[j] + v)
            l, r = ((tangent(j) - v) * (b - a) for j in (i - 1, i + 1))
            curvature = max(abs(4*l + 2*r), abs(2*l + 4*r))
            n = min((b - a) // STEP, ceil((curvature / (8 * CURVE)) ** .5))
            for k in range(1, n):
                t = a + round((b - a) * k / n)
                u = (t - a) / (b - a)
                cell = x + u * (y - x) + u * (1 - u) * ((1 - u)*l - u*r)
                if (t, round(cell, 3), width) not in taken:
                    points.append((t, round(cell, 3), width, False))
        points.append((*knots[-1], width, True))
        self.c.longs.append(Long('SLD', points, ex=ex, air=air))

    def swipe(self, m, key, way, head='FLK'):
        """Undo one draft sweep chosen by hand. Keep the original TAP/CHR
        if specified. way is L or R, or one direction per flick for a return."""
        l = self.long(m, key)
        if l.kind != 'SLD' or any(p[3] for p in l.points[1:-1]) or any(
                x != int(x) or w != int(w) for _, x, w, _ in l.points):
            raise ValueError(f'not a draft sweep at {m} key {key}')
        start = int(head != 'FLK')
        if len(way) == 1: way *= len(l.points) - start
        if head not in ('TAP', 'CHR', 'FLK') or len(way) != len(l.points) - start or set(way) - {'L', 'R'}:
            raise ValueError(f'wrong head or flicks at {m} key {key}')
        self.c.longs.remove(l)
        if start: self.c.notes.append(Note(head, l.tick, *l.points[0][1:3]))
        for (t, x, w, _), direction in zip(l.points[start:], way):
            self.c.notes.append(Note('FLK', t, x, w, flick=direction, air=l.air if t == l.last else ''))

    def crush(self, m, m2, cell, w, height=5.0, cell2=None, w2=None, height2=None, every=0, color='NON'):
        """every: measures between plates; 0 a trail alone (give its color); None one at the start.
        NON: plates with nothing between them. The default trail (DEF) is a pink sheet."""
        self.c.crushes.append(Crush(self.t(m), cell, w, height, max(1, self.t(m2) - self.t(m)), cell if cell2 is None else cell2,
            w if w2 is None else w2, height if height2 is None else height2, 38400 if every is None else round(every * RES), color))

    def plates(self, *at, color='NON'):
        """AIR CRUSH plates on the beats, (m, cell, width, height) each on its own. Never one
        trail with a plate a beat: the game's charts have none that wide apart."""
        for m, cell, w, h in at: self.crush(m, m + 1/RES, cell, w, height=h, every=None, color=color)

    def bounce(self, m, key, m2, height=5.0):
        """A long note (or a note) whose flick up is done again and again in the
        same place, up to m2: one AIR line to the last of them, with a plate on it
        where each was."""
        t, cell, w, _, obj = self.any(m, key)
        again = [n for n in self.c.notes if t < n.tick <= self.t(m2) and n.kind == 'FLK' and abs(2 * n.cell + n.width - 2 * cell - w) <= 2]
        if len(again) < 3: raise LookupError(f'only {len(again)} flicks after {m} key {key}')
        self.c.notes = [n for n in self.c.notes if not any(n is x for x in again)]
        self.line(m, key, max(n.tick for n in again) / RES + self.off, height=height)
        for n in again: self.c.crushes.append(Crush(n.tick, cell, w, height, 1, cell, w, height, 38400, 'NON'))
        return len(again)

    def draw(self, *points, color='GRY', height=1.0):
        """A line to look at: (measure, place[, height]) joined up, the place
        counted from the left edge of the field (0) to the right one (16). Nothing of it
        is played, so unlike a SLIDE it has no head and no end to hit, and it
        may start, stop and cross others anywhere; a closed shape comes back to
        its first point. Two points at the same time are a line across."""
        for a, b in zip(points, points[1:]):
            if self.t(b[0]) < self.t(a[0]): a, b = b, a
            z = stroke(self.t(a[0]), a[1], self.t(b[0]), b[1], color)
            z.height, z.height2 = (q[2] if len(q) > 2 else height for q in (a, b))
            self.c.crushes.append(z)

    def split(self, m, key, at=8):
        """A note over both hands' keys as two, one a hand."""
        n = self.note(m, key); right = n.cell + n.width - at
        n.width = at - n.cell
        self.c.notes.append(Note(n.kind, n.tick, at, right, air=n.air, flick=n.flick))

    # The two ways official charts use a stack of plates: a tick apart, all of
    # them under one movement, nothing to play for 0.3 s after (they stand before
    # what comes next), and never where the scroll stops or leaps (check.py).
    def burst(self, m, ticks=5, color='NON'):
        """Both hands fling up and outwards, off AUL and AUR."""
        for cell, cell2 in ((0, 0), (8, 14)): self.c.crushes.append(Crush(self.t(m), cell, 8, 2.0, ticks, cell2, 2, 7.0, 1, color))

    def slam(self, m, ticks=4, color='NON'):
        """Both hands come down from AIR lines that end here."""
        for cell in (0, 8): self.c.crushes.append(Crush(self.t(m), cell, 8, 5.0, ticks, cell, 8, 1.0, 1, color))

    def unhold(self, m, key, kind='TAP', end=None):
        """A long note as its first note; end: the kind of a note in its last place."""
        l = self.long(m, key); self.c.longs.remove(l)
        t, cell, w = l.points[0][:3]
        self.c.notes.append(Note(kind, t, cell, w))
        if end: self.c.notes.append(Note(end, l.last, *l.points[-1][1:3], air=l.air))
