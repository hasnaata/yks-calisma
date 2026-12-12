import sys; sys.path.insert(0, "tools")
from cizim import *

# Türkiye'de araziden yararlanma oranları (%, TÜİK; MEBİ konu özeti 68c1b8db10)
adlar = ["Tarla", "Bağ-bahçe", "Çayır ve mera", "Orman", "Diğer"]
y1950 = [18.5, 1.8, 48.1, 13.2, 18.4]
y2023 = [25.0, 4.0, 18.2, 29.8, 23.0]
fig, ax = sekil(6.2, 3.6)
y = np.arange(len(adlar))[::-1]
h = 0.36
ax.barh(y + h / 2, y1950, height=h, color=SARI_ACIK, edgecolor=SARI, label="1950")
ax.barh(y - h / 2, y2023, height=h, color=YESIL, label="2023")
for yy, a, b in zip(y, y1950, y2023):
    ax.text(a + 0.8, yy + h / 2, f"{a:g}".replace(".", ","), va="center", fontsize=10, color=SARI)
    ax.text(b + 0.8, yy - h / 2, f"{b:g}".replace(".", ","), va="center", fontsize=10, color=YESIL, weight="bold")
ax.set_yticks(y); ax.set_yticklabels(adlar); ax.tick_params(axis="y", length=0, labelsize=12, labelcolor=YAZI)
ax.set_xlim(0, 55); ax.set_xticks([0, 10, 20, 30, 40, 50]); ax.set_xlabel("Ülke yüz ölçümündeki pay (%)", fontsize=11)
for s_ in ("top", "right", "left"): ax.spines[s_].set_visible(False)
ax.legend(frameon=False, loc="lower right", fontsize=11)
kaydet(fig, __file__)
