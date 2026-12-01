import sys; sys.path.insert(0, "tools")
from cizim import *
import importlib.util, pathlib

# Alıştırma soru 11: X balon joje, Y büret, Z ayırma hunisi (yalnızca harflerle).
_s = importlib.util.spec_from_file_location("cam", pathlib.Path(__file__).with_name("01-04-cam-malzemeler.py"))
cam = importlib.util.module_from_spec(_s); _s.loader.exec_module(cam)

fig, ax = sekil(4.6, 3.0)
ax.set_aspect("equal"); ax.axis("off")
for i, (f, ad) in enumerate([(cam.balon_joje, "X"), (cam.buret, "Y"), (cam.ayirma_hunisi, "Z")]):
    x = 0.9 + 1.9 * i
    f(ax, x)
    ax.text(x, -0.15, ad, ha="center", va="top", fontsize=14, fontweight="bold", color=YAZI)
ax.set_xlim(0, 5.6); ax.set_ylim(-0.7, 2.5)
kaydet(fig, __file__)
