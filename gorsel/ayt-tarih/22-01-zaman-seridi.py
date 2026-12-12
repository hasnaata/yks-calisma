import sys; sys.path.insert(0, "tools")
from cizim import *

# Atatürk dönemi iç politika zaman şeridi (ölçekli değil: olaylar eşit aralıkla dizildi)
fig, ax = sekil(6.4, 3.2)
ax.set_xlim(-0.6, 6.6); ax.set_ylim(-2.8, 2.6); ax.axis("off")
ax.plot([-0.4, 6.4], [0, 0], color=CIZGI, lw=3, solid_capstyle="round")
olaylar = [("1923", "II. Meclis\nHalk Fırkası", 1, MAVI), ("1924", "Terakkiperver\nkuruldu", -1, SARI),
           ("1925", "Şeyh Sait\nİsyanı", 1, SARI), ("1926", "İzmir\nsuikast girişimi", -1, KIRMIZI),
           ("1930", "Serbest\nCumhuriyet", 1, MAVI), ("1930", "Menemen\nOlayı", -1, KIRMIZI),
           ("1946", "çok partili\nhayat", 1, YESIL)]
for i, (yil, ad, yon, renk) in enumerate(olaylar):
    ax.plot([i, i], [0, 0.8 * yon], color=SOLUK, lw=1)
    ax.plot(i, 0, "o", color=renk, markersize=9, markeredgecolor="white")
    ax.text(i, 0.85 * yon, yil, ha="center", va="bottom" if yon > 0 else "top", fontsize=12, fontweight="bold", color=renk)
    ax.text(i, 1.3 * yon, ad, ha="center", va="bottom" if yon > 0 else "top", fontsize=9.5, color=YAZI)
kaydet(fig, __file__)
