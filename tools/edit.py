"""Hand edits on a draft, by measure and key. Every call fails loudly when the
note it names is not there, so a script cannot silently miss.

  e = Edit(chart, offset=0)      offset: measures to take off the numbers given
  e.line(67, 13, 67.375, 13)     an AIR HOLD / SLIDE from one note to the next
"""
from c2s import RES, Crush, Line, Long, Note
from draft import (AIRS, APART, LINE_SECONDS, SLACK, STEP, SWEEP_SECONDS, bend, control_span,
                   glide_points, hold_restrikes, over, path, span, stroke)


def guide_points(g, nodes):
    """Fit the guide between the given visible contacts. Resolve any
    jumps at a single tick first: sampling the original at that tick
    would see only one edge of the jump (ピッコーン！！ m36)."""
    curve = Long('SLD', path(g))
    out = [(*nodes[0], True)]
    for a, b in zip(nodes, nodes[1:]):
        out.extend(bend(a, b, curve))
        out.append((*b, True))
    return out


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
        """From the note at (m, key) to the note at (m2, key2). With
        ex=True, plain taps at either end become ExTAPs. With key2=None
        it ends in the air over the same keys. via:
        (measure, cell, width, height) in between; a fifth True: an ACTION."""
        t, cell, w, kind, obj = self.any(m, key)
        obj.air = ''
        # Match the line's attachment to the upgraded pickup.
        if ex and kind == 'TAP': obj.kind = kind = 'CHR'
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

    def action_span(self, m, cell, width):
        """Keep a real last up on the exposed part of its original
        ACTION bar. Never move it onto other keys or create a new one."""
        t = self.t(m)
        tips = [l for l in self.c.lines if l.points[-1][0] == t and l.points[-1][4]
                and l.points[-1][1] <= cell and cell+width <= sum(l.points[-1][1:3])]
        if len(tips) != 1 or width < 2:
            raise ValueError(f'expected one final ACTION covering {cell}+{width} at {m}')
        points = tips[0].points
        points[-1] = (t, cell, width, *points[-1][3:])

    def land_pair(self, m, left, right, m2, key):
        """Land two lifts on one wide tap. Keep separate AIR tips and one strike."""
        tap = self.note(m2, key, ('TAP', 'CHR'), slack=0)
        a, b = self.any(m, left), self.any(m, right)
        if a[0] != b[0] or a[1] + a[2] > b[1] or tap.width < 2 or tap.tick <= a[0]:
            raise ValueError(f'cannot land both hands from {m} on {m2} key {key}')
        tap.kind = 'CHR'
        split = tap.cell + tap.width // 2
        upright = tap.cell < a[1] + a[2] / 2 < split < b[1] + b[2] / 2 < tap.cell + tap.width
        for hand, lo, hi in ((left, tap.cell, split), (right, split, tap.cell + tap.width)):
            self.line(m, hand, m2)
            # Hands already over their own halves can come straight down.
            if upright: continue
            tip = self.c.lines[-1].points
            tip[-1] = (tap.tick, lo, hi - lo, *tip[-1][3:])

    def up_run(self, m, m2, count, actions=()):
        """Carry one hand through a row of upward trace flicks. Keep
        the taper, or go straight up if the edges move by just one key.
        Only the named beats and the last flick need another gesture."""
        a, b = self.t(m), self.t(m2)
        ups = {(n.tick, *span(n.cell, n.width)) for n in self.source.notes
               if a <= n.tick <= b and n.trace and n.flick == 'U'}
        row = sorted((n for n in self.c.notes if n.kind == 'FLK' and a <= n.tick <= b),
                     key=lambda n: n.tick)
        ticks = [n.tick for n in row]
        marks = {self.t(q) for q in actions}
        if (count < 3 or len(row) != count or len(set(ticks)) != count or ticks[0] != a or ticks[-1] != b
                or any(n.air or (n.tick, n.cell, n.width) not in ups for n in row)
                or max(n.cell for n in row) >= min(n.cell + n.width for n in row)
                or not marks.issubset(ticks[1:-1]) or self.c.seconds(b) - self.c.seconds(a) < LINE_SECONDS):
            raise ValueError(f'expected {count} overlapping upward trace flicks at {m}-{m2}')
        head = row[0]
        flat = all(abs(n.cell - head.cell) <= 1 and abs(n.cell+n.width - head.cell-head.width) <= 1 for n in row)
        points = [(a, head.cell, head.width, 5, False)]
        for n in row[1:]:
            self.c.notes.remove(n)
            action = n.tick in marks or n.tick == b
            if flat and not action: continue
            x, w = (head.cell, head.width) if flat else (n.cell, n.width)
            points.append((n.tick, x, w, 5, action))
        head.kind, head.flick = 'CHR', ''
        line = Line('CHR', points)
        self.c.lines.append(line)
        return line

    def air(self, m, key, air='AIR'): self.any(m, key)[4].air = air
    def kind(self, m, key, kind): self.note(m, key).kind = kind

    def flick(self, m, key, way):
        """Give an existing stroke its swipe direction, keeping the beat and keys."""
        if way not in ('L', 'R'): raise ValueError('a flick needs L or R')
        n = self.note(m, key, ('TAP', 'CHR', 'FLK'))
        n.kind, n.flick = 'FLK', way

    def flicks(self, m, step, ways):
        """Direct a single run of existing FLKs, including any turns.
        Keep every tap on the other side. Reject gaps and two-hand rows."""
        if not ways or set(ways) - {'L', 'R'} or step <= 0:
            raise ValueError('expected a positive step and one L or R per FLK')
        ticks = [self.t(m + i*step) for i in range(len(ways))]
        row = sorted((n for n in self.c.notes if n.kind == 'FLK' and ticks[0] <= n.tick <= ticks[-1]),
                     key=lambda n: n.tick)
        if [n.tick for n in row] != ticks or len(set(ticks)) != len(ticks):
            raise ValueError(f'expected one FLK per step from {m}')
        for n, way in zip(row, ways): n.flick = way

    def place(self, m, key, cell, w):
        n = self.note(m, key); n.cell, n.width = cell, w

    def add(self, kind, m, cell, w, air='', flick=''):
        self.c.notes.append(Note(kind, self.t(m), cell, w, air=air, flick=flick or ('L' if kind == 'FLK' and cell + w / 2 < 8 else 'R' if kind == 'FLK' else '')))

    def cut(self, m, key): self.c.notes.remove(self.note(m, key))

    def restrike(self, m, key, hold=False):
        """Leave a real tap or HOLD on the beat and release its unjudged
        predecessor a little earlier, without losing a bend or an AIR."""
        if hold:
            pairs = [(a, off) for a, b, off in hold_restrikes(self.source, self.c)
                     if b.tick == self.t(m) and a.points[-1][1] <= key < sum(a.points[-1][1:3])]
            if len(pairs) != 1: raise ValueError(f'expected a HOLD after an unjudged tip at {m} key {key}')
            l, off = pairs[0]
            l.points[-1] = (off, *l.points[-1][1:])
            return
        n = self.note(m, key, ('TAP', 'CHR'), slack=0)
        l = self.long(m, key, end=True, slack=0)
        if l.points[-1][1:3] != (n.cell, n.width) or l.air or l.last - l.points[-2][0] < APART + STEP:
            raise ValueError(f'cannot separate a strike at {m} key {key}')
        l.points[-1] = (n.tick - APART, *l.points[-1][1:])

    def taper(self, m, key):
        """A broad strike opens a narrower unjudged SLIDE. Use the
        strike as its head, returning to the path within two ticks.
        Several arms can share it if their starting edges agree."""
        n = self.note(m, key, ('TAP', 'CHR'), slack=0)
        t, x, w = n.tick, n.cell, n.width
        arms = [l for l in self.c.longs if l.tick == t and over(x, w, *l.points[0][1:3])]
        if (not arms or n.air or any(l.points[0][:3] == (t, x, w) for l in self.c.lines)
                or any(l.kind != 'SLD' for l in arms) or len({l.points[0][1:3] for l in arms}) != 1):
            raise ValueError(f'expected a grounded strike on one shared path at {m} key {key}')
        a, v = arms[0].points[0][1:3]
        if (v >= w or a < x or a+v > x+w or self.source is None or
                not any(q.tick == t and not q.trace and not q.flick and span(q.cell, q.width) == (x, w)
                        for q in self.source.notes)):
            raise ValueError(f'expected a wide tap above the strip at {m} key {key}')
        original = [l for l in self.source.longs if l.tick == t and l.kind != 'GUIDE'
                    and span(*l.points[0][1:3]) == (a, v)]
        if len(original) < len(arms) or any(l.head for l in original):
            raise ValueError(f'expected unjudged arms at {m} key {key}')
        gold = n.kind == 'CHR' or any(l.ex for l in arms)
        for l in arms:
            if l.points[1][0] > t+STEP:
                l.points.insert(1, (t+STEP, *control_span(*l.at(t+STEP)), False))
            l.points[0] = (t, x, w, True)
            l.ex = gold
        self.c.notes.remove(n)

    def handoff(self, m, cell, w):
        """Strike the free part of a wide head beside a releasing hand.
        Keep the whole curve from two ticks in, including every bend."""
        t = self.t(m)
        heads = [l for l in self.c.longs if l.tick == t and l.kind == 'SLD'
                 and l.points[0][1] <= cell and cell+w <= sum(l.points[0][1:3])]
        tips = [l.points[-1][1:3] for l in self.c.longs if l.last == t]
        if len(heads) != 1 or w < 2 or any(over(cell, w, *k) for k in tips):
            raise ValueError(f'expected a free hand at {m} on {cell}+{w}')
        l, = heads
        x, v = l.points[0][1:3]
        if not any(x <= y and y+u <= x+v for y, u in tips):
            raise ValueError(f'no tip inside the head at {m} on {x}+{v}')
        if self.source is not None:
            original = [a for a in self.source.longs if a.tick == t and a.kind != 'GUIDE'
                        and a.head and not a.trace_head and span(*a.points[0][1:3]) == (x, v)]
            if len(original) != 1: raise ValueError(f'expected one real attack at {m} on {x}+{v}')
            l.ex |= original[0].ex
        if l.points[1][0] > t + STEP:
            l.points.insert(1, (t + STEP, *control_span(*l.at(t + STEP)), False))
        l.points[0] = (t, cell, w, True)

    def lift_step(self, m, key, split):
        """One hand lifts on an upward trace inside a SLIDE. The other
        takes the remainder of the step as a gold head."""
        t = self.t(m)
        f = self.note(m, key, ('FLK',), slack=0)
        steps = [(l, i) for l in self.c.longs if l.kind == 'SLD'
                 for i, (u, x, w, show) in enumerate(l.points)
                 if u == t and l.tick < t < l.last and show and x <= key < x+w]
        if len(steps) != 1: raise ValueError(f'expected a single step at {m} key {key}')
        l, i = steps[0]
        _, x, w, _ = l.points[i]
        a, b = (x, split-x), (split, x+w-split)
        if key >= split: a, b = b, a
        if min(a[1], b[1]) < 2 or (f.cell, f.width) not in (a, (x, w)):
            raise ValueError(f'cannot share step at {m} key {split}')
        if self.source is None or not any(n.tick == t and n.trace and n.flick == 'U'
                and span(n.cell, n.width) == (f.cell, f.width) for n in self.source.notes):
            raise ValueError(f'no upward trace at {m} key {key}')
        before, after = l.points[:i], l.points[i+1:]
        if before[-1][0] < t-STEP: before.append((t-STEP, *control_span(*l.at(t-STEP)), False))
        if after[0][0] > t+STEP: after.insert(0, (t+STEP, *control_span(*l.at(t+STEP)), False))
        self.c.notes.remove(f)
        self.c.longs.append(Long('SLD', [(t, *b, True)] + after, ex=True, air=l.air))
        l.points, l.air = before + [(t, *a, True)], 'AIR'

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
            points = guide_points(g, nodes)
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

    def lead_in(self, m, key, ticks, dest, *, side=None, tail=False):
        """Sweep a tap or a held tip into a trace head. All intervening
        dots are already on the held path. With simultaneous rows, name
        the left or right stroke explicitly. Preserve the far release."""
        t = self.t(m)
        u = t + ticks
        if not self.source or ticks < STEP or self.c.seconds(u)-self.c.seconds(t) > SWEEP_SECONDS+1e-9:
            raise ValueError(f'expected a short sweep at {m}')
        obj = self.long(m, key, end=True, slack=0) if tail else self.note(m, key, ('TAP', 'CHR'), slack=0)
        start = obj.points[-1][:3] if tail else (t, obj.cell, obj.width)
        arms = [l for l in self.c.longs if l.tick == u and l.points[0][1] <= dest < sum(l.points[0][1:3])]
        if (len(arms) != 1 or obj.air or any(l.points[0][:3] == start for l in self.c.lines)
                or any(t < n.tick <= u for n in self.c.notes)):
            raise ValueError(f'check the other hand on the way to {dest} at {m}')
        arm, = arms
        end = arm.points[0][:3]
        # The head is a trace itself, or a strip without one has a trace on its first row.
        dotted = any(n.trace and not n.flick and (n.tick, *span(n.cell, n.width)) == end for n in self.source.notes)
        if not any(l.kind != 'GUIDE' and (l.trace_head or dotted and not l.head) and (l.tick, *span(*l.points[0][1:3])) == end
                   for l in self.source.longs):
            raise ValueError(f'no original trace head on {dest} at {m}+{ticks} ticks')
        dots = {}
        for n in self.source.notes:
            if t < n.tick < u and n.trace and not n.flick:
                dots.setdefault(n.tick, []).append(span(n.cell, n.width))
        nodes = [start]
        for k, row in sorted(dots.items()):
            if len(row) > 1:
                if len(row) != 2 or side not in ('L', 'R'): raise ValueError(f'choose the side of the sweep at {m}')
                row = [sorted(row)[side == 'R']]
            nodes.append((k, *row[0]))
        nodes.append(end)
        guide = next((g for g in self.source.longs if g.kind == 'GUIDE' and
                      (g.tick, *span(*g.points[0][1:3])) == start and (g.last, *span(*g.points[-1][1:3])) == end), None)
        points = guide_points(guide, nodes) if guide else [(*q, True) for q in nodes]
        if tail:
            points = obj.points[:-1] + points
            self.c.longs.remove(obj)
        else:
            self.c.notes.remove(obj)
        arm.ex = obj.ex if tail else obj.kind == 'CHR'
        arm.points = points + arm.points[1:]
        if arm.kind == 'HLD':
            for line in self.c.lines:
                if line.target == 'HLD' and line.points[0][:3] == arm.points[-1][:3]:
                    line.target = 'SLD'
        arm.kind = 'SLD'
        return arm

    def guide_up(self, m, key, m2, via=()):
        """Follow one guide to an upward trace on the floor. Each
        named intermediate trace becomes a visible step. Keep the
        guide's bends and all the notes played by the other hand."""
        t, x, w, kind, obj = self.any(m, key)
        end = self.t(m2)
        g = self._guide(t, end, x, w)
        anchors = {l.points[0][:3] for l in self.c.lines}
        if (not g or g.tick != t or g.last != end or t != self.t(m) or obj.air or (t, x, w) in anchors
                or kind not in ('TAP', 'CHR', 'SLD', 'HLD') or isinstance(obj, Long) and obj.last != t):
            raise ValueError(f'expected a grounded guide from {m} key {key} to {m2}')
        marks = [self.t(s) for s in via] + [end]
        remove = []
        nodes = [(t, x, w)]
        for u in marks:
            a, v = g.at(u)
            traces = [n for n in self.source.notes if n.tick == u and n.trace
                      and n.flick == ('U' if u == end else '') and over(n.cell, n.width, a, v)]
            if len(traces) != 1 or u <= nodes[-1][0]:
                raise ValueError(f'expected a trace on the guide at {u/RES + self.off}')
            keys = span(traces[0].cell, traces[0].width)
            if (u, *keys) in anchors or any(n.tick == u and not n.trace and over(*keys, *span(n.cell, n.width))
                                           for n in self.source.notes):
                raise ValueError(f'separate attack on guide at {u/RES + self.off}')
            f, = [n for n in self.c.notes if n.tick == u and n.kind in ('CHR', 'FLK')
                  and not n.air and (n.cell, n.width) == keys]
            remove.append(f)
            nodes.append((u, *keys))
        points = guide_points(g, nodes)
        for f in remove: self.c.notes.remove(f)
        if isinstance(obj, Long):
            obj.kind = 'SLD'
            obj.points.extend(points[1:])
        else:
            self.c.notes.remove(obj)
            still = not via and all(q[1:3] == (x, w) for q in points)
            obj = Long('HLD' if still else 'SLD', [points[0], points[-1]] if still else points, ex=kind == 'CHR')
            self.c.longs.append(obj)
        obj.air = 'AIR'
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
