"""Compatibility entry point; the reviewed builder now lives in the source repository."""
import argparse
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser(add_help=False)
parser.add_argument("--source", required=True, type=Path)
args, _ = parser.parse_known_args()
builder = args.source.resolve() / ".github/scripts/wiki_sync.py"
if not builder.is_file():
    raise SystemExit("Update the source checkout: .github/scripts/wiki_sync.py is required.")
options = sys.argv[1:]
if "--wiki" not in options:
    options += ["--wiki", str(Path(__file__).resolve().parent.parent)]
raise SystemExit(subprocess.call([sys.executable, str(builder), *options]))
