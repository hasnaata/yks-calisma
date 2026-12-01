import sys; sys.path.insert(0, "tools")
from cizim import *
import importlib.util, pathlib

# Alıştırma soru 2: etiketsiz tek tehlike işareti (toksik).
_s = importlib.util.spec_from_file_location("isaret", pathlib.Path(__file__).with_name("01-04-tehlike-isaretleri.py"))
isaret = importlib.util.module_from_spec(_s); _s.loader.exec_module(isaret)

fig, ax = sekil(2.0, 2.0)
ax.set_aspect("equal"); ax.axis("off")
isaret.toksik(ax, 0, 0)
ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15)
kaydet(fig, __file__)
