import sys; sys.path.insert(0, "tools")
from cizim import *

# Afetlerin etki alanı (dar/geniş) ve oluşum hızına (hızlı/yavaş) göre dağılımı: 2x2 tablo.
fig, ax = sekil(6.5, 6.0)
ax.set_xlim(0, 2); ax.set_ylim(0, 2); ax.axis("off"); ax.set_aspect("auto")
kutular = {
    (0, 1): ("Dar alan, hızlı", YESIL_ACIK, YESIL, "Kütle hareketleri\nSel ve taşkın\nÇığ\nBina yangınları\nSanayi kazaları\nMaden kazaları"),
    (1, 1): ("Geniş alan, hızlı", KIRMIZI_ACIK, KIRMIZI, "Deprem, tsunami\nVolkanizma\nŞiddetli rüzgârlar\nOrman yangınları\nSalgınlar\nBöcek istilası"),
    (0, 0): ("Dar alan, yavaş", "#f4f3ef", SOLUK, "Bu tabloda\nörnek yok"),
    (1, 0): ("Geniş alan, yavaş", SARI_ACIK, SARI, "Kuraklık\nErozyon\nKıtlık"),
}
for (x, y), (baslik, zemin, renk, metin) in kutular.items():
    ax.add_patch(patches.FancyBboxPatch((x + 0.04, y + 0.04), 0.92, 0.92, boxstyle="round,pad=0,rounding_size=0.05",
                                        fc=zemin, ec=renk, lw=1.4))
    ax.text(x + 0.5, y + 0.87, baslik, ha="center", va="top", fontsize=13, weight="bold", color=renk)
    ax.text(x + 0.5, y + 0.74, metin, ha="center", va="top", fontsize=12, color=YAZI, linespacing=1.3)
kaydet(fig, __file__)
