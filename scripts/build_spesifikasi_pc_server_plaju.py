"""Spesifikasi PC Server & kebutuhan jaringan/port untuk instalasi GLD RU III Plaju (diturunkan dari versi RU VI Balongan rev 0.2). Tanpa harga."""
import os

import docx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

from build_rencana_instalasi_balongan import ASSET, BLUE, bullet, figure, h, note, page_field, para, table

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUTDIR = os.path.join(ROOT, "Deliverables", "Instalasi_GLD_RU-III_Plaju")
OUT = os.path.join(OUTDIR, "Spesifikasi_PC_Server_Jaringan_GLD_RU-III_Plaju.docx")
PNG = os.path.join(OUTDIR, "Diagram_Jaringan_PC_Server_GLD_RU-III_Plaju.png")
DOC_NO = "LGU/GLD/PCS-PLJ/2026-001"
REV = "0.1"
TANGGAL = "14 Desember 2026"


def diagram():
    fig, ax = plt.subplots(figsize=(13, 6.6), dpi=200)
    ax.set_xlim(0, 130); ax.set_ylim(0, 66); ax.axis("off")
    blue, ink, gray, green, orange = "#2B5FCB", "#262321", "#6B6B6B", "#2E8B57", "#C77700"

    def zone(x, y, w, hh, title, col):
        ax.add_patch(FancyBboxPatch((x, y), w, hh, boxstyle="round,pad=0.4,rounding_size=1.5",
                                    fc=col + "12", ec=col, lw=1.4, ls="--"))
        ax.text(x + 1, y + hh - 1.6, title, fontsize=9.5, weight="bold", color=col, va="top")

    def box(x, y, w, hh, title, lines=(), col=blue, fs=9):
        ax.add_patch(FancyBboxPatch((x, y), w, hh, boxstyle="round,pad=0.3,rounding_size=0.8",
                                    fc="white", ec=col, lw=1.6))
        ax.text(x + w / 2, y + hh - 1.4, title, ha="center", va="top", fontsize=fs, weight="bold", color=ink)
        for i, t in enumerate(lines):
            ax.text(x + w / 2, y + hh - 4.0 - i * 2.3, t, ha="center", va="top", fontsize=7.4, color=gray)

    def arrow(x1, y1, x2, y2, label="", col=ink, ls="-", dy=1.2, two=False):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="<|-|>" if two else "-|>", color=col, lw=1.6, ls=ls))
        if label:
            ax.text((x1 + x2) / 2, (y1 + y2) / 2 + dy, label, ha="center", fontsize=7.4, color=col,
                    bbox=dict(fc="white", ec="none", pad=0.6))

    ax.text(65, 64.5, "Diagram Jaringan PC Server — GLD RU III Plaju (konsep, lokasi ditentukan saat survey)", ha="center", fontsize=13,
            weight="bold", color=ink)

    zone(1, 6, 30, 52, "LAPANGAN (titik dari survey)", orange)
    box(4, 43, 24, 9, "GLD-01 / GLD-02", ["4 unit · sensor node 24 VDC", "LoRa 920–923 MHz"], orange)
    box(4, 29, 24, 9, "CH-01 … CH-03", ["Cluster Head (mesh LoRa)", "5 VDC atau panel surya"], orange)
    arrow(16, 43, 16, 38.3, "LoRa", orange, dy=0)

    zone(35, 6, 40, 52, "RUANG CONTROL / SHELTER (safe area)", green)
    box(39, 43, 32, 9, "Gateway (GW)", ["Antena di atap / tiang", "Adaptor 5 VDC di dalam ruangan"], green)
    box(39, 27, 32, 9, "Router Wi-Fi 2,4 GHz", ["Disediakan LGU · jaringan tertutup", "tanpa internet"], green)
    box(39, 9, 32, 13, "PC Server GLD", ["Broker MQTT :1884 · Node-RED :1880",
                                          "Backend API :4000 · Dashboard :3002", "Database lokal", "LAN-1 + LAN-2"], blue)
    arrow(28, 33.5, 39, 47.5, "LoRa (mesh)", orange, dy=1.6)
    arrow(55, 43, 55, 36.3, "Wi-Fi 2,4 GHz", green, dy=0)
    arrow(55, 27, 55, 22.3, "LAN-1 · Cat6", green, dy=0)

    zone(80, 6, 48, 52, "INTRANET KANTOR RU III (IT RU)", blue)
    box(86, 9, 36, 13, "Switch / jaringan kantor", ["1 titik LAN + 1 IP statis", "firewall: izinkan TCP 3002 & 4000",
                                                    "dari subnet kantor saja"], blue)
    box(82, 30, 21, 13, "PC operator / HSE", ["Browser →", "http://<IP server>:3002", "tanpa instalasi aplikasi"], blue, fs=8.6)
    box(105, 30, 21, 13, "Server HQ (opsional)", ["Sinkronisasi data", ":4100 via VPN", "dibahas dgn IT Pertamina"], gray, fs=8.6)
    arrow(71, 15.5, 86, 15.5, "LAN-2 · Cat6", blue, two=True)
    arrow(92.5, 22, 92.5, 30, "", blue, two=True)
    arrow(115.5, 22, 115.5, 30, "", gray, ls="--", two=True)
    ax.text(1, 2.2, "Catatan: port 1884/1880 dan database hanya di sisi jaringan GLD (LAN-1) / lokal PC, tidak dibuka "
                    "ke intranet. Sistem tidak memerlukan akses internet. Port 1884 = nilai pengembangan, dikonfirmasi "
                    "saat instalasi.", fontsize=7.6, color=gray)
    fig.savefig(PNG, bbox_inches="tight", facecolor="white"); plt.close(fig)


def build():
    diagram()
    d = docx.Document()
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
    s = d.sections[0]
    s.page_width, s.page_height = Inches(8.27), Inches(11.69)
    s.left_margin = s.right_margin = Inches(0.7)
    s.top_margin = Inches(1.15); s.bottom_margin = Inches(0.8); s.header_distance = Inches(0.35)
    t = s.header.add_table(rows=1, cols=3, width=Inches(6.87)); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c0, c1, c2 = t.rows[0].cells
    for c, w in zip(t.rows[0].cells, [Inches(1.5), Inches(3.87), Inches(1.5)]):
        c.width = w
    c0.paragraphs[0].add_run().add_picture(os.path.join(ASSET, "logo_lgu.png"), height=Inches(0.42))
    p = c1.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("PT LAPI GANESHA UTAMA"); r.bold = True; r.font.size = Pt(11)
    p2 = c1.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p2.add_run("Spesifikasi PC Server & Jaringan · Instalasi GLD RU III Plaju"); r.font.size = Pt(8)
    c2.paragraphs[0].add_run().add_picture(os.path.join(ASSET, "logo_pertamina.png"), height=Inches(0.3))
    c2.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run(f"{DOC_NO} · Rev {REV} · {TANGGAL} · Halaman "); r.font.size = Pt(8); page_field(fp)

    tp = d.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(2)
    r = tp.add_run("SPESIFIKASI PC SERVER & KEBUTUHAN JARINGAN"); r.bold = True; r.font.size = Pt(15)
    r.font.color.rgb = RGBColor.from_string(BLUE)
    tp = d.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(10)
    r = tp.add_run("Field Test Gas Leak Detection (GLD) Multi-Modality — RU III Plaju"); r.bold = True; r.font.size = Pt(11)

    h(d, "1. Ringkasan")
    para(d, "Sistem GLD di RU III Plaju berjalan mandiri (standalone) di satu PC Server lokal. Data dari sensor GLD "
            "dikirim lewat Cluster Head dan Gateway ke PC Server, lalu ditampilkan di dashboard web yang dapat dibuka "
            "dari PC lain di intranet kantor RU III. Sistem tidak membutuhkan akses internet. Instalasi aplikasi "
            "(broker MQTT, backend, dashboard, database) dilakukan oleh LGU.")
    note(d, "Pengalaman RU VI Balongan: pengadaan PC server oleh IT RU memerlukan waktu, sehingga LGU sementara "
            "meminjamkan PC lab. Agar instalasi RU III tidak tertahan, pengadaan PC sesuai bagian 2 sebaiknya dimulai "
            "segera setelah rapat teknis; bila belum tersedia saat mobilisasi, pemakaian PC sementara dapat dibahas.")

    h(d, "2. Spesifikasi PC Server")
    table(d, ["Komponen", "Minimum", "Rekomendasi (setara PC uji di lab)"], [
        ("Bentuk", "PC fisik / desktop (bukan VM)", "PC desktop"),
        ("Prosesor", "4 core", "Intel Core i5 gen-12 (6 core / 12 thread)"),
        ("Memori", "8 GB", "16 GB"),
        ("Penyimpanan", "SSD 256 GB", "SSD 512 GB (penyimpanan data jangka panjang)"),
        ("Port jaringan", "2 port LAN Gigabit", "1 onboard + 1 USB-to-LAN atau kartu PCIe"),
        ("Sistem operasi", "Windows 11 Pro 64-bit atau Ubuntu Server", "Windows 11 Pro 64-bit (sama dengan lab)"),
        ("Grafis", "Grafis bawaan prosesor atau VGA", "Pilih prosesor non-F (seri F tanpa grafis bawaan)"),
        ("Periferal", "Monitor, keyboard, mouse", "Monitor 22–24\""),
        ("Catu daya", "Stopkontak 220 VAC", "UPS ± 1 kVA"),
    ], [1.3, 2.4, 3.15], size=8.6)
    para(d, "Acuan di lab: Intel Core i5-12400F, RAM 16 GB, Windows 11 Pro 64-bit — menjalankan seluruh aplikasi "
            "GLD (Gateway, beberapa Cluster Head dan GLD) dengan lancar.", size=9)

    h(d, "3. Diagram jaringan")
    figure(d, PNG, "Gambar 1. Konsep jaringan lapangan (LoRa), jaringan GLD lokal (LAN-1) dan intranet kantor RU III (LAN-2).",
           Inches(6.85))

    h(d, "4. Skema koneksi")
    table(d, ["Jaringan", "Hubungan", "Disediakan oleh"], [
        ("Lapangan", "GLD → Cluster Head → Gateway, radio LoRa 920–923 MHz (mesh)", "LGU (perangkat)"),
        ("LAN-1 (jaringan GLD)", "Gateway → router Wi-Fi 2,4 GHz → kabel Cat6 → PC Server; jaringan tertutup tanpa "
                                 "internet; router satu ruangan dengan Gateway", "LGU (router, kabel)"),
        ("LAN-2 (intranet kantor)", "PC Server → 1 titik LAN kantor dengan IP statis; dashboard diakses dari PC "
                                    "kantor lewat browser", "IT RU III"),
        ("HQ (opsional)", "Sinkronisasi data ke server pusat lewat VPN, hanya bila diminta Pertamina",
         "IT Pertamina (dibahas terpisah)"),
    ], [1.5, 3.85, 1.5], size=8.6)

    h(d, "5. Port management")
    table(d, ["Port", "Layanan", "Arah / akses", "Dibuka ke intranet?"], [
        ("TCP 3002", "Dashboard web operator", "Masuk dari subnet kantor RU III", "Ya"),
        ("TCP 4000", "API backend (GraphQL)", "Masuk dari subnet kantor RU III", "Ya"),
        ("TCP 1884", "Broker MQTT (data dari Gateway)", "Hanya LAN-1 (jaringan GLD)", "Tidak"),
        ("TCP 1880", "Node-RED (admin, pemrosesan data)", "Hanya lokal PC / LAN-1", "Tidak"),
        ("Lokal", "Database", "Hanya di dalam PC", "Tidak"),
        ("TCP 4100", "Sinkronisasi ke HQ (opsional)", "Keluar via VPN", "Hanya bila diminta"),
    ], [1.0, 2.1, 2.35, 1.4], size=8.6)
    bullet(d, "Firewall cukup mengizinkan koneksi masuk TCP 3002 dan 4000 dari subnet kantor RU III ke IP PC Server.")
    bullet(d, "Port 1884 adalah nilai yang dipakai saat pengembangan; nomor final dikonfirmasi saat instalasi.")
    bullet(d, "PC Server tidak meneruskan (routing) lalu lintas antara LAN-1 dan LAN-2; kedua jaringan tetap terpisah.")

    h(d, "6. Yang diminta dari RU III")
    for t_ in ["1 unit PC Server sesuai spesifikasi pada bagian 2 dari IT RU III, beserta perkiraan waktu kedatangannya.",
               "Lokasi PC di ruang control/shelter safe area, satu ruangan dengan Gateway, dengan stopkontak 220 VAC / UPS.",
               "Izin pemasangan router Wi-Fi 2,4 GHz milik LGU (jaringan tertutup) atau alternatif kabel LAN Gateway–PC.",
               "1 titik LAN intranet kantor + 1 IP statis, beserta subnet, gateway jaringan, dan VLAN bila ada.",
               "Aturan firewall: izinkan TCP 3002 dan 4000 dari subnet kantor ke IP PC Server.",
               "Kebijakan IT untuk PC: hak administrator saat instalasi, antivirus/endpoint, pembaruan OS, akses remote.",
               "Daftar PC/pengguna yang perlu mengakses dashboard (untuk pembuatan akun)."]:
        bullet(d, t_)
    note(d, "Jumlah perangkat mengikuti tabel alokasi RU III: 4 GLD, 3 Cluster Head, 1 Gateway. Lokasi Gateway, "
            "PC Server, dan titik GLD/CH ditetapkan saat site survey; spesifikasi PC Server tidak bergantung pada lokasi.")
    d.save(OUT)
    print("written", OUT)


if __name__ == "__main__":
    build()
