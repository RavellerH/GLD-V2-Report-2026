"""Diagram skematik (simplified) lokasi perangkat GLD RU VI Balongan — sesuai laporan site survey RU 17 Nov 2026. Tanpa harga."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSET = os.path.join(HERE, "assets", "lgu_cover")
OUTDIR = os.path.join(ROOT, "Deliverables", "Instalasi_GLD_RU-VI_Balongan")
NAME = "Diagram_Lokasi_Perangkat_GLD_RU-VI_Balongan"
DOC_NO, REV = "LGU/GLD/DL-BLG/2026-001", "0.2"

BLUE, INK, GRAY = "#2B5FCB", "#262321", "#6B6B6B"
RED, GREEN, ORANGE = "#C0392B", "#2E7D32", "#D9822B"
plt.rcParams["font.family"] = "Calibri"

fig = plt.figure(figsize=(16.54, 11.69))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 165.4); ax.set_ylim(0, 116.9); ax.axis("off")


def logo(fn, x, y, h):
    im = plt.imread(os.path.join(ASSET, fn)); r = im.shape[1] / im.shape[0]
    ax.imshow(im, extent=(x, x + h * r, y, y + h), zorder=5)


def zone(x, y, w, h, title, sub, color, ls="--"):
    ax.add_patch(Rectangle((x, y), w, h, fill=True, fc=color + "10", ec=color, lw=1.6, ls=ls))
    ax.text(x + 1.2, y + h - 1.6, title, fontsize=12.5, fontweight="bold", color=color, va="top")
    ax.text(x + 1.2, y + h - 4.6, sub, fontsize=9, color=GRAY, va="top")


def dev(x, y, w, h, name, lines, color):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.25,rounding_size=1",
                                fc="white", ec=color, lw=2.2, zorder=3))
    ax.text(x, y + h / 2 - 1.6, name, ha="center", va="top", fontsize=11.5, fontweight="bold", color=color, zorder=4)
    ax.text(x, y + h / 2 - 4.4, "\n".join(lines), ha="center", va="top", fontsize=8.6, color=INK, zorder=4, linespacing=1.3)


def link(p, q, color, ls, label=None, off=(0, 1.3), lw=1.9, fs=8.6, rot=0):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=color, ls=ls, lw=lw, zorder=2)
    if label:
        mx, my = (p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=fs, color=color, rotation=rot, zorder=4,
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none"))


# header
logo("logo_lgu.png", 8, 104.5, 7.5)
logo("logo_pertamina.png", 139, 105.5, 5)
ax.text(82.7, 111, "DIAGRAM SKEMATIK LOKASI PERANGKAT GLD", ha="center", fontsize=19, fontweight="bold", color=BLUE)
ax.text(82.7, 106.6, "Field Test Multi-Modality Gas Leak Detection — RU VI Balongan, Unit 22 (H2 Plant), Area 22-WHB-101 (pilot)",
        ha="center", fontsize=11.5, color=INK)
ax.text(82.7, 103.4, "Simplified, tidak berskala · sesuai Laporan Hasil Site Survey RU Balongan (survey 17 Nov 2026) & rapat koordinasi 30 Nov 2026",
        ha="center", fontsize=9.5, color=GRAY, style="italic")

# zones
zone(5, 22, 78, 77, "AREA 22-WHB-101 — DALAM BATTERY LIMIT",
     "Klasifikasi Class I Division 2 · lantai dasar WHB", RED)
zone(87, 22, 28, 77, "SISI REFORMER 22-K-103",
     "Ruang terbuka (Class I Div 2)", ORANGE)
zone(119, 22, 41.4, 77, "SHELTER PRODUKSI DHC",
     "Safe area · atap & ruang shelter", GREEN, ls="-")

# WHB block (heat source)
ax.add_patch(Rectangle((10, 80), 68, 9, fc="#F3D9D5", ec=RED, lw=1.2, hatch="///", zorder=1))
ax.text(44, 84.5, "Struktur & pipeline WHB 22-WHB-101  (permukaan panas ± 200 °C)", ha="center", va="center",
        fontsize=10, fontweight="bold", color=RED, bbox=dict(fc="white", ec="none", pad=1.5), zorder=2)

# devices WHB area
G1, G2, C1, BX = (18, 61), (70, 61), (44, 61), (44, 35)
dev(*G1, 21, 12, "GLD-01", ["Sensor transmitter", "bawah pipeline WHB sisi kiri", "24 VDC · tiang 2\""], BLUE)
dev(*G2, 21, 12, "GLD-02", ["Sensor transmitter", "bawah pipeline WHB sisi kanan", "24 VDC · tiang 2\""], BLUE)
dev(*C1, 20, 12, "CH-01", ["Cluster Head", "bawah WHB (tertutup)", "daya eksternal 5 VDC"], BLUE)
dev(*BX, 30, 12, "BOX Ex e (PSU)", ["Box explosion-proof 350 × 300 × 230 mm", "PSU 24 VDC + PSU 5 VDC (DIN rail)", "MCB 2P C6 + fuse per keluaran"], RED)
ax.text(25, 75.5, "Suhu terukur di titik sensor ± 45 °C (survey RU)\nGLD berjarak dari permukaan panas WHB",
        ha="center", va="center", fontsize=8.6, color=RED, style="italic")

# outlet 220
OUT = (12, 31)
ax.add_patch(Rectangle((OUT[0] - 5, OUT[1] - 3), 10, 6, fc="white", ec=INK, lw=1.5, zorder=3))
ax.text(OUT[0], OUT[1] + 0.6, "Outlet", ha="center", va="center", fontsize=9, fontweight="bold", zorder=4)
ax.text(OUT[0], OUT[1] - 1.6, "220 VAC", ha="center", va="center", fontsize=8.5, zorder=4)
ax.text(OUT[0], OUT[1] + 4.6, "terdekat (RU)", ha="center", va="center", fontsize=8.6, color=GRAY)

# power links
link((OUT[0] + 5, OUT[1]), (BX[0] - 15, BX[1] - 5), INK, "-", "220 VAC · 3×2,5 mm² armoured\nvia cable tray existing", off=(0, -3.4), fs=8.6)
link((BX[0] - 10, BX[1] + 6), (G1[0] + 3, G1[1] - 6), INK, "-", "24 VDC · 2×2,5 mm²\narmoured", off=(-5.5, 0), fs=8.6)
link((BX[0] + 10, BX[1] + 6), (G2[0] - 3, G2[1] - 6), INK, "-", "24 VDC · 2×2,5 mm²\narmoured", off=(5.5, 0), fs=8.6)
link((BX[0], BX[1] + 6), (C1[0], C1[1] - 6), INK, "-", "5 VDC", off=(0, 0), fs=8.6)

# LoRa links in WHB
link((G1[0] + 10.5, G1[1] + 2), (C1[0] - 10, C1[1] + 2), BLUE, (0, (5, 3)), "LoRa\nRSSI −89 dBm*", off=(0, 3.6))
link((G2[0] - 10.5, G2[1] + 2), (C1[0] + 10, C1[1] + 2), BLUE, (0, (5, 3)), "LoRa", off=(0, 2.6))

# CH-02
C2 = (101, 52)
dev(*C2, 22, 15, "CH-02", ["Cluster Head", "samping reformer 22-K-103", "tiang ± 3–6 m", "panel surya + baterai*"], BLUE)
ax.plot([C1[0], C1[0], 85, 85, C2[0] - 11], [C1[1] + 6, 75.5, 75.5, C2[1], C2[1]], color=BLUE, ls=(0, (5, 3)), lw=1.9, zorder=2)
ax.text(85, 66, "LoRa\nRSSI −86 dBm\n± 37 m", ha="center", va="center", fontsize=8.6, color=BLUE, zorder=4,
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none"))

# shelter
GW, RT, PC = (139.7, 76), (128.5, 46), (151, 46)
ax.add_patch(Rectangle((121, 84.5), 37.4, 1.4, fc=GREEN, ec="none"))
ax.text(139.7, 87.5, "atap shelter", ha="center", fontsize=8.5, color=GREEN)
dev(*GW, 24, 11, "GATEWAY", ["tepi atap shelter produksi", "5 VDC (adaptor di ruang shelter)"], BLUE)
dev(*RT, 16, 11, "ROUTER", ["Wi-Fi 2,4 GHz", "dari LGU"], GREEN)
dev(*PC, 16, 11, "PC SERVER", ["HMI / dashboard", "broker MQTT"], GREEN)
link((C2[0] + 11, C2[1] + 4), (GW[0] - 12, GW[1] - 2), BLUE, (0, (5, 3)), "LoRa · RSSI −79 dBm\n± 78 m", off=(-1, 3.2))
link((GW[0] - 4, GW[1] - 5.5), (RT[0] + 2, RT[1] + 5.5), GREEN, (0, (1, 2)), "Wi-Fi", off=(-3.2, 0), lw=2.2)
link((RT[0] + 8, RT[1]), (PC[0] - 8, PC[1]), GREEN, "-", "LAN Cat6", off=(0, 1.6))
ax.annotate("", xy=(151, 30.5), xytext=(151, 39.5), arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.6, ls="--"))
ax.text(151, 27.5, "Jaringan IT Pertamina\n(sesuai persetujuan IT RU)", ha="center", va="center", fontsize=8.3, color=GRAY)

# legend
ly = 16.5
ax.text(5, ly, "Keterangan:", fontsize=10, fontweight="bold", color=INK)
items = [(INK, "-", "Kabel daya"), (BLUE, (0, (5, 3)), "Link radio LoRa mesh"), (GREEN, (0, (1, 2)), "Wi-Fi 2,4 GHz"),
         (GREEN, "-", "LAN")]
for i, (c, ls, t) in enumerate(items):
    x = 19 + i * 30
    ax.plot([x, x + 7], [ly + 0.4, ly + 0.4], color=c, ls=ls, lw=2)
    ax.text(x + 8.5, ly + 0.4, t, va="center", fontsize=9.3)
notes = [
    "* RSSI dari laporan survey RU (batas sensitivitas −90 dBm). GLD-01 → CH-01 = −89 dBm (margin ± 1 dB): posisi/antena diverifikasi ulang saat commissioning. Jarak antar-hop berdasarkan peta, indikatif.",
    "* CH-02 memakai panel surya + baterai litium: dievaluasi bersama RU (mitigasi ignition source / IS barrier bila diperlukan). CH-01 tanpa panel surya, dicatu 5 VDC dari box Ex e.",
    "Box Ex e: cable entry dibuat pabrikan, cable gland Ex e; PSU Mean Well MDR-60-24 / MDR-60-5 (40 × 90 × 100 mm, UL Class I Div 2 Groups A–D T4). Lokasi akhir box & outlet menunggu survei ulang RU.",
    "Tiang/stanchion 2\" untuk GLD & CH: indikasi disediakan RU VI (rapat 30 Nov), menunggu konfirmasi tertulis. Area 22-E-102 tidak termasuk pilot (belum direkomendasikan, laporan survey RU bag. E.3).",
]
for i, t in enumerate(notes):
    ax.text(5, ly - 3.3 - i * 2.75, t, fontsize=8.4, color=INK)

ax.plot([5, 160.4], [2.6, 2.6], color=GRAY, lw=0.6)
ax.text(5, 1.2, f"{DOC_NO} · Rev {REV} · 8 Desember 2026", fontsize=8.6, color=GRAY)
ax.text(160.4, 1.2, "PT LAPI Ganesha Utama — Lab IoT & Lab Fisika ITB", ha="right", fontsize=8.6, color=GRAY)

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUTDIR, f"{NAME}.{ext}"), dpi=170)
print("written", NAME)
