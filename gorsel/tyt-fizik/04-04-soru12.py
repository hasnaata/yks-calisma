import sys; sys.path.insert(0, "tools"); sys.path.insert(0, "gorsel/tyt-fizik")
from cizim import *
import importlib; baraj = importlib.import_module("04-04-baraj").baraj

fig, ax = sekil(5.5, 5.4)
baraj(ax, 40, "40 m")
kaydet(fig, __file__)
