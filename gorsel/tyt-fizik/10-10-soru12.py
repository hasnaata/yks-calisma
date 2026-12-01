import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 12: bir camın kırılma indisinin dalga boyuyla değişimi (Cauchy yaklaşımı n = 1,5046 + 4200/λ², λ nm).
# λ = 400 nm (mor) → n ≈ 1,531; λ = 700 nm (kırmızı) → n ≈ 1,513.
lam = np.linspace(400, 700, 200); n = 1.5046 + 4200 / lam**2
fig, ax = sekil(5.4, 3.4)
ax.plot(lam, n, color=MAVI)
for x, ad, renk in ((400, "mor", "#8e3cc4"), (700, "kırmızı", KIRMIZI)):
    y = 1.5046 + 4200 / x**2
    ax.plot(x, y, "o", color=renk, markersize=8, zorder=5)
    ax.text(x + (12 if x == 400 else 0), y + (0.0012 if x == 400 else -0.0035), ad, color=renk, fontsize=12, ha="left" if x == 400 else "center")
ax.set_xlim(380, 720); ax.set_ylim(1.505, 1.537)
ax.set_xlabel("dalga boyu, λ (nm)"); ax.set_ylabel("kırılma indisi, n")
ax.set_yticks([1.51, 1.52, 1.53]); ax.set_yticklabels(["1,51", "1,52", "1,53"])
ax.set_xticks([400, 500, 600, 700])
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(True, color=CIZGI, lw=0.6, alpha=0.7)
print(1.5046 + 4200 / 400**2, 1.5046 + 4200 / 700**2)
kaydet(fig, __file__)
