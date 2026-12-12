import sys; sys.path.insert(0, "tools")
from cizim import *

# Doymuş havanın içerebileceği su buharı (g/m³), Magnus yaklaşımı: 0 °C'de 4,85; 10 °C'de 9,4; 20 °C'de 17,3.
def maks(t):
    e = 611.2 * np.exp(17.67 * t / (t + 243.5))          # Pa
    return 1000 * e / (461.5 * (t + 273.15))
t = np.linspace(-10, 35, 200)
fig, ax = sekil(6.2, 4.2)
ax.fill_between(t, maks(t), 45, color=KIRMIZI_ACIK, zorder=0)
ax.fill_between(t, 0, maks(t), color=MAVI_ACIK, zorder=0)
ax.plot(t, maks(t), color=MAVI, lw=2.6)
for x, y in ((0, 4.85), (10, 9.42), (20, 17.32)):
    ax.plot(x, y, "o", color=MAVI, markersize=7, zorder=5)
ax.text(-1, 6.5, "4,85", color=MAVI, fontsize=11, ha="right")
ax.text(9.5, 11.2, "9,42", color=MAVI, fontsize=11, ha="right")
ax.text(19.5, 19.2, "17,32", color=MAVI, fontsize=11, ha="right")
# A hava kütlesi: 20 °C, 9,42 g/m³ (bağıl nem yaklaşık %54); soğuyunca 10 °C'de doyar.
ax.plot(20, 9.42, "o", color=KIRMIZI, markersize=8, zorder=6)
ax.text(21, 8.2, "A (%54)", color=KIRMIZI, fontsize=12, ha="left", va="top")
ax.annotate("", xy=(10.6, 9.42), xytext=(19.4, 9.42), arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=2))
ax.text(15, 7.6, "soğuma", color=KIRMIZI, fontsize=11, ha="center", va="top")
ax.text(-8.5, 37, "Eğrinin üstü: hava bu nemi\ntutamaz, fazlası yoğuşur", fontsize=11, color=KIRMIZI, va="top")
ax.text(23, 2, "Eğrinin altı: doymamış hava", fontsize=11, color=MAVI, ha="center")
ax.set_xlim(-10, 35); ax.set_ylim(0, 40)
ax.set_xlabel("Sıcaklık (°C)"); ax.set_ylabel("Maksimum nem (g/m³)")
ax.set_xticks([-10, 0, 10, 20, 30]); ax.set_xticklabels(["−10", "0", "10", "20", "30"])
for s in ("top", "right"): ax.spines[s].set_visible(False)
kaydet(fig, __file__)
print(maks(0), maks(10), maks(20), 9.42/17.32)
