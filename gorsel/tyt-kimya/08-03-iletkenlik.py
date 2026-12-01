import sys; sys.path.insert(0, "tools")
from cizim import *

# Katı NaCl elektriği iletmez (iyonlar yerinde sabit); NaCl(suda) iletir (iyonlar serbest hareket eder).
fig, ax = sekil(6.2, 4.6)
ax.set_aspect("equal"); ax.axis("off")
MOR = "#7d4f9e"

def devre(x0, yanik, baslik, alt):
    # beher
    ax.plot([x0, x0, x0 + 2.2, x0 + 2.2], [2.0, 0, 0, 2.0], color=SOLUK, lw=2, zorder=3)
    # elektrotlar
    for xe in (x0 + 0.45, x0 + 1.75):
        ax.add_patch(patches.Rectangle((xe - 0.06, 0.25), 0.12, 2.6, fc="#5b5f66", ec="none", zorder=4))
    # tel ve pil
    ax.plot([x0 + 0.45, x0 + 0.45], [2.85, 3.5], color=YAZI, lw=1.6)
    ax.plot([x0 + 0.45, x0 + 0.52], [3.5, 3.5], color=YAZI, lw=1.6)
    ax.plot([x0 + 0.66, x0 + 0.8], [3.5, 3.5], color=YAZI, lw=1.6)
    ax.plot([x0 + 0.52, x0 + 0.52], [3.32, 3.68], color=YAZI, lw=1.8)
    ax.plot([x0 + 0.66, x0 + 0.66], [3.41, 3.59], color=YAZI, lw=3)
    ax.text(x0 + 0.59, 3.78, "pil", ha="center", va="bottom", fontsize=10, color=SOLUK)
    ax.plot([x0 + 1.4, x0 + 1.75, x0 + 1.75], [3.5, 3.5, 2.85], color=YAZI, lw=1.6)
    c = "#f2c230" if yanik else "white"
    ax.add_patch(patches.Circle((x0 + 1.1, 3.5), 0.3, fc=c, ec=YAZI, lw=1.6, zorder=5))
    if yanik:
        for a in np.radians([30, 60, 90, 120, 150]):
            ax.plot([x0 + 1.1 + 0.4 * np.cos(a), x0 + 1.1 + 0.6 * np.cos(a)], [3.5 + 0.4 * np.sin(a), 3.5 + 0.6 * np.sin(a)],
                    color=SARI, lw=1.8)
    ax.text(x0 + 1.1, -0.3, baslik, ha="center", va="top", fontsize=12.5, fontweight="bold")
    ax.text(x0 + 1.1, -0.8, alt, ha="center", va="top", fontsize=11, color=KIRMIZI if not yanik else YESIL)

# Sol: katı NaCl (sıkı örgü, kabın dibinde)
devre(0.0, False, "katı NaCl", "ampul yanmaz")
for i in range(3):
    for j in range(2):
        na = (i + j) % 2 == 0
        ax.add_patch(patches.Circle((0.8 + i * 0.3, 0.2 + j * 0.3), 0.1 if na else 0.14, fc=MOR if na else YESIL, ec="white", lw=0.8, zorder=5))
# Sağ: NaCl(suda), iyonlar dağınık
x0 = 3.4
devre(x0, True, "NaCl(suda)", "ampul yanar")
ax.add_patch(patches.Rectangle((x0, 0), 2.2, 1.6, fc=MAVI_ACIK, ec="none", zorder=1))
for (dx, dy, na) in [(0.75, 1.25, 1), (1.25, 0.9, 0), (0.85, 0.45, 0), (1.35, 0.25, 1), (1.05, 1.35, 0), (1.5, 0.6, 1)]:
    ax.add_patch(patches.Circle((x0 + dx - 0.05, dy), 0.1 if na else 0.14, fc=MOR if na else YESIL, ec="white", lw=0.8, zorder=5))
ax.text(3.0, 2.6, "mor: Na$^+$\nyeşil: Cl$^-$", ha="center", va="center", fontsize=10.5, color=SOLUK)
ax.set_xlim(-0.3, 5.9); ax.set_ylim(-1.3, 4.2)
kaydet(fig, __file__)
