"""Import a new local generator snapshot, retaining the prior one for rollback."""
from pathlib import Path
import shutil
import sys
import tempfile
from stage import STARTUP

source = Path(sys.argv[1]).expanduser().resolve()
here = Path.cwd()
if not source.is_dir() or source in here.parents or source == here or here in source.parents:
    raise SystemExit('Choose a separate StartApplication1/gen directory')
if not STARTUP.issubset({p.name for p in source.rglob('*') if p.is_file()}):
    raise SystemExit('Startup files missing. Current gen/ unchanged.')
if any(p.is_symlink() for p in source.rglob('*')):
    raise SystemExit('Symlinks in source tree. Current gen/ unchanged.')
backup = Path(tempfile.mkdtemp(dir='.',prefix='.local-gen-'))
shutil.copytree(source,backup/'incoming',ignore=shutil.ignore_patterns('.DS_Store'))
Path('gen').rename(backup/'previous')
try:
    (backup/'incoming').rename('gen')
except OSError:
    (backup/'previous').rename('gen')
    raise
print(f'Updated gen/. Previous snapshot: {backup}/previous. Run make clean, then make -j6 check.')
