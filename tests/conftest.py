import sys
from pathlib import Path

# The app imports its modules relative to the app/ folder (e.g. "from core...").
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))
