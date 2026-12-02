"""Agenda rapat koordinasi + daftar konfirmasi instalasi GLD RU VI Balongan (teknis, tanpa harga)."""
import os

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

from build_rencana_instalasi_balongan import ASSET, BLUE, bullet, h, note, page_field, para, table

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "Deliverables", "Instalasi_GLD_RU-VI_Balongan",
                   "Agenda_Rapat_Koordinasi_Instalasi_GLD_RU-VI_Balongan.docx")
DOC_NO = "LGU/GLD/AK-BLG/2026-001"
REV = "0.1"
TANGGAL = "30 November 2026"

AGENDA = [
    ("1", "Pembukaan dan tujuan rapat", "RU VI / LGU", "5"),
    ("2", "Paparan rencana instalasi: titik GLD/CH/Gateway, skema catu daya & jalur data, metode mounting", "LGU", "20"),
    ("3", "Skenario instalasi, cable schedule, dan tahapan kerja", "LGU", "15"),
    ("4", "Pembahasan butir konfirmasi (bagian 3)", "Semua", "40"),
    ("5", "Pembagian tanggung jawab dan lingkup suplai", "Semua", "10"),
    ("6", "Jadwal, tindak lanjut, dan penutup", "Semua", "10"),
]

KONF = [
    ("A. Lokasi & titik", [
        ("Persetujuan titik final GLD-01, GLD-02, CH-01, CH-02, GW-01 (Rencana Instalasi, Gambar 1).",
         "Posisi dari survei 17–18 Nov; jarak dari peta, diverifikasi di lapangan"),
        ("Persetujuan HSE atas penempatan GLD di area bawah berisiko rendah selama sertifikat Ex belum terbit; "
         "klasifikasi area titik GLD/CH/JB.", "GLD belum bersertifikat Ex; tanpa baterai, 24 VDC saja"),
        ("Izin pengeboran lantai beton untuk anchor stanchion GLD-01, GLD-02, CH-01, dan CH-02.",
         "Stanchion berdiri sendiri, tidak diklem ke struktur existing"),
    ]),
    ("B. Catu daya", [
        ("Lokasi panel RU VI sumber daya dan jarak panel ke junction box.",
         "Asumsi ± 30 m; menentukan panjang kabel dan jatuh tegangan 5 VDC ke CH-01"),
        ("Ketersediaan 220 VAC dan ruang rel DIN di panel untuk PSU 24 VDC, PSU 5 VDC, dan fuse.",
         "PSU di panel (safe area), tidak ada PSU di lapangan"),
        ("Lingkup suplai: notulensi survei menyebut PSU di JB, JB SS316, kabel 2C 16 AWG; rencana LGU memakai "
         "PSU di panel, JB Ex d 4 entry M20, kabel armoured 4 × 1,5 mm². Disepakati yang mana dan siapa penyedianya?",
         "Perlu satu keputusan sebelum pengadaan"),
        ("Titik grounding/earthing terdekat untuk JB, stanchion, dan CH.", "Jarak menentukan material grounding"),
    ]),
    ("C. Kabel & rute", [
        ("Rute kabel panel → JB → GLD/CH-01: tray existing, conduit, atau tanam.",
         "Rute belum ditentukan; cable schedule masih asumsi"),
        ("Spesifikasi kabel yang diterima RU VI (armoured, rating, standar internal).",
         "Rencana: NYFGbY 4 × 1,5 mm² 0,6/1 kV"),
    ]),
    ("D. Gateway & server", [
        ("Akses atap carport kantor dan izin memasang dudukan siku L di tepi atap.", "Tanpa las di lokasi; baut/klem SS304"),
        ("Titik masuk kabel Gateway ke gedung dan stopkontak/UPS untuk adaptor 5 VDC.", "Kabel ± 22 m dari adaptor"),
        ("Lokasi PC server dan router; jalur data Gateway–server (Wi-Fi 2,4 GHz atau LAN); perlu/tidaknya akses "
         "dari intranet kantor.", "Sistem standalone/advisory, tidak terhubung DCS"),
    ]),
    ("E. Pelaksanaan", [
        ("Pelaksana instalasi fisik (pelaksana RU VI atau jasa LGU) dan prosedur izin kerja (permit, JSA, LOTO).",
         "LGU: supervisi teknis/QA, terminasi unit, energize, commissioning"),
        ("Jadwal mobilisasi dan jendela kerja; pemesanan terminal box Ex d perlu ± 2–4 minggu sebelum pemasangan.",
         "Pekerjaan lapangan ± 7 hari kerja di luar waktu tunggu izin"),
        ("PIC RU VI per bidang (HSE, listrik/instrumen, IT, area operasi) untuk koordinasi lanjut.", "—"),
    ]),
]

LGU_TL = [
    "Rencana Instalasi, Skenario Instalasi, Cable Schedule, dan Model 3D sudah disiapkan (dokumen pendukung rapat).",
    "Dokumen sertifikasi casing dan flame arrester GLD — status proses sertifikasi dipaparkan.",
    "Rencana kalibrasi GLD (Desember 2026).",
    "Revisi dokumen instalasi sesuai keputusan rapat.",
]


def build():
    d = docx.Document()
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
    s = d.sections[0]
    s.page_width, s.page_height = Inches(8.27), Inches(11.69)
    s.left_margin = s.right_margin = Inches(0.7)
    s.top_margin = Inches(1.15); s.bottom_margin = Inches(0.8); s.header_distance = Inches(0.35)

    t = s.header.add_table(rows=1, cols=3, width=Inches(6.87))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c0, c1, c2 = t.rows[0].cells
    for c, w in zip(t.rows[0].cells, [Inches(1.5), Inches(3.87), Inches(1.5)]):
        c.width = w
    c0.paragraphs[0].add_run().add_picture(os.path.join(ASSET, "logo_lgu.png"), height=Inches(0.42))
    p = c1.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("PT LAPI GANESHA UTAMA"); r.bold = True; r.font.size = Pt(11)
    p2 = c1.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p2.add_run("Agenda Rapat Koordinasi Instalasi GLD · RU VI Balongan"); r.font.size = Pt(8)
    c2.paragraphs[0].add_run().add_picture(os.path.join(ASSET, "logo_pertamina.png"), height=Inches(0.3))
    c2.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run(f"{DOC_NO} · Rev {REV} · Halaman "); r.font.size = Pt(8)
    page_field(fp)

    tp = d.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(2)
    r = tp.add_run("AGENDA RAPAT KOORDINASI"); r.bold = True; r.font.size = Pt(16); r.font.color.rgb = RGBColor.from_string(BLUE)
    tp = d.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(10)
    r = tp.add_run("Instalasi Gas Leak Detection (GLD) Tahap 2 — Field Test RU VI Balongan"); r.bold = True; r.font.size = Pt(12)

    table(d, ["Item", "Keterangan"], [
        ("Hari / tanggal", "…………………………………"),
        ("Waktu / tempat", "…………………………………  (± 100 menit)"),
        ("Peserta", "PT Kilang Pertamina Internasional RU VI Balongan (HSE, listrik/instrumen, IT, area operasi); "
                    "PT LAPI Ganesha Utama & ITB"),
        ("Lingkup", "2 GLD, 2 Cluster Head (CH-01, CH-02), 1 Gateway, PC server lokal — area WHB"),
        ("Dokumen pendukung", "Rencana Instalasi (LGU/GLD/RI-BLG/2026-001), Skenario Instalasi (LGU/GLD/SI-BLG/2026-001), "
                              "Cable Schedule (LGU/GLD/CS-BLG/2026-001), Model 3D instalasi"),
    ], [1.6, 5.25])

    h(d, "1. Tujuan rapat")
    para(d, "Menyepakati titik pemasangan, skema catu daya dan jalur data, pembagian tanggung jawab, serta jadwal instalasi "
            "GLD di RU VI Balongan, berdasarkan site survey 17 November 2026. Rapat ini membahas aspek teknis; "
            "aspek komersial dibahas terpisah.")

    h(d, "2. Susunan acara")
    table(d, ["No", "Acara", "Penyaji", "Menit"], AGENDA, [0.4, 4.6, 1.1, 0.75], size=9)

    h(d, "3. Butir yang perlu dikonfirmasi RU VI")
    note(d, "Kolom \"Keputusan\" diisi saat rapat. Butir yang belum dapat diputuskan dicatat PIC dan tenggatnya.")
    n = 0
    for grp, items in KONF:
        h(d, grp, 2)
        rows = []
        for q, ket in items:
            n += 1
            rows.append((str(n), q, ket, "", ""))
        table(d, ["No", "Butir konfirmasi", "Keterangan", "Keputusan", "PIC / tenggat"], rows,
              [0.35, 2.55, 1.7, 1.45, 0.8], size=8.3)

    h(d, "4. Tindak lanjut dari LGU")
    for t_ in LGU_TL:
        bullet(d, t_)

    h(d, "5. Kesimpulan rapat")
    table(d, ["No", "Kesimpulan / tindak lanjut", "PIC", "Tenggat"],
          [(str(i), "", "", "") for i in range(1, 6)], [0.4, 4.25, 1.2, 1.0], size=9)

    h(d, "6. Peserta rapat")
    table(d, ["No", "Nama", "Instansi / fungsi", "Paraf"],
          [(str(i), "", "", "") for i in range(1, 9)], [0.4, 2.4, 2.85, 1.2], size=9)

    d.save(OUT)
    print("written", OUT, "butir", n)


if __name__ == "__main__":
    build()
