import sys; sys.path.insert(0, "tools")
from cizim import *

# Öz ısılar, cal/(g·°C), 25 °C ve 1 atm (J/(kg·K) değeri / 4186)
veri = [("Su", 1.00), ("Alüminyum", 0.215), ("Demir", 0.107), ("Bakır", 0.092),
        ("Gümüş", 0.056), ("Cıva", 0.033), ("Altın", 0.031)]
fig, ax = sekil(5.6, 3.8)
adlar = [a for a, _ in veri][::-1]; deg = [d for _, d in veri][::-1]
renk = [MAVI if a == "Su" else SARI for a in adlar]
ax.barh(adlar, deg, color=renk, height=0.62)
for i, d in enumerate(deg):
    ax.text(d + 0.02, i, f"{d:.3f}".rstrip("0").rstrip(".").replace(".", ",") if d < 1 else "1,00",
            va="center", fontsize=12, color=YAZI)
ax.set_xlim(0, 1.18); ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
ax.set_xticklabels(["0", "0,25", "0,50", "0,75", "1,00"])
ax.set_xlabel("Öz ısı (cal/g·°C)")
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, axis="x", color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
kaydet(fig, __file__)
