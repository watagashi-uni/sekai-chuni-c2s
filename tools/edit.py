"""Hand edits on a draft, by measure and key. Every call fails loudly when the
note it names is not there, so a script cannot silently miss.

  e = Edit(chart, offset=0)      offset: measures to take off the numbers given
  e.line(67, 13, 67.375, 13)     an AIR HOLD / SLIDE from one note to the next
"""
from c2s import RES, Crush, Line, Long, Note
from draft import AIRS, APART, SLACK, STEP, glide_points, over, path, span, stroke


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
        points = glide_points(knots, width, taken)
        self.c.longs.append(Long('SLD', points, ex=ex, air=air))

    def _guide(self, tick, last, cell, w, but=()):
        """The source guide from (tick, cell, w) that ends at last, none of `but`."""
        found = [g for g in self.source.longs if g.kind == 'GUIDE' and abs(g.tick - tick) <= SLACK and abs(g.last - last) <= SLACK
                 and over(*g.points[0][1:3], cell, w) and not any(g is x for x in but)]
        return min(found, key=lambda g: abs(g.points[0][1] + g.points[0][2] / 2 - cell - w / 2), default=None)

    def _played(self, tick, cell, w):
        """Whether the source has a key, or a long note's head or tail, there."""
        spots = [(n.tick, n.cell, n.width) for n in self.source.notes if not n.trace]
        spots += [p[:3] for l in self.source.longs if l.kind != 'GUIDE' for p in (l.points[0], l.points[-1])]
        return any(abs(k - tick) <= SLACK and over(x, v, cell, w) for k, x, v in spots)

    def ground(self, m=0, m2=9999):
        """AIR lines the draft makes of a guide that starts on an ordinary
        key or a trace: only a flick lifts the hand (charting.md 3). The hand
        goes along on the floor, one SLIDE with a visible step on each trace.
        A key of its own at the far end is struck again: the SLIDE ends on the
        trace before it. Returns the measures of what it changed."""
        done, taken = [], []
        for line in [l for l in self.c.lines if self.t(m) <= l.points[0][0] <= self.t(m2)]:
            t, cell, w = line.points[0][:3]
            g = self._guide(t, line.points[-1][0], cell, w, taken)
            if not g: continue
            taken.append(g)
            at = lambda k: g.at(min(max(k, g.tick), g.last))
            lifts = [n for n in self.source.notes if n.flick and abs(n.tick - g.tick) <= SLACK and over(n.cell, n.width, *at(n.tick))]
            lifts += [l for l in self.source.longs if l.flick and abs(l.last - g.tick) <= SLACK and over(*l.points[-1][1:3], *at(g.tick))]
            if lifts: continue
            on = [n for n in self.source.notes if g.tick - SLACK <= n.tick <= g.last + SLACK and over(n.cell, n.width, *at(n.tick))]
            struck = [n for n in on if not n.trace and n.tick > g.tick + SLACK]
            struck += [l for l in self.source.longs if l.kind != 'GUIDE' and l.head and not l.trace_head and g.tick + SLACK < l.tick <= g.last + SLACK
                       and over(*l.points[0][1:3], *at(l.tick))]
            marks = {}
            for n in on:    # the one nearest to the middle of the guide, of traces at the same time
                off = abs(n.cell + n.width / 2 - at(n.tick)[0] - at(n.tick)[1] / 2)
                if n.trace and n.tick > g.tick + SLACK and not any(abs(n.tick - q.tick) <= SLACK for q in struck) and off < marks.get(n.tick, (3,))[0]: marks[n.tick] = off, n
            if not marks: continue
            before = next((l for l in self.c.longs if l.last == t and l.points[-1][1:3] == (cell, w)), None)
            # Two guides may leave one wide key, or the draft took the key beside it.
            first = min((n for n in on if abs(n.tick - g.tick) <= SLACK), key=lambda n: abs(n.cell + n.width / 2 - at(g.tick)[0] - at(g.tick)[1] / 2), default=None)
            if first and not before: cell, w = span(first.cell, first.width)
            head = max((n for n in self.c.notes if abs(n.tick - t) <= SLACK and over(n.cell, n.width, cell, w)),
                       key=lambda n: min(n.cell + n.width, cell + w) - max(n.cell, cell), default=None)
            if head: t, cell, w = head.tick, head.cell, head.width
            if not head and not before: continue
            nodes = [(t, cell, w)] + [(k, *span(n.cell, n.width)) for k, (_, n) in sorted(marks.items())]
            # Between two steps it goes as the guide does, moved onto their keys.
            bends = sorted({q[0] for q in path(Long('GUIDE', g.points, ease=g.ease))})
            points = [(*nodes[0], True)]
            for a, b in zip(nodes, nodes[1:]):
                for k in (k for k in bends if a[0] + STEP < k < b[0] - STEP):
                    f, sides = (k - a[0]) / (b[0] - a[0]), []
                    for side in (lambda x, v: x, lambda x, v: x + v):
                        moved = [side(*q[1:]) - side(*at(q[0])) for q in (a, b)]
                        sides.append(min(16, max(0, side(*at(k)) + moved[0] * (1 - f) + moved[1] * f)))
                    if sides[1] - sides[0] >= 1: points.append((k, round(sides[0], 2), round(sides[1] - sides[0], 2), False))
                points.append((*b, True))
            self.c.lines.remove(line)
            keys = {k: q for k, *q in nodes[1:]}
            self.c.notes = [n for n in self.c.notes if n is not head and not (n.tick in keys and over(n.cell, n.width, *keys[n.tick]) and not any(
                q.tick == n.tick and not q.trace and over(q.cell, q.width, n.cell, n.width) for q in self.source.notes))]
            if before: before.points += points[1:]
            else:
                still = len({q[1:3] for q in points}) == 1
                self.c.longs.append(Long('HLD' if still else 'SLD', [points[0], points[-1]] if still else points, ex=not first or first.trace or first.crit))
            done.append(t / RES + self.off)
        return done

    def carry(self, m, key, *points, air=None):
        """The hand on the note, or on the end of the long note, at (m, key)
        stays down and goes on through (measure, cell[, width]): one SLIDE, a
        visible step at each. FLKs and keys made of traces there go away. A
        long note with its head at the last point is the same hand's: it
        becomes the rest of this one."""
        t, cell, w, kind, obj = self.any(m, key)
        if isinstance(obj, Note):
            self.c.notes.remove(obj)
            obj = Long('SLD', [(t, cell, w, True)], ex=kind == 'CHR', air=obj.air)
            self.c.longs.append(obj)
        elif t != obj.last: raise ValueError(f'a long note starts at {m} key {key}: name its end')
        obj.kind = 'SLD'
        for p in points:
            k, x, v = self.t(p[0]), p[1], p[2] if len(p) > 2 else obj.points[-1][2]
            if k <= obj.last: raise ValueError(f'{p[0]} is not after {obj.last / RES + self.off}')
            struck = [n for n in self.source.notes if not n.trace and abs(n.tick - k) <= SLACK] if self.source else []
            self.c.notes = [n for n in self.c.notes if abs(n.tick - k) > SLACK or not over(n.cell, n.width, x, v) or n.kind != 'FLK' and (
                not self.source or any(over(q.cell, q.width, n.cell, n.width) for q in struck))]
            obj.points.append((k, x, v, True))
        rest = next((l for l in self.c.longs if l is not obj and l.tick == obj.last and over(*l.points[0][1:3], x, v)), None)
        if rest:
            self.c.longs.remove(rest)
            obj.points[-1] = (*rest.points[0][:3], True)
            obj.points += rest.points[1:]
            obj.air = rest.air
        if air is not None: obj.air = air
        return obj

    def follow(self, m, key, air=None):
        """carry() along the source guide that starts at the note, or at the
        end of the long note, at (m, key), through every trace on it. A flick
        on the last trace lifts the hand."""
        t, cell, w = self.any(m, key)[:3]
        found = [g for g in self.source.longs if g.kind == 'GUIDE' and abs(g.tick - t) <= SLACK and g.last > t + SLACK and over(*g.points[0][1:3], cell, w)]
        if not found: raise LookupError(f'no guide from {m} key {key}')
        g = min(found, key=lambda g: abs(g.points[0][1] + g.points[0][2] / 2 - cell - w / 2))
        on = {}
        for n in self.source.notes:
            if not n.trace or not t + 1 < n.tick <= g.last + SLACK: continue
            x, v = g.at(min(n.tick, g.last)); off = abs(n.cell + n.width / 2 - x - v / 2)
            if off < on.get(n.tick, (2,))[0]: on[n.tick] = off, n
        if not on: raise LookupError(f'no traces on the guide from {m} key {key}')
        marks = [n for _, (_, n) in sorted(on.items())]
        if air is None and marks[-1].flick: air = AIRS[marks[-1].flick]
        return self.carry(m, key, *((n.tick / RES + self.off, *span(n.cell, n.width)) for n in marks), air=air)

    def outline(self, m, key, color='GRY'):
        """Both edges of the source guide over (m, key), as lines to look at:
        a shape that is broader than a hand and that the draft leaves out."""
        t = self.t(m)
        found = [g for g in self.source.longs if g.kind == 'GUIDE' and g.tick <= t <= g.last and g.at(t)[0] <= key < sum(g.at(t))]
        if not found: raise LookupError(f'no guide at {m} key {key}')
        g = max(found, key=lambda g: g.at(t)[1])
        ticks = sorted({q[0] for q in path(Long('GUIDE', g.points, ease=g.ease))})
        for side in (0, 1): self.draw(*((k / RES + self.off, min(16, max(0, g.at(k)[0] + side * g.at(k)[1]))) for k in ticks), color=color)

    def flow(self, m=0, m2=9999):
        """FLKs from traces on a moving guide go the way it moves there. The
        draft turns every one outwards. A gold trace at the end of a short
        guide off a key is a swipe as well, not a second hit. Returns how
        many it changed."""
        guides, count = [g for g in self.source.longs if g.kind == 'GUIDE'], 0
        for n in self.c.notes:
            if not self.t(m) <= n.tick <= self.t(m2) or n.kind not in ('FLK', 'CHR', 'TAP') or n.air: continue
            own = [q for q in self.source.notes if abs(q.tick - n.tick) <= 1 and over(q.cell, q.width, n.cell, n.width)]
            if not own or any(not q.trace or q.flick in ('L', 'R') for q in own): continue
            for g in guides:
                if not g.tick < n.tick <= g.last + 1: continue
                x, w = g.at(min(n.tick, g.last))
                if abs(x + w / 2 - n.cell - n.width / 2) > 1.5: continue
                y, v = g.at(max(g.tick, n.tick - 24))
                way = x + w / 2 - y - v / 2
                if abs(way) < .5: continue
                short = g.last - g.tick <= 12 and self._played(g.tick, *g.points[0][1:3])
                if n.kind != 'FLK' and not short: continue
                new = 'FLK', 'R' if way > 0 else 'L'
                count += (n.kind, n.flick) != new
                n.kind, n.flick = new
                break
        return count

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
