import sys; sys.path.insert(0, "tools")
from cizim import *

# Sürekli basınç kuşakları ve sürekli rüzgârlar (şematik). Rüzgârlar YB'den AB'ye eser;
# kuzey yarım kürede sağa, güney yarım kürede sola sapar. Dikey eksen enlem, sağ taraf doğudur.
fig, ax = sekil(6.4, 6.6)
kusak = [(90, "TYB", MAVI), (60, "DAB", KIRMIZI), (30, "DYB", MAVI), (0, "TAB", KIRMIZI),
         (-30, "DYB", MAVI), (-60, "DAB", KIRMIZI), (-90, "TYB", MAVI)]
for e, ad, renk in kusak:
    ax.plot([0, 10], [e, e], color=renk, lw=1.4, ls=(0, (5, 3)))
    ax.text(10.2, e, ad, color=renk, fontsize=12, weight="bold", va="center", ha="left")
    ax.text(-0.2, e, f"{abs(e)}°" + ("" if e == 0 else (" K" if e > 0 else " G")), color=SOLUK, fontsize=11, va="center", ha="right")

def ruzgar(x, y0, y1, dx, renk):
    ax.annotate("", xy=(x + dx, y1), xytext=(x, y0), arrowprops=dict(arrowstyle="-|>", color=renk, lw=2, mutation_scale=14))

for x in (0.3, 7.5):
    ruzgar(x + 1.8, 26, 4, -1.6, SARI)       # KYK alize: kuzeydoğudan eser
    ruzgar(x + 1.8, -26, -4, -1.6, SARI)     # GYK alize: güneydoğudan eser
    ruzgar(x + 0.2, 34, 56, 1.6, YESIL)      # KYK batı rüzgârları: güneybatıdan
    ruzgar(x + 0.2, -34, -56, 1.6, YESIL)    # GYK batı rüzgârları: kuzeybatıdan
    ruzgar(x + 1.8, 86, 64, -1.6, MAVI)      # kutup rüzgârları: doğu yönünden
    ruzgar(x + 1.8, -86, -64, -1.6, MAVI)
for y, ad, renk in ((15, "Alizeler", SARI), (-15, "Alizeler", SARI), (45, "Batı rüzgârları", YESIL),
                    (-45, "Batı rüzgârları", YESIL), (75, "Kutup rüzgârları", MAVI), (-75, "Kutup rüzgârları", MAVI)):
    ax.text(5, y, ad, ha="center", va="center", fontsize=11, color=renk, weight="bold",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))
ax.text(5, -100, "T: termik, D: dinamik, YB: yüksek basınç, AB: alçak basınç", ha="center", va="top", fontsize=10.5, color=SOLUK)
ax.annotate("Doğu", xy=(10, 99), xytext=(7.9, 99), fontsize=10.5, color=SOLUK, va="center",
            arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1))
ax.set_xlim(-1.4, 11.6); ax.set_ylim(-110, 103); ax.axis("off")
kaydet(fig, __file__)
