"""Shared paths for the hand-draw tools. ROOT = the Godot project (env DIVIN_ROOT, default: three levels up)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('DIVIN_ROOT', os.path.abspath(os.path.join(HERE, '..', '..', '..')))
OUT = os.environ.get('HD_OUT', os.path.join(HERE, '_out'))           # built sheets (gitignored scratch)
PREV = os.environ.get('HD_PREV', os.path.join(HERE, '_preview'))     # boards and gifs for review
CRE = os.path.join(ROOT, 'assets', 'creatures', 'freshwater')
ENV = os.path.join(ROOT, 'assets', 'environments', 'freshwater')
for d in (OUT, PREV): os.makedirs(d, exist_ok=True)
