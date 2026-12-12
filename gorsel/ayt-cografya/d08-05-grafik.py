import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, soru 5: M ülkesinde çalışan nüfusun sektörlere dağılımı ve buğday verimi (varsayımsal veri)
yil = ["1970", "1990", "2010", "2022"]
tarim = [58, 36, 14, 5]; sanayi = [17, 27, 30, 27]; hizmet = [25, 37, 56, 68]
verim = [160, 270, 430, 560]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6, 7.2), gridspec_kw={"height_ratios": [1.25, 1]})
x = np.arange(4); w = 0.55
alt = np.zeros(4)
for deger, renk, ad, yazi in ((tarim, SARI, "Tarım", "white"), (sanayi, MAVI, "Sanayi", "white"), (hizmet, YESIL_ACIK, "Hizmet", YAZI)):
    ax1.bar(x, deger, w, bottom=alt, color=renk, label=ad, edgecolor="white", linewidth=0.8)
    for i, d in enumerate(deger):
        if d >= 9:
            ax1.text(x[i], alt[i] + d/2, f"%{d}", ha="center", va="center", fontsize=11, color=yazi)
        else:
            ax1.text(x[i] + w/2 + 0.04, alt[i] + d/2, f"%{d}", ha="left", va="center", fontsize=11, color=SARI)
    alt += np.array(deger)
ax1.set_xticks(x, yil); ax1.set_ylim(0, 100); ax1.set_yticks([0, 25, 50, 75, 100])
ax1.set_ylabel("Çalışan nüfus (%)")
ax1.set_title("Çalışan nüfusun sektörlere dağılımı", fontsize=13, loc="left")
for s in ("top", "right"): ax1.spines[s].set_visible(False)
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, frameon=False, fontsize=11)

ax2.plot(x, verim, color=SARI, marker="o", markersize=7)
for i, v in enumerate(verim):
    ax2.text(x[i], v + 35, str(v), ha="center", va="bottom", fontsize=11)
ax2.set_xticks(x, yil); ax2.set_xlim(-0.5, 3.5); ax2.set_ylim(0, 700); ax2.set_yticks([0, 200, 400, 600])
ax2.set_ylabel("kg/dekar")
ax2.set_title("Buğday verimi", fontsize=13, loc="left")
ax2.grid(True, axis="y", color=CIZGI, linewidth=0.6, alpha=0.7); ax2.set_axisbelow(True)
for s in ("top", "right"): ax2.spines[s].set_visible(False)
fig.tight_layout(h_pad=2.2)
kaydet(fig, __file__)
