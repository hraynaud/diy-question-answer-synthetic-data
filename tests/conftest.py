import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # lets tests import fakes and reference
import os

os.environ.setdefault("MPLBACKEND", "Agg")
