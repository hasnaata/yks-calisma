import sys; sys.path.insert(0, "tools")
from cizim import *
import importlib.util, pathlib

# Alıştırma soru 4: I, II, III olarak numaralanmış üç tehlike işareti (yanıcı, korozif, oksitleyici).
_s = importlib.util.spec_from_file_location("isaret", pathlib.Path(__file__).with_name("01-04-tehlike-isaretleri.py"))
isaret = importlib.util.module_from_spec(_s); _s.loader.exec_module(isaret)

fig, ax = sekil(5.4, 2.2)
ax.set_aspect("equal"); ax.axis("off")
for i, (f, ad) in enumerate([(isaret.yanici, "I"), (isaret.korozif, "II"), (isaret.oksitleyici, "III")]):
    x = 1.2 + 2.6 * i
    f(ax, x, 0)
    ax.text(x, -1.25, ad, ha="center", va="top", fontsize=14, fontweight="bold", color=YAZI)
ax.set_xlim(0, 7.6); ax.set_ylim(-1.75, 1.1)
kaydet(fig, __file__)
