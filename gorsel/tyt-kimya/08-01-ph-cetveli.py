import sys; sys.path.insert(0, "tools")
from cizim import *
from matplotlib.colors import LinearSegmentedColormap

# 25 °C'de pH cetveli (yukarıda 0, aşağıda 14) ve günlük maddelerin yaklaşık pH değerleri (MEBİ konu özeti tablosu).
fig, ax = sekil(5.6, 6.6)
ax.axis("off")
renk = LinearSegmentedColormap.from_list("ph", [KIRMIZI, "#f2b8b0", "#f4f4f4", "#b9cdf0", MAVI])
ax.imshow(np.linspace(0, 1, 200).reshape(-1, 1), extent=(0, 0.7, 14, 0), cmap=renk, aspect="auto", zorder=1)
ax.add_patch(patches.Rectangle((0, 0), 0.7, 14, fill=False, ec=SOLUK, lw=1.2, zorder=2))
for t in range(15):
    ax.plot([-0.08, 0], [t, t], color=SOLUK, lw=1)
    ax.text(-0.15, t, str(t), ha="right", va="center", fontsize=11, color=SOLUK)
ax.plot([0, 0.7], [7, 7], color=YAZI, lw=2, zorder=3)

maddeler = [(1.5, "Mide öz suyu", "1,0–2,0"), (2.2, "Limon suyu", "2,0–2,4"), (2.8, "Turşu suyu", "2,8"),
            (3.0, "Sirke", "3,0"), (3.5, "Gazoz", "3,5"), (7.0, "Saf su", "7"),
            (9.0, "Kabartma tozu (suda)", "9,0"), (10.0, "Sabunlu su", "9,0–11,0"), (11.5, "Amonyak (suda)", "11,5"), (13.0, "Lavabo açıcı", "13")]
yazi_y = [0.9, 1.9, 2.9, 3.9, 4.9, 7.0, 8.6, 9.8, 11.0, 12.6]
for (p, ad, deger), y in zip(maddeler, yazi_y):
    r = KIRMIZI if p < 7 else (MAVI if p > 7 else YAZI)
    ax.plot([0.7, 1.0], [p, p], color=r, lw=1.6)
    ax.plot([1.0, 1.2], [p, y], color=CIZGI, lw=1)
    ax.text(1.28, y, f"{ad}  ", ha="left", va="center", fontsize=12, color=YAZI)
    ax.text(4.35, y, deger, ha="right", va="center", fontsize=12, color=r, fontweight="bold")

ax.text(-0.9, 3.5, "asidik", rotation=90, ha="center", va="center", fontsize=13, color=KIRMIZI, fontweight="bold")
ax.text(-0.9, 10.5, "bazik", rotation=90, ha="center", va="center", fontsize=13, color=MAVI, fontweight="bold")
ax.text(-0.9, 7, "nötr", ha="center", va="center", fontsize=11, color=YAZI, rotation=90)
ax.annotate("", xy=(-1.25, 0.3), xytext=(-1.25, 6.4), arrowprops=dict(arrowstyle="->", color=KIRMIZI, lw=1.6))
ax.annotate("", xy=(-1.25, 13.7), xytext=(-1.25, 7.6), arrowprops=dict(arrowstyle="->", color=MAVI, lw=1.6))
ax.text(-1.45, 3.4, "asitlik artar", rotation=90, ha="center", va="center", fontsize=10.5, color=KIRMIZI)
ax.text(-1.45, 10.6, "bazlık artar", rotation=90, ha="center", va="center", fontsize=10.5, color=MAVI)
ax.text(0.35, -0.55, "pH", ha="center", va="bottom", fontsize=13, fontweight="bold")
ax.set_xlim(-1.7, 4.4); ax.set_ylim(14.3, -0.9)
kaydet(fig, __file__)
