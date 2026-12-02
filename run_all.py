import subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
scripts = [
    'demo_compress.py',
    'demo_summarize.py',
    'demo_extract.py',
    'demo_classify.py',
    'demo_toolcall.py',
]

for s in scripts:
    print(f'== {s} ==')
    p = subprocess.run([sys.executable, str(ROOT / s)], cwd=ROOT, text=True, capture_output=True)
    sys.stdout.write(p.stdout)
    if p.stderr:
        sys.stderr.write(p.stderr)
    if p.returncode != 0:
        print(f'FAILED {s} exit={p.returncode}')
        sys.exit(p.returncode)

print('outputs:')
for p in sorted((ROOT / 'outputs').glob('*.json')):
    print(p)
