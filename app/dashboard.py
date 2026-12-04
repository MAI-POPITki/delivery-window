"""Primary dashboard of the Lena northern-supply case."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from app.northern_supply_view import render
render()
