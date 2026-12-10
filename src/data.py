import hashlib
import io
import json
import urllib.request
import zipfile
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    'raisin': 'https://archive.ics.uci.edu/static/public/850/raisin.zip',
    'voting': 'https://archive.ics.uci.edu/static/public/105/congressional+voting+records.zip',
    'german': 'https://archive.ics.uci.edu/static/public/144/statlog+german+credit+data.zip'
}


def load(name):
    raw = ROOT / 'data' / 'raw'
    raw.mkdir(parents=True, exist_ok=True)
    path = raw / (name + '.zip')
    if not path.exists():
        urllib.request.urlretrieve(SOURCES[name], path)
    blob = path.read_bytes()
    (raw / (name + '.source.json')).write_text(json.dumps(dict(url=SOURCES[name], sha256=hashlib.sha256(blob).hexdigest()), indent=2))
    z = zipfile.ZipFile(io.BytesIO(blob))
    if name == 'raisin':
        if not any(n.endswith('.xlsx') for n in z.namelist()):
            nested = next(n for n in z.namelist() if n.endswith('.zip'))
            z = zipfile.ZipFile(io.BytesIO(z.read(nested)))
        file = next(n for n in z.namelist() if n.endswith('.xlsx') and not n.startswith('__MACOSX'))
        df = pd.read_excel(z.open(file))
        y = (df.iloc[:,-1].astype(str).str.lower() == 'besni').astype(int).to_numpy()
        x = df.iloc[:,:-1].copy()
        numeric = list(x.columns)
    elif name == 'voting':
        file = next(n for n in z.namelist() if n.endswith('house-votes-84.data'))
        df = pd.read_csv(z.open(file), header=None)
        y = (df[0] == 'republican').astype(int).to_numpy()
        x = df.iloc[:,1:].copy()
        x.columns = ['vote_%02d' % i for i in range(1,17)]
        numeric = []
    else:
        file = next(n for n in z.namelist() if n.endswith('german.data'))
        df = pd.read_csv(z.open(file), sep=r'\s+', header=None)
        y = (df[20] == 2).astype(int).to_numpy()
        x = df.iloc[:,:20].copy()
        x.columns = ['A%d' % i for i in range(1,21)]
        numeric = ['A2','A5','A8','A11','A13','A16','A18']
    expected = {'raisin': (900,7), 'voting': (435,16), 'german': (1000,20)}
    if x.shape != expected[name] or set(np.unique(y)) != {0,1}:
        raise ValueError('Unexpected dataset schema or labels: '+name)
    return x, y, numeric


def descriptions(x, numeric, unknown='omit'):
    cat = [c for c in x.columns if c not in numeric]
    sets = [frozenset(str(c)+'='+str(row[c]) for c in cat if unknown != 'omit' or str(row[c]) != '?')
            for _,row in x.iterrows()]
    return x[numeric].to_numpy(dtype=float), sets
