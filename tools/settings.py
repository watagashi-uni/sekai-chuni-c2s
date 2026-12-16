"""Where things are, and what local.json (not committed; local.example.json) says."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHARTS = ROOT / 'charts'             # what build.py writes; not committed
SONGS = ROOT / 'songs'
PICTURES = ROOT / 'docs/charts'      # each chart as a picture, and versions.json: of which version
SCORES = ROOT / '.cache/scores'      # PJSK's charts, .sus and .json; not committed
VERSIONS = ROOT / '.cache/versions'  # every chart build.py ever wrote here, by its hash
NAME = re.compile(r'(\d{4,})_(easy|normal|hard|expert|master|append)')


def digest(data):
    """The version of a chart: in the published index, in file names, in a list of marks."""
    return hashlib.sha256(data).hexdigest()[:16]


def local():
    path = ROOT / 'local.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
