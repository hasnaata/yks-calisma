import sys; sys.path.insert(0, "tools")
from cizim import *
import importlib.util, pathlib

# Alıştırma soru 9: iki seyreltme düzeneği, doğru/yanlış işareti olmadan.
_s = importlib.util.spec_from_file_location("seyreltme", pathlib.Path(__file__).with_name("01-04-seyreltme.py"))
sey = importlib.util.module_from_spec(_s); _s.loader.exec_module(sey)
kaydet(sey.ciz(soru=True), __file__)
