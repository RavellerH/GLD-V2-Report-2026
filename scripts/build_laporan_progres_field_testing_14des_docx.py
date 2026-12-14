# -*- coding: utf-8 -*-
"""Laporan Progres Field Testing GLD Tahap 2 (SPK-002) per 14 Desember 2026.

Output: Deliverables/Laporan_Progres_Field_Testing_GLD_14Desember2026.docx
Lanjutan Laporan Status Proyek 17 Nov (66%); helper disalin dari build_laporan_status_lgu_17nov_docx.py.
Kurva-S: scripts/assets/kurva_s_field_testing_spk002_14des2026.png (bobot % saja, tanpa nilai rupiah).
(PDF dirender via scripts/docx_to_pdf_with_toc.py.)
"""
import os
import datetime as dt

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from build_persiapan_instalasi_corporate_docx import (
    make_doc, set_cell_shading, set_cell_border, add_field, add_picture_fit,
    set_cell_margins, set_table_borders,
    NAVY, GRAY, INK, WHITE, GREEN, AMBER, RED, HEAD_SHADE, ZEBRA_SHADE,
    OK_BG, OK_BD, WARN_BG, WARN_BD, DANGER_BG, DANGER_BD,
)

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "Deliverables", "Laporan_Progres_Field_Testing_GLD_14Desember2026.docx")
CHART = os.path.join(REPO, "scripts", "assets", "kurva_s_field_testing_spk002_14des2026.png")

DOC_NO = "LGU/GLD/LAP-FT/2026-003"
REVISION = "1.0"
DOC_DATE = "14 Desember 2026"
TODAY = dt.date(2026, 12, 14)

# Status word -> color, used for the status column of any table.
STATUS_MAP = [
    (("SELESAI", "TERSEDIA", "FINAL", "LAYAK", "TERKIRIM", "POSITIF"), GREEN),
    (("SEBAGIAN", "PROSES", "MENUNGGU", "REKOMENDASI", "AWAL", "BERJALAN", "PENYIAPAN", "DIJADWALKAN"), AMBER),
    (("BELUM", "TERTINGGAL", "GAGAL", "RISIKO"), RED),
]


def status_color(text):
    up = text.upper()
    for keys, color in STATUS_MAP:
        if any(k in up for k in keys):
            return color
    return None


doc, sec = make_doc()


def p(text="", size=10.2, bold=False, italic=False, color=None, space_after=7, align=None):
    para = doc.add_paragraph()
    para.paragraph_format.space_after = Pt(space_after)
    if align is not None:
        para.alignment = align
    if text:
        r = para.add_run(text)
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        if color is not None:
            r.font.color.rgb = color
    return para


def lead(label, text, size=10.2):
    para = doc.add_paragraph()
    para.paragraph_format.space_after = Pt(7)
    r1 = para.add_run(label)
    r1.font.bold = True
    r1.font.size = Pt(size)
    r2 = para.add_run(text)
    r2.font.size = Pt(size)
    return para


def bullet(text, size=10):
    bp = doc.add_paragraph(style="List Bullet")
    bp.paragraph_format.space_after = Pt(3)
    r = bp.add_run(text)
    r.font.size = Pt(size)


def box(text, kind="warn", label=None):
    bg, bd = {"warn": (WARN_BG, WARN_BD), "ok": (OK_BG, OK_BD), "danger": (DANGER_BG, DANGER_BD)}[kind]
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.rows[0].cells[0]
    set_cell_shading(cell, bg)
    set_cell_border(cell, bd, sz=6)
    set_cell_margins(cell, top=110, bottom=110, start=130, end=130)
    para = cell.paragraphs[0]
    para.paragraph_format.space_after = Pt(0)
    if label:
        r = para.add_run(label + " ")
        r.font.bold = True
        r.font.size = Pt(9.6)
    r = para.add_run(text)
    r.font.size = Pt(9.6)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def finish_table(tbl, keep_together=True):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    # Lebar kolom tetap: LibreOffice mengabaikan lebar sel tanpa tblLayout fixed + tblGrid.
    tblPr = tbl._tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    widths = [c.width for c in tbl.rows[0].cells]
    grid = tbl._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
        if w:
            gc.set(qn("w:w"), str(int(w / 635)))
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); trPr.append(h)
    for row in tbl.rows:
        rp = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); rp.append(cs)
    if keep_together:
        for row in tbl.rows[:-1]:
            for c in row.cells:
                for para in c.paragraphs:
                    para.paragraph_format.keep_with_next = True


def table(headers, rows, widths, status_col=None, font=9.0, bold_first=False):
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    for i, h in enumerate(headers):
        c = tbl.rows[0].cells[i]
        set_cell_shading(c, "1B2A4A")
        c.paragraphs[0].paragraph_format.space_after = Pt(1)
        r = c.paragraphs[0].add_run(h)
        r.font.bold = True
        r.font.size = Pt(8.6)
        r.font.color.rgb = WHITE
    for ri, row in enumerate(rows):
        cells = tbl.add_row().cells
        for ci, val in enumerate(row):
            c = cells[ci]
            if ri % 2 == 1:
                set_cell_shading(c, ZEBRA_SHADE)
            c.paragraphs[0].paragraph_format.space_after = Pt(1)
            r = c.paragraphs[0].add_run(str(val))
            r.font.size = Pt(font)
            if bold_first and ci == 0:
                r.font.bold = True
            if status_col is not None and ci == status_col:
                col = status_color(str(val))
                r.font.bold = True
                if col is not None:
                    r.font.color.rgb = col
    for row in tbl.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Inches(w)
    set_table_borders(tbl)
    finish_table(tbl, keep_together=len(rows) <= 9)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return tbl


def kpi_row(items):
    tbl = doc.add_table(rows=1, cols=len(items))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (lab, val, sub, color) in enumerate(items):
        c = tbl.rows[0].cells[i]
        set_cell_shading(c, "F5F5F3")
        set_cell_margins(c, top=120, bottom=120, start=90, end=90)
        para = c.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.space_after = Pt(0)
        r = para.add_run(lab + "\n")
        r.font.size = Pt(7.8)
        r.font.bold = True
        r.font.color.rgb = GRAY
        r = para.add_run(val + "\n")
        r.font.size = Pt(18)
        r.font.bold = True
        r.font.color.rgb = color
        r = para.add_run(sub)
        r.font.size = Pt(7.8)
        r.font.color.rgb = GRAY
    set_table_borders(tbl)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


# ---------------------------------------------------------------- letterhead / cover
lt = doc.add_table(rows=1, cols=1)
lc = lt.rows[0].cells[0]
set_cell_shading(lc, "1B2A4A")
lc.paragraphs[0].paragraph_format.space_after = Pt(2)
r = lc.paragraphs[0].add_run("PT LAPI GANESHA UTAMA")
r.font.bold = True; r.font.size = Pt(14); r.font.color.rgb = WHITE
lp = lc.add_paragraph()
lp.paragraph_format.space_after = Pt(3)
r = lp.add_run("Bekerja sama dengan Lab IoT & Fisika Institut Teknologi Bandung")
r.font.size = Pt(9.5); r.font.color.rgb = RGBColor(0xC7, 0xD2, 0xE0)
doc.add_paragraph().paragraph_format.space_after = Pt(18)

p("LAPORAN PROGRES", size=10, bold=True, color=GRAY, space_after=4)
title = doc.add_heading(level=0)
title.paragraph_format.space_after = Pt(4)
tr = title.add_run("Laporan Progres Field Testing GLD Tahap 2")
tr.font.size = Pt(22); tr.font.bold = True; tr.font.color.rgb = NAVY
p("SPK-002 — Field Testing Gas Leak Detection di 6 Unit Kilang — per 14 Desember 2026",
  size=12, color=GRAY, space_after=18)

p("Document Control", size=11, bold=True, color=NAVY, space_after=4)
mt = doc.add_table(rows=0, cols=2)
mt.style = "Table Grid"
for k, v in [
    ("Nomor dokumen", DOC_NO),
    ("Revisi", REVISION),
    ("Tanggal", DOC_DATE),
    ("Periode laporan", "18 November – 14 Desember 2026 (lanjutan laporan 17 November 2026, progres 66%)"),
    ("Laporan sebelumnya", "LGU/GLD/LAP-STATUS/2026-002 — Laporan Status Proyek GLD Tahap 2, 17 November 2026"),
    ("Lingkup", "Jalur Field Testing (SPK-002). Jalur Assessment/Sertifikasi (SPK-001) dilaporkan terpisah."),
    ("Proyek", "Gas Leak Detection (GLD) Tahap 2 — PT Pertamina Patra Niaga, Kontrak Payung SP-26015"),
    ("Klasifikasi", "Internal — Konfidensial"),
]:
    row = mt.add_row().cells
    set_cell_shading(row[0], HEAD_SHADE)
    row[0].paragraphs[0].paragraph_format.space_after = Pt(2)
    r0 = row[0].paragraphs[0].add_run(k)
    r0.font.bold = True; r0.font.size = Pt(9.3); r0.font.color.rgb = GRAY
    row[1].paragraphs[0].paragraph_format.space_after = Pt(2)
    r1 = row[1].paragraphs[0].add_run(v)
    r1.font.size = Pt(9.6)
    row[0].width = Inches(1.9); row[1].width = Inches(4.6)
doc.add_paragraph().paragraph_format.space_after = Pt(14)

p("Daftar Isi", size=11, bold=True, color=NAVY, space_after=4)
for line in ["1. Ringkasan Eksekutif", "2. Kurva-S Field Testing", "3. Rincian Progres per Item Pekerjaan",
             "4. Status per Refinery Unit", "5. Perkembangan Sejak 17 November 2026",
             "6. Status Termin Field Testing", "7. Kendala & Tindak Lanjut", "8. Dokumen Rujukan"]:
    p(line, size=10, space_after=2)
doc.add_page_break()

header = sec.header
header.is_linked_to_previous = False
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hr = hp.add_run("Laporan Progres Field Testing GLD Tahap 2  |  Internal — Konfidensial")
hr.font.size = Pt(8); hr.font.color.rgb = GRAY; hr.font.italic = True
fp = sec.footer.paragraphs[0]
fr = fp.add_run(f"{DOC_NO}  ·  Rev. {REVISION}  ·  {DOC_DATE}")
fr.font.size = Pt(8); fr.font.color.rgb = GRAY
fp.add_run("  ·  Halaman ")
add_field(fp, "PAGE", "1")
fp.add_run(" dari ")
add_field(fp, "NUMPAGES", "1")
for run in fp.runs:
    run.font.size = Pt(8); run.font.color.rgb = GRAY

# ---------------------------------------------------------------- 1. Ringkasan
doc.add_heading("1. Ringkasan Eksekutif", level=1)
p("Laporan ini melanjutkan laporan 17 November 2026 (progres 66%) dan memuat posisi jalur Field Testing "
  "GLD Tahap 2 per 14 Desember 2026. Sejak SPK-002 diterima (7 Desember 2026), Kurva-S disusun ulang mengikuti "
  "SPK: bobot tiap item = porsinya dalam RAB sesuai harga SPK, dan rencana = jadwal pelaksanaan SPK (9 bulan "
  "sejak kick-off 12 Juni 2026). Seluruh progres yang sudah dilaporkan sebelumnya dipertahankan, sehingga "
  "kurva aktual tidak pernah turun.")
kpi_row([
    ("PROGRES FIELD TESTING", "72%", "naik dari 66% (17 Nov)", NAVY),
    ("RENCANA SPK-002", "79%", "selisih −7 poin", RED),
    ("SCOPE DALAM KENDALI LGU", "81%", "bobot 89% dari total", GREEN),
    ("TERMIN 1 (20%)", "Selesai", "laporan + FAT, Okt 2026", GREEN),
])
p("Poin utama:", bold=True, space_after=3)
for t in [
    "Progres naik dari 66% (17 November) menjadi 72% per 14 Desember, terhadap rencana SPK 79% (selisih −7 "
    "poin). Selisih ini seluruhnya berasal dari pekerjaan yang harus dilakukan di kilang.",
    "Pekerjaan dalam kendali LGU (bobot 89%) sudah 81%: perangkat seluruh RU (GLD, Cluster Head, Gateway, "
    "mounting kit) siap, PC server dan gas chamber portable siap dibawa ke lokasi, FAT 7/7 lulus.",
    "Pekerjaan di kilang (bobot 11%) masih 0%: pengambilan dataset on-site, training dan inference model, "
    "pemasangan, commissioning, dan SAT. Semuanya menunggu akses, izin kerja, dan jadwal dari masing-masing RU; "
    "untuk RU IV juga menunggu sertifikat Ex sesuai MoC No. 15769.",
    "RU VI Balongan menjadi lokasi berikutnya yang paling siap: survey 17 November, rencana instalasi "
    "disusun, box Ex d berisi PSU dipesan 7 Desember, material instalasi dibeli, dan PC server dipinjamkan "
    "dari lab LGU sampai PC dari IT RU VI tersedia.",
]:
    bullet(t)

# ---------------------------------------------------------------- 2. Kurva-S
doc.add_heading("2. Kurva-S Field Testing", level=1)
p("Metode: Kurva-S berbobot biaya. Bobot item = nilai item dalam RAB sesuai harga SPK dibagi total. Rencana "
  "mengikuti jadwal SPK-002: bulan 1–2 desain rinci, bulan 3–4 pengadaan dan FIT, bulan 5 instalasi RU II–IV, "
  "bulan 6–7 instalasi RU V–VII, bulan 8 evaluasi, bulan 9 laporan. Biaya personel dan kantor diakui per bulan "
  "penugasan. Paket instalasi tiap RU dibagi 40% persiapan oleh LGU (perangkat, gas chamber, server, survey, "
  "rencana) dan 60% pekerjaan di kilang. Tim sudah bekerja sejak 20 April 2026 (pra-kick-off); pekerjaan ini "
  "ditandai pada grafik tetapi tidak menambah persentase.")
fig = doc.add_paragraph()
fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_picture_fit(fig, CHART, max_w_in=6.5)
p("Gambar 1. Kurva-S Field Testing SPK-002 per 14 Desember 2026, dengan riwayat update yang sudah dilaporkan.",
  size=8.8, italic=True, color=GRAY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
p("Rencana kumulatif per akhir bulan SPK:", bold=True, space_after=3)
table(["Bulan", "1", "2", "3", "4", "5", "6", "7", "8", "9"], [
    ["Akhir bulan", "11 Jul", "11 Agu", "11 Sep", "11 Okt", "11 Nov", "11 Des", "11 Jan", "11 Feb", "11 Mar"],
    ["Rencana", "5%", "10%", "31%", "52%", "66%", "78%", "90%", "95%", "100%"],
], [0.95] + [0.62] * 9, bold_first=True, font=8.6)
p("Riwayat progres aktual yang sudah dilaporkan:", bold=True, space_after=3)
table(["Tanggal", "Aktual", "Update"], [
    ["24 Jul 2026", "39%", "Rapat LGU–Pertamina: rantai GLD–CH–Gateway–Server end-to-end, TCN LPG ≥92%, failover CH"],
    ["4 Sep 2026", "44%", "Survey lokasi RU IV Cilacap selesai (9–10 Agu), push alarm otomatis teruji, AI on-device"],
    ["17 Sep 2026", "49%", "Uji ketahanan RF terhadap interferensi, checklist & pembagian persiapan instalasi Cilacap"],
    ["30 Sep 2026", "61%", "Desain rinci, prototipe, dan persiapan HSE/izin sisi LGU 100%"],
    ["17 Nov 2026", "66%", "FAT 7/7 lulus + 3 laporan uji lab, MoC 15769/RU IV, survey RU VI Balongan"],
    ["14 Des 2026", "72%", "Perangkat, server & gas chamber semua RU siap; persiapan RU VI Balongan; rebaseline ke SPK-002"],
], [1.1, 0.7, 4.7])

# ---------------------------------------------------------------- 3. Rincian
doc.add_heading("3. Rincian Progres per Item Pekerjaan", level=1)
p("Bobot dalam persen terhadap total nilai Field Testing. Kontribusi = bobot × progres.")
ITEMS = [
    ("Personel & kantor (9 bulan penugasan)", 46.7, 67.4, "LGU", "6 dari 9 bulan berjalan"),
    ("Hardware 6 RU: GLD, mounting kit, CH, Gateway", 31.7, 100, "LGU", "Perangkat semua RU siap; FAT 7/7 lulus"),
    ("Material & server RU VI (realokasi)", 3.1, 90, "LGU", "Box Ex d, gland, plug dibeli; PC server dari lab"),
    ("RU II — persiapan", 1.1, 75, "LGU", "Perangkat, server & chamber siap; survey belum dibuka RU"),
    ("RU II — di kilang", 1.7, 0, "Kilang", "Menunggu akses/izin RU"),
    ("RU III — persiapan", 1.1, 75, "LGU", "Perangkat, server & chamber siap; survey belum dibuka RU"),
    ("RU III — di kilang", 1.6, 0, "Kilang", "Menunggu akses/izin RU"),
    ("RU IV — persiapan", 1.2, 100, "LGU", "Survey 9–10 Agu, MoC 15769; perangkat, server & chamber siap"),
    ("RU IV — di kilang", 1.7, 0, "Kilang", "Menunggu sertifikat Ex (MoC 15769)"),
    ("RU V — persiapan", 1.3, 75, "LGU", "Perangkat, server & chamber siap; survey belum dibuka RU"),
    ("RU V — di kilang", 1.9, 0, "Kilang", "Menunggu akses/izin RU"),
    ("RU VI — persiapan", 1.1, 100, "LGU", "Survey 17 Nov, rencana instalasi; perangkat & server siap"),
    ("RU VI — di kilang", 1.7, 0, "Kilang", "Menunggu jadwal & izin RU VI"),
    ("RU VII — persiapan", 1.7, 75, "LGU", "Perangkat, server & chamber siap; survey belum dibuka RU"),
    ("RU VII — di kilang", 2.5, 0, "Kilang", "Menunggu akses/izin RU"),
]
rows = []
for i, (nm, w, pr, sc, note) in enumerate(ITEMS, 1):
    c = lambda x: f"{x:.1f}".replace(".", ",") + "%"
    rows.append([str(i), nm, c(w), f"{pr:g}".replace(".", ",") + "%", c(w * pr / 100), sc, note])
rows.append(["", "Total", "100%", "", "72,0%", "", "Rencana per 14 Des: 78,7%"])
tbl = table(["#", "Item pekerjaan", "Bobot", "Progres", "Kontribusi", "Scope", "Bukti / keterangan"], rows,
            [0.3, 1.75, 0.55, 0.6, 0.7, 0.55, 2.05], font=8.4)
p("Ringkasan per scope:", bold=True, space_after=3)
table(["Scope", "Bobot", "Progres scope", "Kontribusi ke total"], [
    ["Dalam kendali LGU (perangkat, server, chamber, persiapan RU, personel)", "88,8%", "81,1%", "72,0%"],
    ["Butuh akses kilang (dataset on-site, training, pasang, commissioning, SAT)", "11,2%", "0%", "0%"],
    ["Total", "100%", "", "72,0%"],
], [3.6, 0.8, 1.0, 1.1], bold_first=True)
box("Paket instalasi tiap RU dibagi 40% persiapan LGU dan 60% pekerjaan di kilang, dan biaya personel diakui "
    "per bulan penugasan. Kedua asumsi ini dipakai tim untuk menggambarkan pembagian scope secara adil; "
    "keduanya dapat dibahas bila Pertamina memakai metode penilaian yang berbeda.",
    kind="warn", label="Catatan metode.")

# ---------------------------------------------------------------- 4. Per RU
doc.add_heading("4. Status per Refinery Unit", level=1)
table(["RU", "Persiapan LGU", "Di kilang", "Status / penghambat"], [
    ["RU II Dumai", "75%", "0%", "Perangkat, server & gas chamber siap; survey menunggu RU membuka akses"],
    ["RU III Plaju", "75%", "0%", "Perangkat, server & gas chamber siap; survey menunggu RU membuka akses"],
    ["RU IV Cilacap", "100%", "0%", "Survey selesai; MoC 15769 (4 GLD, 5 CH, JB-01, 1 GW, PC server di SRU); titik GLD di Class I Div. 2 — pemasangan GLD menunggu sertifikat Ex, infrastruktur boleh disiapkan lebih dulu"],
    ["RU V Balikpapan", "75%", "0%", "Perangkat, server & gas chamber siap; survey menunggu RU membuka akses"],
    ["RU VI Balongan", "100%", "0%", "Survey 17 Nov; rencana instalasi, cable schedule & diagram lokasi disusun; box Ex d + PSU dipesan; menunggu jadwal & izin kerja RU VI"],
    ["RU VII Kasim", "75%", "0%", "Perangkat, server & gas chamber siap; survey menunggu RU membuka akses"],
], [1.15, 0.95, 0.75, 3.65], bold_first=True)
p("Pola kerja di setiap RU sama: gas chamber portable dibawa ke kantor kilang, dataset diambil on-site, model "
  "AI dilatih dan diuji (inference) di lokasi, model dimasukkan ke firmware GLD, lalu perangkat dipasang, "
  "di-commissioning, dan diuji SAT. Dengan perangkat dan server yang sudah siap, sisa pekerjaan di tiap RU "
  "dapat dijalankan segera setelah akses dan izin dari kilang tersedia.")

# ---------------------------------------------------------------- 5. Perkembangan
doc.add_heading("5. Perkembangan Sejak 17 November 2026", level=1)
table(["Tanggal", "Kegiatan", "Kategori"], [
    ["17 Nov", "Site survey RU VI Balongan: 2 lokasi area WHB; GLD di area bawah bersuhu aman, risiko rendah; tanpa baterai (24 VDC)", "Milestone"],
    ["26–27 Nov", "Konfigurasi instalasi RU VI: 2 GLD, CH-1 di antaranya, CH-2 di luar struktur, Gateway di tepi atap; model 3D lokasi", "Dokumen"],
    ["1 Des", "Keputusan rapat: box Ex d disuplai LGU, berisi PSU; panel RU VI hanya feeder 220 VAC", "Rapat"],
    ["7 Des", "SPK-002 Field Testing & SPK-001 Assessment resmi diterima; box Ex d dipesan", "Milestone"],
    ["8 Des", "RAB sesuai harga SPK untuk project control; PC server dipinjamkan dari lab LGU untuk RU VI", "Dokumen"],
    ["8–14 Des", "Dokumen RU VI disinkronkan ke pengadaan riil: box Ex d 350×300×230 mm (6 entry M20×1,5), PSU 24 V & 5 V, kabel N2XRY; diagram lokasi perangkat; spesifikasi PC server & jaringan", "Dokumen"],
    ["14 Des", "Kurva-S disusun ulang ke SPK-002: 72% vs rencana 79%", "Laporan"],
], [0.95, 4.55, 1.0], status_col=None)

# ---------------------------------------------------------------- 6. Termin
doc.add_heading("6. Status Termin Field Testing", level=1)
table(["Termin", "Porsi", "Status"], [
    ["Termin 1", "20%", "Selesai — Laporan Termin 1 rev 0.3 dengan Laporan FAT (7/7 lulus lab) dan 3 Laporan Uji Lab (Oktober 2026)"],
    ["Termin 2", "30%", "Belum — terkait instalasi & commissioning di kilang"],
    ["Termin 3", "30%", "Belum — terkait field trial & evaluasi"],
    ["Termin 4", "20%", "Belum — laporan akhir"],
], [0.9, 0.7, 4.9], status_col=2, bold_first=True)
p("Posisi termin dilaporkan terpisah dari Kurva-S: Kurva-S mengukur progres pekerjaan, sedangkan termin "
  "mengikuti milestone pembayaran yang dinilai Pertamina.", size=9.4, italic=True, color=GRAY)

# ---------------------------------------------------------------- 7. Kendala
doc.add_heading("7. Kendala & Tindak Lanjut", level=1)
table(["Kendala", "Dampak", "Tindak lanjut", "Pihak"], [
    ["Akses, izin kerja, dan jadwal di kilang", "Pekerjaan di kilang (bobot 11%) belum bisa dimulai di semua RU", "Minta jadwal survey/instalasi per RU; dukungan Pertamina pusat untuk membuka akses", "Pertamina & LGU"],
    ["Pemasangan GLD RU IV menunggu sertifikat Ex (MoC 15769)", "Field trial RU IV tertunda", "Kawal sertifikasi; siapkan infrastruktur lebih dulu; kaji titik tidak terklasifikasi", "LGU & RU IV"],
    ["Jadwal & izin kerja RU VI Balongan", "Instalasi RU VI belum terjadwal", "Konfirmasi jadwal mobilisasi setelah box Ex d tiba", "RU VI & LGU"],
    ["Kabel lapangan RU VI belum final", "BoQ dan ukuran gland belum terkunci", "Tetapkan jenis kabel & kode gland, lalu perbarui cable schedule", "LGU"],
], [1.7, 1.5, 2.2, 1.1])
p("Proyeksi: bila akses ke RU VI dan RU IV terbuka pada Januari 2027, pekerjaan di kilang dapat dimulai "
  "dengan perangkat yang sudah siap, sehingga progres diperkirakan ±84% pada akhir Januari 2027. Proyeksi ini "
  "bersyarat pada jadwal dan izin dari kilang.", size=9.8)

# ---------------------------------------------------------------- 8. Rujukan
doc.add_heading("8. Dokumen Rujukan", level=1)
table(["No", "Dokumen", "Keterangan"], [
    ["01", "Laporan Status Proyek GLD Tahap 2", "17 November 2026 — progres 66%"],
    ["02", "Dashboard Proyek GLD (HTML & PDF)", "Kurva-S & Gantt per 14 Desember"],
    ["03", "Kurva-S SPK GLD Tahap 2 (Excel)", "Perhitungan bobot & progres per item, 14 Desember"],
    ["04", "Laporan Termin 1 Field Testing rev 0.3 + Laporan FAT", "Oktober 2026"],
    ["05", "MoC No. 15769/RU IV & HAC area SRU", "Dokumen Pertamina, 2–3 November"],
    ["06", "Rencana Instalasi GLD RU VI Balongan, cable schedule, diagram lokasi", "26 November – 14 Desember"],
    ["07", "Spesifikasi PC Server & Jaringan RU VI", "14 Desember"],
], [0.6, 3.4, 2.5], bold_first=True)

doc.save(OUT)
print("written", OUT)
