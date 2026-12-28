"""Trains what rate.py reads, rating.json, on official charts. Nobody needs it to rate a chart.

  train_rating.py                 how far off on charts not seen (folds by song), then trains and writes
  train_rating.py --compare       beside that the other models that were tried, and what choosing among them flatters; minutes
  train_rating.py --final         once, at the very end: how far off on the songs set aside, then trains on all charts

Again after every change to what strain.py, patterns.py or fingers.py count: tests/test_rate.py says so. It needs numpy, and
--compare scikit-learn and lightgbm; and under .cache/ratings: index.json, a list of {id, diff, constant: what the game gives it now, path, release: the number of
the version its song came with, one more for each (Music.xml, releaseTagName)}; split.json,
{locked: the names <id>_<diff> nobody has looked at, group: {name: song}}. The hands it takes from perf/<name>.pkl where those
are of the present fingers.py, and works them out where not. None of it is part of this repository, and rating.json holds no
chart: only coefficients, and means over many charts.

--final does all that can fail before it opens the songs set aside: it trains without them, makes the tables and writes the file.
What it then says it also keeps, beside split.json, and does not say again; run again it only finishes what was not done. From
then on they are charts like the others.

The model: every number of strain.features() as a logarithm, scaled; the constant is a Gaussian process in them (its
kernel a bell as wide as the cloud of charts), cut off after the second power, which changes nothing and leaves a
polynomial instead of all the charts; and a line over the levels beside it, so that it goes on above the hardest
chart. --compare shows what else was tried. Worse: a ridge on logarithms and squares, trees (which also stay flat
above what they have seen). No better: support vectors, the whole kernel, random Fourier features in its place,
Huber's loss, a fifth of trees mixed in; nor a scale for each column, or the dimensions of patterns.py as more columns.

  - Charts of 10 to 12 help, with weight LOW. A chart of 11.9 is never seen among those of 12 and up, so without them
    what looks like 12.0 to 12.5 comes out 0.4 too hard. The error for labels of 12 and up looks smaller without
    them, but only because there no chart can turn out to be easier than 12.
  - The easier the chart, the less its constant says (SPREAD), so hard ones count more.
  - What the errors flatter: strain.WEIGHTS, the curves and the settings here were chosen on the same charts. The weights
    fitted anew in each fold make it no worse (RMSE by less than 0.001); the rest only the songs set aside can tell.
  - An EXPERT chart has a lower constant than a MASTER chart with the same numbers, .9 at 11, .1 at 13 and next to nothing at 14,
    and converted charts look like EXPERT ones. So the kinds have terms of their own (terms()), and rate.py says what a MASTER
    chart would have. Official charts come out as well as without (RMSE .3510 for .3514), converted ones .2 higher at 13, .1 at 14.5.
    Leaving out the numbers that tell how official charts are written (long notes held by one hand, AIR DOWN, notes a stroke)
    does the same to converted charts and not more: it is one effect, not two.
  - Constants under 14.5 are not on one scale. With VERSE the game rated nearly all charts from 14.5 up anew and hardly any of those below, while
    new ones stand higher there than old ones with the same numbers. today() says by how much; rate.py adds it. Tried on the
    charts of a version by those before it, that takes the MAE from .267 to .223 on 2.50 and from .255 to .243 on 2.45, and
    the charts still stand .1 higher than it says: it goes up to the newest version, not beyond.
    So no constant may be from before VERSE where it was changed: take them from a table of the game as it is, and leave out
    songs that are gone from it. Training on the songs from VERSE on alone, a quarter of all, is worse (MAE .235 on them for .219).
"""
import os
for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(k, '1')
import argparse
import contextlib
import hashlib
import io
import json
import multiprocessing
import pickle
import sys
from collections import namedtuple
from pathlib import Path
import numpy as np
import rate
import scores
from c2s import load_c2s
from fingers import perform
from patterns import RELIABLE, dimensions
from settings import ROOT
from strain import features

HOME = ROOT / '.cache/ratings'
LEAST, LOW = 12.0, 0.3               # the charts it is for, and the weight of those from 10 to there
WIDTH, HEIGHT, LINE = 0.15, 2.0, 1.0   # of the kernel: exp(-WIDTH * mean square distance) * HEIGHT; the line's share
SPREAD = ((11, .42), (12.5, .42), (13.4, .40), (13.8, .28), (14.5, .20), (15.2, .13))   # how far off, by level: only the charts' weights hang on it
SHUFFLES, FOLDS, JOBS = 5, 10, 3
AT = [12, 12.5, 13, 13.5, 14, 14.5, 15, 15.5]
WALK, STAY, NEAR = 0.2, 0.1, 0.7     # of today(): how far the scale goes in ten versions, how far off it always was, and over how many levels alike
ANEW = 15                            # from here on the game has put old charts on today's scale (nearly so from 14.5 on)
Charts = namedtuple('Charts', 'names y group x raw info')   # x: features(), raw: dimensions(), a row a chart
FORK = multiprocessing.get_context('fork')   # (the workers read SHARED)


# ---- charts ----

def stamp(*modules): return hashlib.sha256(b''.join(Path(sys.modules[m].__file__).read_bytes() for m in modules)).hexdigest()[:12]


HANDS, CODE = stamp('fingers', 'hands', 'c2s'), stamp('c2s', 'fingers', 'hands', 'patterns', 'strain')   # now, not when it is asked for: they may be edited meanwhile


def played(name, path):
    """(chart, perf, whether they were kept): from perf/ if they are of the present hands and of this chart, else worked out."""
    kept = HOME / f'perf/{name}.pkl'
    if kept.exists():
        with open(kept, 'rb') as f:
            if pickle.load(f) == HANDS + hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]: return *pickle.load(f), True
    chart = load_c2s(path)
    return chart, perform(chart), False


def measured(job):
    name, path = job
    chart, perf, kept = played(name, path)
    return name, (features(chart, perf), dimensions(chart, perf)), kept


def charts(split, locked=False):
    """The open charts of 10 and up, those of LEAST and up first; the locked ones only if asked for."""
    shut = set(split['locked'])
    rows = {f"{r['id']}_{r['diff']}": r for r in json.loads((HOME / 'index.json').read_text(encoding='utf-8'))}
    names = [n for n in rows if n in split['group'] and (n in shut) == locked]
    names.sort(key=lambda n: rows[n]['constant'] < LEAST)
    cache = HOME / f'work/model/measured_{CODE}.pkl'
    known = pickle.loads(cache.read_bytes()) if cache.exists() else {}
    missing = [(n, rows[n]['path']) for n in names if n not in known]
    if missing:
        anew = 0
        with FORK.Pool(JOBS, os.nice, (10,)) as pool:
            for name, numbers, kept in pool.imap_unordered(measured, missing, 16): known[name] = numbers; anew += not kept
        if anew: print(f'{anew} of {len(missing)} charts played anew: perf/ has them by other hands, or not at all')
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(pickle.dumps(known))
    x, raw = (np.array([list(known[n][i].values()) for n in names]) for i in (0, 1))
    return Charts(names, np.array([rows[n]['constant'] for n in names]), np.array([split['group'][n] for n in names]), x, raw,
        {'columns': list(known[names[0]][0]), 'kinds': list(known[names[0]][1]), 'rows': [rows[n] for n in names]})


def folds(c, seed):
    """A fold for each chart, all charts of a song in one."""
    songs = sorted(set(c.group[c.y >= LEAST]))
    more = sorted(set(c.group) - set(songs))
    np.random.RandomState(seed).shuffle(songs)
    np.random.RandomState(seed + 1000).shuffle(more)
    at = {s: i % FOLDS for xs in (songs, more) for i, s in enumerate(xs)}
    return np.array([at[s] for s in c.group])


# ---- the model ----

def spread(level): return np.interp(level, *zip(*SPREAD))
def rows_weight(y): return np.where(y >= LEAST, 1.0, LOW)


def kinds_of(rows):
    """For each chart: is it an EXPERT (or ADVANCED) one, is it an ULTIMA one. No kind is told: as a MASTER chart."""
    kind = np.array([r.get('diff', 3) for r in rows])
    return np.c_[kind < 3, kind == 4].astype(float)


def releases(rows): return np.array([r.get('release', -1) for r in rows])


def terms(kinds, level):
    """The columns of kinds_of() as the regression takes them: a shift for each, that of EXPERT going evenly with the level (scaled)."""
    return np.c_[kinds, kinds[:, 0] * level]


def scaling(x, columns):
    x = np.maximum(x, 0)
    add = 0.1 * x.mean(0) + 1e-6
    log = np.log(x + add)
    return {'columns': list(columns), 'add': [float(f'{v:.6g}') for v in add], 'mean': np.round(log.mean(0), 5).tolist(),
        'sd': np.round(log.std(0) + 1e-5, 5).tolist()}


def scaled(x, m):
    """rate.scaled() of many charts."""
    return np.clip((np.log(np.maximum(x, 0) + m['add']) - m['mean']) / m['sd'], -rate.LIMIT, rate.LIMIT)


def solve(kernel, y, w, rounds=3):
    """Of a Gaussian process: the weight of each chart, and the mean. The noise is that of the level the model itself puts a chart at."""
    level = np.full(len(y), np.average(y, weights=w))
    for i in range(rounds):
        noise = (0.32 if i == 0 else spread(level)) ** 2 / w
        base = np.average(y, weights=1 / noise)
        c = np.linalg.solve(kernel + np.diag(np.broadcast_to(noise, len(y))), y - base)
        level = base + kernel @ c
    return c, base


def train(x, y, columns, w=None, kinds=None):
    """The model as rate.constant() reads it; and beside it, if the kinds of the charts are given (kinds_of()), what predict() takes for those."""
    m = scaling(x, columns)
    z, w = scaled(x, m), rows_weight(y) if w is None else w
    n = z.shape[1]
    g = 2 * WIDTH / n
    levels = np.array([k.startswith('level') for k in columns])
    share = HEIGHT * LINE ** 2 / max(1, levels.sum())
    bell = np.exp(-g / 2 * (z ** 2).sum(1))
    s = g * z @ z.T
    kernel = HEIGHT * np.outer(bell, bell) * (1 + s + s * s / 2) + share * z[:, levels] @ z[:, levels].T
    if kinds is not None: own = terms(kinds, z[:, list(columns).index('level')]); kernel += own @ own.T
    c, base = solve(kernel, y, w)
    a = HEIGHT * c * bell   # the sum over the charts, written out in powers of z
    square = g * g / 2 * (z.T * a) @ z
    square = np.triu(2 * square) - np.diag(np.diag(square))
    line = np.where(levels, share * z.T @ c, 0)
    m = {**m, 'width': float(f'{g / 2:.6g}'), 'base': round(float(base), 5), 'one': round(float(a.sum()), 5),
        'line': np.round(g * a @ z, 5).tolist(),
        'square': [np.round(r[i:], 5).tolist() for i, r in enumerate(square)], 'levels': np.round(line, 5).tolist()}
    return m if kinds is None else (m, own.T @ c)


def predict(m, x, kinds=None, own=None):
    """rate.constant() of many charts, all as MASTER charts; or with what train() gave for their kinds."""
    z = scaled(x, m)
    square = np.zeros((z.shape[1],) * 2)
    for i, r in enumerate(m['square']): square[i, i:] = r
    out = m['base'] + np.exp(-m['width'] * (z ** 2).sum(1)) * (m['one'] + z @ m['line'] + ((z @ square) * z).sum(1)) + z @ m['levels']
    return out if kinds is None else out + terms(kinds, z[:, m['columns'].index('level')]) @ own


# ---- today's scale ----

def today(guess, y, release, kinds, at=None):
    """How much higher than guess (from other charts) a chart of the newest version stands, by level: the misses y - guess, smoothed by a Gaussian
    process over the level and the versions. The table rate.today() reads. Without ULTIMA charts: their song tells no version of theirs."""
    at = np.array(at or [11.5, *AT[:AT.index(ANEW)]], float)
    use = (kinds[:, 1] == 0) & (release >= 0) & (guess >= 11) & (guess < 16)
    g, r, miss = guess[use], release[use].astype(float), (y - guess)[use]
    if not use.any(): return {'at': [*at.tolist(), ANEW], 'add': [0.0] * (len(at) + 1)}
    alike = lambda a, b: np.exp(-0.5 * ((a[:, None] - b) / NEAR) ** 2)
    walk = lambda a, b: STAY ** 2 + WALK ** 2 * (np.minimum(a[:, None], b) + 1) / 10
    c = np.linalg.solve(alike(g, g) * walk(r, r) + np.diag((1.15 * spread(g)) ** 2), miss)
    add = (alike(at, g) * walk(np.full(len(at), r.max()), r)) @ c
    return {'at': [*at.tolist(), ANEW], 'add': [*np.round(add, 3).tolist(), 0.0]}


# ---- how far off, and how unlike ----

def usual(x, y, m):
    """What the columns are at each level (parabolas), and how much they differ there."""
    z, t = scaled(x, m), np.c_[np.ones(len(y)), y - 13.5, (y - 13.5) ** 2]
    line = np.linalg.lstsq(t, z, rcond=None)[0]
    return {'columns': m['columns'], 'line': np.round(line.T, 4).tolist(), 'sd': np.round((z - t @ line).std(0), 4).tolist()}


def apart(u, x, about, m):
    """rate.unlike() of many charts: how far, and by the farthest column."""
    t = np.clip(about, 11, 16) - 13.5
    d = np.abs(scaled(x, m) - np.c_[np.ones(len(t)), t, t * t] @ np.array(u['line']).T) / u['sd']
    return np.sqrt((d ** 2).mean(1)), d.max(1)


def widths(guess, far, y):
    """The table for rate.interval(), from predictions of charts not trained on."""
    keep = guess >= AT[0] - 0.5
    guess, far, off = guess[keep], far[keep], np.abs(y - guess)[keep]
    near = [np.exp(-0.5 * ((guess - a) / 0.35) ** 2) for a in AT]
    error = [float((w * off).sum() / w.sum()) for w in near]
    out = {'levels': AT, 'error': np.round(error, 4).tolist(), 'most': 2.0, 'least': 0.6}
    r = off / np.interp(guess, AT, error)
    slope, start = np.polyfit(np.minimum(far, out['most']), r, 1)
    out |= {'at 0': round(float(start), 4), 'slope': round(float(slope), 4)}
    r = r / np.maximum(out['least'], start + slope * np.minimum(far, out['most']))
    return out | {'times': {str(p): round(float(np.quantile(r, min(1, p / 100 * (1 + 1 / len(r))))), 4) for p in (80, 50)}}


def half(s, share, guess, far):
    """rate.interval() of many charts."""
    return s['times'][share] * np.interp(guess, s['levels'], s['error']) * np.maximum(s['least'], s['at 0'] + s['slope'] * np.minimum(far, s['most']))


# ---- cross-validation ----

def one_fold(job):
    seed, k = job
    c = SHARED
    out = folds(c, seed) == k
    kinds = kinds_of(c.info['rows'])
    m, own = train(c.x[~out], c.y[~out], c.info['columns'], kinds=kinds[~out])
    guess = predict(m, c.x[out], kinds[out], own)
    return seed, out, guess, apart(usual(c.x[~out], c.y[~out], m), c.x[out], guess, m)


def cross(c):
    """Out of fold, a row a shuffle: predictions, how unlike the others each chart is, and by its farthest column."""
    global SHARED
    SHARED = c
    guess, far, one = (np.zeros((SHUFFLES, len(c.y))) for _ in range(3))
    with FORK.Pool(JOBS, os.nice, (10,)) as pool:
        for s, out, g, (f, o) in pool.imap_unordered(one_fold, [(s, k) for s in range(SHUFFLES) for k in range(FOLDS)]):
            guess[s, out], far[s, out], one[s, out] = g, f, o
    return guess, far, one


def rmse(e): return float(np.sqrt((e ** 2).mean()))
def bands(level): return [(a, (level >= a) & (level < a + 0.5)) for a in AT]


def report(c, guess, far, held):
    """What a chart not seen gets wrong. held: (half of the 80 % interval, of the 50 % one), made without the chart."""
    e, main = guess - c.y, c.y >= LEAST
    off = np.abs(e[:, main]).mean(0)
    luck = np.bincount(np.unique(c.group[main], return_inverse=True)[1], off - off.mean())
    print(f'{main.sum()} charts of {LEAST:g} and up: off by {off.mean():.3f} on average (± {np.sqrt((luck ** 2).sum()) / len(off):.3f}: other songs), '
        f'RMSE {np.mean([rmse(x[main]) for x in e]):.4f}, ' + ', '.join(f'within {d} {(np.abs(e[:, main]) < d).mean():.0%}' for d in (0.2, 0.3)))
    placed = guess >= rate.LOWEST
    print(f'charts it puts at {rate.LOWEST} and up, whatever they are: off by {np.abs(e[placed]).mean():.3f}, RMSE {rmse(e[placed]):.4f}, bias {e[placed].mean():+.3f}')
    print('by constant (what is lowest looks worse than it is, being cut off at 12):  ' + '  '.join(f'{a:g} {np.abs(e[:, k]).mean():.2f}' for a, k in bands(c.y) if k.any()))
    print('by prediction:                      charts  off by    RMSE    bias  in 80 %  in 50 %  80 % is')
    for a, k in bands(guess):
        if k.any(): print(f'  {a:4g} to {a + 0.5:4g}  {k.sum() / len(guess):28.0f}{np.abs(e[k]).mean():8.3f}{rmse(e[k]):8.3f}{e[k].mean():+8.3f}'
            f'{(np.abs(e) <= held[0])[k].mean():8.0%}{(np.abs(e) <= held[1])[k].mean():9.0%}     ±{held[0][k].mean():.2f}')
    place = guess >= LEAST
    cut = np.quantile(far[place], (0, .2, .4, .6, .8, .95, 1))
    print('in the 80 % interval, by how unlike the others (fifths, the last one split at 5 %): '
        + ' '.join(f'{(np.abs(e) <= held[0])[place & (far >= a) & (far <= b)].mean():.0%}' for a, b in zip(cut, cut[1:])))


def held(c, guess, far):
    """Half the intervals of each chart, their table made from the other folds."""
    out = np.zeros((2, *guess.shape))
    for s in range(len(guess)):
        f = folds(c, s)
        for k in range(FOLDS):
            t = widths(guess[s][f != k], far[s][f != k], c.y[f != k])
            for i, share in enumerate(('80', '50')): out[i, s, f == k] = half(t, share, guess[s][f == k], far[s][f == k])
    return out


def write(c, path):
    """Trains on all of c, checks that rate.py says the same, and writes rating.json. Gives what cross() gave."""
    guess, far, one = cross(c)
    kinds = kinds_of(c.info['rows'])
    m, _ = train(c.x, c.y, c.info['columns'], kinds=kinds)
    u = usual(c.x, c.y, m)
    ordinary = guess >= LEAST
    u |= {'far': round(float(np.quantile(far[ordinary], 0.99)), 3), 'one': round(float(np.quantile(one[ordinary], 0.99)), 2)}
    r = np.random.RandomState(3)   # numbers of no chart: what the training side makes of them, for the test
    fake = np.array([[float(f'{v:.6g}') for v in np.maximum(np.exp(m['mean'] + k * r.randn(len(m['sd'])) * m['sd']) - m['add'], 0)] for k in (0, 1, 1, 3)])
    table = {'constant': m, 'today': today(guess.mean(0), c.y, releases(c.info['rows']), kinds), 'check': {'numbers': fake.tolist(), 'constant': predict(m, fake).tolist()}, 'made up': rate.counted(), 'usual': u,
        'spread': widths(guess.ravel(), far.ravel(), np.tile(c.y, len(guess))),
        'scores': scores.fit([(float(y), dict(zip(c.info['kinds'], map(float, r)))) for y, r in zip(c.y, c.raw)], RELIABLE)}
    new = path.with_name(path.name + '.new')
    new.write_text(json.dumps(table, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    back = json.loads(new.read_text(encoding='utf-8'))['constant']
    worst = max(abs(rate.constant(rate.scaled(dict(zip(c.info['columns'], map(float, x))), back), back) - g) for x, g in zip(c.x[::20], predict(m, c.x[::20])))
    assert worst < 1e-6, worst
    new.replace(path)
    print(f'{path}: {path.stat().st_size / 1024:.0f} KB, trained on {(c.y >= LEAST).sum()} charts of {LEAST:g} and up and '
        f'{(c.y < LEAST).sum()} of 10 to {LEAST:g}; rate.py says the same to {worst:.0e}')
    return guess, far, one


# ---- the others ----

def others(c):
    """{name: (function(x, y, columns, info of the rows) -> function(x, info), weight of the charts under LEAST)}"""
    from lightgbm import LGBMRegressor
    from sklearn.svm import SVR
    cols = c.info['columns']

    def process(kernel, **k):
        def fit(x, y, w, more):
            m = scaling(x, cols); z = scaled(x, m); a, base = solve(kernel(z, z), y, w, **k)
            return lambda x, more: base + kernel(scaled(x, m), z) @ a
        return fit

    def full(a, b): return HEIGHT * np.exp(-WIDTH * np.maximum((a ** 2).sum(1)[:, None] + (b ** 2).sum(1) - 2 * a @ b.T, 0) / a.shape[1])
    def ridge(a, b): return HEIGHT * (10 + (a @ b.T + 0.25 * (a ** 2 - 1) @ (b ** 2 - 1).T) / a.shape[1])

    def waves(count, n=len(cols)):
        """Random Fourier features: the directions from random.Random, so that plain Python could make them again."""
        import random
        r = random.Random(1)
        way = np.array([[r.gauss(0, 1) for _ in range(count)] for _ in range(n)]) * (2 * WIDTH / n) ** .5
        both = lambda z: np.hstack([np.cos(z @ way), np.sin(z @ way)]) * (HEIGHT / count) ** .5
        return lambda a, b: both(a) @ both(b).T

    def shipped(x, y, w, more): m, own = train(x, y, cols, w, more[:, [2, 1]]); return lambda x, more: predict(m, x, more[:, [2, 1]], own)

    def plain(x, y, w, more): m = train(x, y, cols, w); return lambda x, more: predict(m, x)

    def huber(x, y, w, more):
        m = scaling(x, cols); z = scaled(x, m); k = full(z, z); v = w
        for _ in range(4): a, base = solve(k, y, v); v = w * np.minimum(1, 0.3 / np.maximum(np.abs(y - base - k @ a), 1e-9))
        return lambda x, more: base + full(scaled(x, m), z) @ a

    def svr(x, y, w, more): m = scaling(x, cols); f = SVR(C=3, gamma=WIDTH / len(cols), epsilon=.1).fit(scaled(x, m), y, w); return lambda x, more: f.predict(scaled(x, m))

    def trees(x, y, w, more):
        f = LGBMRegressor(n_estimators=700, learning_rate=.02, colsample_bytree=.15, num_leaves=16, min_child_samples=30, subsample=.7, subsample_freq=1,
            reg_lambda=5, verbose=-1, n_jobs=1).fit(x, y, w)
        return lambda x, more: f.predict(x)

    def mixed(x, y, w, more): a, b = shipped(x, y, w, more), trees(x, y, w, more); return lambda x, more: .8 * a(x, more) + .2 * b(x, more)

    def beside(which):
        """A shift for new songs and ULTIMA, which the charts are free to set."""
        def fit(x, y, w, more):
            m = scaling(x, cols); z = scaled(x, m); e = more[:, which]; a, base = solve(full(z, z) + e @ e.T, y, w)
            return lambda x, more: base + (full(scaled(x, m), z) + more[:, which] @ e.T) @ a
        return fit

    return {'the one here': (shipped, LOW), 'the same, EXPERT as MASTER': (plain, LOW), 'the same, no charts under 12': (shipped, 0), 'the same, those in full': (shipped, 1),
        'the whole kernel, no line': (process(full), LOW), 'one noise for all': (process(full, rounds=1), LOW), 'ridge, logs and squares': (process(ridge), LOW),
        'random features, 1000 pairs': (process(waves(1000)), LOW), 'random features, 3000 pairs': (process(waves(3000)), LOW), "Huber's loss": (huber, LOW),
        'support vectors': (svr, LOW), 'trees': (trees, LOW), 'here and a fifth trees': (mixed, LOW),
        'whole kernel, new songs': (beside([0]), LOW), 'whole kernel, new songs, ULTIMA': (beside([0, 1]), LOW)}


def other_fold(job):
    name, seed, k = job
    c, models, more = SHARED
    fit, low = models[name]
    f = folds(c, seed)
    use = (f != k if k is not None else c.y < 15) & ((c.y >= LEAST) | (low > 0))
    out = f == k if k is not None else c.y >= 15
    return name, seed, out, fit(c.x[use], c.y[use], np.where(c.y[use] >= LEAST, 1.0, low or 1.0), more[use])(c.x[out], more[out])


def compare(c):
    global SHARED
    ids = np.array([r['id'] for r in c.info['rows']])
    more = np.c_[ids >= np.quantile(ids[c.y >= LEAST], .9), kinds_of(c.info['rows'])[:, ::-1]].astype(float)   # new song, ULTIMA, EXPERT
    models = others(c)
    SHARED = c, models, more
    guess = {n: np.zeros((SHUFFLES, len(c.y))) for n in models}
    top = {}
    with FORK.Pool(JOBS, os.nice, (10,)) as pool:
        for n, s, out, g in pool.imap_unordered(other_fold, [(n, s, k) for n in models for s in range(SHUFFLES) for k in range(FOLDS)]): guess[n][s, out] = g
        for n, s, out, g in pool.imap_unordered(other_fold, [(n, 0, None) for n in models]): top[n] = g
    main, mine, high = c.y >= LEAST, guess['the one here'], c.y[c.y >= 15]
    placed = np.mean([g.mean(0) for g in guess.values()], 0) >= rate.LOWEST
    songs = np.unique(c.group, return_inverse=True)[1]
    square = {n: ((g - c.y) ** 2).mean(0) for n, g in guess.items()}

    def against(n, which):
        d = np.bincount(songs[which], (square[n] - square['the one here'])[which])
        theirs, mine = (np.sqrt(square[k][which].mean()) for k in (n, 'the one here'))
        return f'{theirs:.4f} {1e4 * (theirs - mine):+5.0f} (z {d.sum() / np.sqrt((d ** 2).sum() + 1e-12):+.1f})'
    print(f'RMSE, and against the one here in 1/10000 (z: songs as units); the charts all models together put at {rate.LOWEST} and up are the fair ones. '
        'Last: trained below 15 only, on charts of 15 and up')
    for n in models:
        order = np.corrcoef(np.argsort(np.argsort(top[n])), np.argsort(np.argsort(high)))[0, 1]
        print(f'{n:32s} labels of 12 and up {against(n, main)}   put at {rate.LOWEST} and up {against(n, placed)}   '
            f'above: bias {(top[n] - high).mean():+.2f}, order {order:.2f}, slope {np.polyfit(high, top[n], 1)[0]:.2f}')
    # What choosing flatters: the best on half of the songs, judged on the other half.
    r, mine, theirs, first = np.random.RandomState(0), [], [], []
    for _ in range(400):
        a = r.rand(songs.max() + 1)[songs] < .5
        best = min(models, key=lambda n: square[n][placed & a].mean())
        e = [np.sqrt(square[best][placed & h].mean()) - np.sqrt(square['the one here'][placed & h].mean()) for h in (a, ~a)]
        mine.append(e[0]); theirs.append(e[1]); first.append(best)
    print(f'the best on half of the songs beats the one here by {-1e4 * np.mean(mine):.0f} there and by {-1e4 * np.mean(theirs):.0f} on the other half; '
        'most often it is ' + ', '.join(f'{n} ({first.count(n) / 4:.0f} %)' for n in sorted(set(first), key=lambda n: -first.count(n))[:3]))


def ahead(c, last=2):
    """today() on what it is for: each of the last versions, by a model that knows only those before."""
    kinds, release = kinds_of(c.info['rows']), releases(c.info['rows'])
    for v in sorted(set(release))[-last:]:
        before, now = release < v, (release == v) & (kinds[:, 1] == 0)
        b = Charts(c.names, c.y[before], c.group[before], c.x[before], c.raw[before], {**c.info, 'rows': [r for r, k in zip(c.info['rows'], before) if k]})
        guess = cross(b)[0].mean(0)
        m, own = train(b.x, b.y, b.info['columns'], kinds=kinds[before])
        plain = predict(m, c.x[now], kinds[now], own)
        table = today(guess, b.y, release[before], kinds[before])
        moved = np.array([rate.today(g, table) for g in plain])
        placed, y = plain >= LEAST, c.y[now]
        print(f'version {v}, {placed.sum()} charts put at {LEAST:g} and up by those before it: ' + ', '.join(
            f'{name} bias {(g - y)[placed].mean():+.3f}, off by {np.abs(g - y)[placed].mean():.3f}' for name, g in (('without today()', plain), ('with it', moved))))


# ---- the songs set aside ----

def looked(told): return json.loads(told.read_text(encoding='utf-8')) if told.exists() else {}


def final(split, path, told):
    """Once: how far off on the songs set aside, then the model on all charts. `told` keeps what was said, and whether it was finished."""
    before = looked(told)
    if before.get('written'): sys.exit(f'{told} says what came of it; it is only honest once')
    note = lambda **x: told.write_text(json.dumps(x, ensure_ascii=False) + '\n', encoding='utf-8')
    c = charts(split)
    if not before:
        print('without them, which tries all there is to do:')
        write(c, path)
        note()
        t, new = json.loads(path.read_text(encoding='utf-8')), charts(split, True)
        g = predict(t['constant'], new.x)
        f, _ = apart(t['usual'], new.x, g, t['constant'])
        with contextlib.redirect_stdout(io.StringIO()) as said:
            print(f'trained on {len(c.y)} charts, tried on {len(new.y)} of {len(set(new.group))} songs set aside:')
            report(new, g[None], f[None], np.array([half(t['spread'], share, g, f)[None] for share in ('80', '50')]))
        before = {'said': said.getvalue()}
        note(**before)
        print(before['said'], end='')
    else: print(f'{told} says what came of it; what is left is to train on all of them'); new = charts(split, True)
    both = Charts(c.names + new.names, *(np.concatenate([a, b]) for a, b in zip(c[1:5], new[1:5])), {**c.info, 'rows': c.info['rows'] + new.info['rows']})
    print('now on all of them:')
    out = write(both, path)
    note(**before, written=True)
    return both, out


def main():
    global JOBS
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--compare', action='store_true', help='the other models too')
    ap.add_argument('--final', action='store_true', help='try it on the songs set aside, once, then train on all')
    ap.add_argument('--split', type=Path, default=HOME / 'split.json'); ap.add_argument('--out', type=Path, default=rate.MODEL)
    ap.add_argument('--jobs', type=int, default=JOBS, help=f'processes (default {JOBS})')
    a = ap.parse_args()
    JOBS, split, told = a.jobs, json.loads(a.split.read_text(encoding='utf-8')), a.split.with_name(a.split.stem + '_final.json')
    if a.final: c, (guess, far, _) = final(split, a.out, told)
    else:
        if looked(told).get('written'): split['locked'] = []; print(f'the songs set aside were looked at ({told.name}): they are among the others now')
        c = charts(split)
        if a.compare: compare(c); ahead(c)
        guess, far, _ = write(c, a.out)
    print('on charts not seen (folds by song):')
    report(c, guess, far, held(c, guess, far))


if __name__ == '__main__':
    main()
