"""Rebuild index.html and en.html.

Usage (from the repo root):  python _src/build.py

1. build_base.py writes the base pages (real company info) to a temp folder.
2. sample_ko.py / sample_en.py add the sample sections (marked 예시 / Sample)
   and write the final pages to the repo root.
When real content is ready, edit build_base.py and drop the sample step.
"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
with tempfile.TemporaryDirectory() as tmp:
    run = lambda *a: subprocess.run([sys.executable, *a], check=True)
    run(os.path.join(HERE, 'build_base.py'), tmp)
    run(os.path.join(HERE, 'sample_ko.py'), os.path.join(tmp, 'index.html'), os.path.join(ROOT, 'index.html'))
    run(os.path.join(HERE, 'sample_en.py'), os.path.join(tmp, 'en.html'), os.path.join(ROOT, 'en.html'))
