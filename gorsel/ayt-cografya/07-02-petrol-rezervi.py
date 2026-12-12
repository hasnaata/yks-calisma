import sys; sys.path.insert(0, "tools")
from cizim import *

# 2023 yılı bölgelere göre kanıtlanmış ham petrol rezervi (milyar varil). Kaynak: OPEC 2024, MEBİ konu özeti haritası.
veri = [("Orta Doğu", 836.1, 48.3), ("Orta ve Güney Amerika", 325.1, 18.8), ("Kuzey Amerika", 238.7, 13.7),
        ("Avrasya-Rusya", 144.7, 8.4), ("Afrika", 125.3, 7.2), ("Asya Pasifik", 47.6, 2.8), ("Avrupa", 14.3, 0.8)]
veri = veri[::-1]
fig, ax = sekil(6.2, 3.8)
adlar = [v[0] for v in veri]; deger = [v[1] for v in veri]
renk = [MAVI if v[0] == "Orta Doğu" else "#9db8e3" for v in veri]
ax.barh(adlar, deger, color=renk, height=0.62)
for i, (ad, d, y) in enumerate(veri):
    ax.text(d + 12, i, f"%{str(y).replace('.', ',')}", va="center", fontsize=11, color=YAZI)
ax.set_xlim(0, 980)
ax.set_xlabel("Milyar varil")
ax.tick_params(axis="y", labelsize=11)
for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
kaydet(fig, __file__)
