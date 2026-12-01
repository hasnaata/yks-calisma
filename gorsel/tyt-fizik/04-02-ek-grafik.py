import sys; sys.path.insert(0, "tools")
from cizim import *

# Solda: 2 kg kütleli cismin kinetik enerjisi–hız grafiği (parabol).
# Sağda: 2 m/s hızla giden cisimlerin kinetik enerjisi–kütle grafiği (doğru).
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.3))
for ax in (a1, a2):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
v = np.linspace(0, 4, 100)
a1.plot(v, 0.5 * 2 * v**2, color=MAVI)
for vv in (1, 2, 4):
    e = 0.5 * 2 * vv**2
    a1.plot(vv, e, "o", color=MAVI, markersize=6)
    a1.plot([vv, vv], [0, e], ls=":", color=SOLUK, lw=1); a1.plot([0, vv], [e, e], ls=":", color=SOLUK, lw=1); a1.text(vv + 0.12, e - 0.9, f"{e:g} J", fontsize=10, color=MAVI) if vv < 4 else a1.text(vv - 0.12, e + 0.5, "16 J", fontsize=10, color=MAVI, ha="right")
a1.set_xlim(0, 4.4); a1.set_ylim(0, 18); a1.set_xticks([0, 1, 2, 3, 4]); a1.set_yticks([0, 4, 8, 12, 16])
a1.set_xlabel("v (m/s)"); a1.set_ylabel("Eₖ (J)")
a1.set_title("m = 2 kg", fontsize=12, color=MAVI)
m = np.linspace(0, 4, 10)
a2.plot(m, 0.5 * m * 4, color=YESIL)
for mm in (1, 2, 4):
    e = 0.5 * mm * 4
    a2.plot(mm, e, "o", color=YESIL, markersize=6)
    a2.plot([mm, mm], [0, e], ls=":", color=SOLUK, lw=1); a2.plot([0, mm], [e, e], ls=":", color=SOLUK, lw=1)
a2.set_xlim(0, 4.4); a2.set_ylim(0, 18); a2.set_xticks([0, 1, 2, 3, 4]); a2.set_yticks([0, 2, 4, 8, 12, 16])
a2.set_xlabel("m (kg)"); a2.set_ylabel("Eₖ (J)")
a2.set_title("v = 2 m/s", fontsize=12, color=YESIL)
fig.tight_layout(w_pad=2)
kaydet(fig, __file__)
