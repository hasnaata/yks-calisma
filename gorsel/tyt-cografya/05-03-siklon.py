import sys; sys.path.insert(0, "tools")
from cizim import *

# Kuzey yarım kürede alçak basınç (siklon) ve yüksek basınç (antisiklon), üstten görünüş.
# Rüzgârlar sağa saptığı için siklonda hava saat yönünün tersine merkeze, antisiklonda saat yönünde dışarı akar.
fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.5))
for ax, ad, renk, acik, ice in ((axs[0], "AB", KIRMIZI, KIRMIZI_ACIK, True), (axs[1], "YB", MAVI, MAVI_ACIK, False)):
    ax.add_patch(patches.Circle((0, 0), 0.55, fc=acik, ec=renk, lw=1.6))
    ax.text(0, 0, ad, ha="center", va="center", fontsize=16, weight="bold", color=renk)
    for t in range(0, 360, 60):
        if ice:   # dıştan içe, açı artarak (saat yönünün tersi)
            a0, a1, r0, r1 = t, t + 55, 1.55, 0.7
        else:     # içten dışa, açı azalarak (saat yönü)
            a0, a1, r0, r1 = t, t - 55, 0.7, 1.55
        p0 = (r0 * np.cos(np.radians(a0)), r0 * np.sin(np.radians(a0)))
        p1 = (r1 * np.cos(np.radians(a1)), r1 * np.sin(np.radians(a1)))
        ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.8, mutation_scale=13,
                    connectionstyle=f"arc3,rad={0.25 if ice else -0.25}"))
    ax.set_xlim(-1.8, 1.8); ax.set_ylim(-2.25, 1.8); ax.set_aspect("equal"); ax.axis("off")
axs[0].text(0, -1.85, "Siklon: merkeze doğru,\nsaat yönünün tersine", ha="center", va="top", fontsize=11, color=KIRMIZI)
axs[1].text(0, -1.85, "Antisiklon: dışarı doğru,\nsaat yönünde", ha="center", va="top", fontsize=11, color=MAVI)
fig.subplots_adjust(wspace=0.05)
kaydet(fig, __file__)
