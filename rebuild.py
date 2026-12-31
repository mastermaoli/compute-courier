"""Run from a fresh empty output directory with Python 3 and Blender 5.3.1."""
import os, shutil, subprocess, sys
from pathlib import Path

here=Path(__file__).resolve().parent
work=Path.cwd()
if any(work.iterdir()):
    sys.exit("Choose an empty output directory.")
blender=shutil.which(os.environ.get('BLENDER','blender'))
if not blender:
    sys.exit("Set BLENDER to the path of the Blender executable.")
for file in here.rglob('*.py'):
    to=work/file.relative_to(here)
    to.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(file,to)
def run(*args):
    subprocess.run([blender,'--background','--factory-startup','--disable-autoexec','--python-exit-code','1',*args],check=True)
Path('source').mkdir()
run('-P','v2/build.py')
run('v2/Courier-v2.blend','-P','v3/build.py')
run('v3/Maoli-V3.blend','-P','v4/motion.py')
run('v4/Maoli-B-motion.blend','-P','v5/neck.py')
shutil.copyfile('v5/Maoli-B-V5.blend','source/Maoli-B-V5.blend')
run('v2/Courier-v2.blend','-P','base.py','-P','courier.py')
run('Courier-v6.blend','-o',str(work/'beauty-####'),'-f','589')
if '--wire' in sys.argv:
    run('Courier-v6.blend','-P','wire.py')
