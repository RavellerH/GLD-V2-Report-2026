# -*- coding: utf-8 -*-
"""Dasar Rencana Kurva-S Field Testing (SPK-002) — lampiran Laporan Progres Field Testing 14 Des 2026.

Output: Deliverables/Dasar_Rencana_Kurva_S_Field_Testing_SPK002.docx (PDF via docx_to_pdf_with_toc.py)
Bobot ditulis dalam persen saja; nilai rupiah RAB ada di Excel internal (Google Drive), tidak di repo."""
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
OUT = os.path.join(REPO, "Deliverables", "Dasar_Rencana_Kurva_S_Field_Testing_SPK002.docx")


DOC_NO = "LGU/GLD/LAP-FT/2026-003-A"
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



# ---------------------------------------------------------------- cover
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
doc.add_paragraph().paragraph_format.space_after = Pt(10)
p("LAMPIRAN LAPORAN PROGRES", size=10, bold=True, color=GRAY, space_after=4)
title = doc.add_heading(level=0)
tr = title.add_run("Dasar Rencana Kurva-S Field Testing")
tr.font.size = Pt(20); tr.font.bold = True; tr.font.color.rgb = NAVY
p(f"SPK-002 — Field Testing GLD di 6 Unit Kilang  ·  {DOC_NO}  ·  Rev. {REVISION}  ·  {DOC_DATE}",
  size=10.5, color=GRAY, space_after=12)

header = sec.header
header.is_linked_to_previous = False
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hr = hp.add_run("Dasar Rencana Kurva-S Field Testing GLD Tahap 2  |  Internal — Konfidensial")
hr.font.size = Pt(8); hr.font.color.rgb = GRAY; hr.font.italic = True
fp = sec.footer.paragraphs[0]
fr = fp.add_run(f"{DOC_NO}  ·  Rev. {REVISION}  ·  {DOC_DATE}  ·  Halaman ")
add_field(fp, "PAGE", "1")
fp.add_run(" dari ")
add_field(fp, "NUMPAGES", "1")
for run in fp.runs:
    run.font.size = Pt(8); run.font.color.rgb = GRAY

p("Dokumen ini menjelaskan dari mana garis rencana pada Kurva-S Field Testing berasal: sumber jadwal, cara "
  "pembobotan, rencana per item per bulan, dan cara menghitung angka rencana pada tanggal laporan (79% per "
  "14 Desember 2026). Lampiran dari Laporan Progres Field Testing GLD Tahap 2 (LGU/GLD/LAP-FT/2026-003).")

doc.add_heading("1. Sumber Rencana", level=1)
table(["Sumber", "Yang diambil"], [
    ["SPK-002 Field Testing GLD di 6 Unit Kilang (di bawah Kontrak Payung SP-26015)", "Durasi 9 bulan sejak kick-off; termin 20/30/30/20%"],
    ["Kick-off proyek dengan Pertamina, 12 Juni 2026", "Titik nol Kurva-S; akhir bulan ke-n = tanggal 11 bulan berikutnya"],
    ["Proposal Field Testing versi kesepakatan harga — jadwal pelaksanaan (Bab 13)", "Urutan tahapan per bulan (tabel 2)"],
    ["RAB sesuai harga SPK", "Bobot tiap item = nilai item ÷ total nilai RAB Field Testing"],
], [3.4, 3.1], bold_first=True)
p("Nilai rupiah RAB tidak dicantumkan di dokumen ini; bobot ditulis dalam persen. Rincian nilai ada di file "
  "Excel Kurva-S SPK internal LGU.", size=9.4, italic=True, color=GRAY)

doc.add_heading("2. Jadwal Pelaksanaan SPK-002", level=1)
table(["Bulan", "Periode", "Tahapan"], [
    ["1–2", "12 Jun – 11 Agu 2026", "Desain rinci (DED) & persiapan"],
    ["3–4", "12 Agu – 11 Okt 2026", "Pengadaan perangkat & FIT/FAT"],
    ["5", "12 Okt – 11 Nov 2026", "Instalasi & commissioning RU II, III, IV"],
    ["6–7", "12 Nov 2026 – 11 Jan 2027", "Instalasi & commissioning RU V, VI, VII"],
    ["8", "12 Jan – 11 Feb 2027", "Evaluasi field trial"],
    ["9", "12 Feb – 11 Mar 2027", "Laporan akhir"],
], [0.8, 1.9, 3.8], bold_first=True)

doc.add_heading("3. Aturan Penjadwalan per Item", level=1)
table(["Item", "Bobot", "Cara dijadwalkan dalam rencana"], [
    ["Personel & kantor", "46,7%", "Diakui merata per bulan penugasan: 1/9 per bulan (RAB dihitung orang-bulan)"],
    ["Hardware 6 RU (GLD, mounting kit, CH, Gateway)", "31,7%", "Bulan 3–4 (pengadaan & FIT): 50% di akhir bulan 3, 100% di akhir bulan 4"],
    ["Material & server RU VI (realokasi)", "3,1%", "Bulan 6–7, ikut jadwal instalasi RU VI"],
    ["Instalasi RU II, III, IV", "9,2%", "Selesai dalam bulan 5"],
    ["Instalasi RU V, VI, VII", "10,3%", "Bulan 6–7: 50% di akhir bulan 6, 100% di akhir bulan 7"],
], [2.3, 0.7, 3.5], bold_first=True)
p("Paket instalasi tiap RU dipecah menjadi 40% persiapan oleh LGU (perangkat, gas chamber, server, survey, "
  "rencana instalasi) dan 60% pekerjaan di kilang (dataset on-site, training & inference, pemasangan, "
  "commissioning, SAT). Pemecahan ini hanya memengaruhi penilaian aktual; di garis rencana keduanya "
  "dijadwalkan pada bulan yang sama.")

doc.add_heading("4. Rencana per Item per Bulan", level=1)
p("Angka sel = rencana progres kumulatif item pada akhir bulan. Baris terakhir = rencana kumulatif proyek "
  "(Σ bobot × progres item).", size=9.6)
ITEMS = [
    ("Personel & kantor", 46.7, [11.1, 22.2, 33.3, 44.4, 55.6, 66.7, 77.8, 88.9, 100]),
    ("Hardware 6 RU", 31.7, [0, 0, 50, 100, 100, 100, 100, 100, 100]),
    ("Material & server RU VI", 3.1, [0, 0, 0, 0, 0, 50, 100, 100, 100]),
    ("RU II — persiapan", 1.1, [0, 0, 0, 0, 100, 100, 100, 100, 100]),
    ("RU II — di kilang", 1.7, [0, 0, 0, 0, 100, 100, 100, 100, 100]),
    ("RU III — persiapan", 1.1, [0, 0, 0, 0, 100, 100, 100, 100, 100]),
    ("RU III — di kilang", 1.6, [0, 0, 0, 0, 100, 100, 100, 100, 100]),
    ("RU IV — persiapan", 1.2, [0, 0, 0, 0, 100, 100, 100, 100, 100]),
    ("RU IV — di kilang", 1.7, [0, 0, 0, 0, 100, 100, 100, 100, 100]),
    ("RU V — persiapan", 1.3, [0, 0, 0, 0, 0, 50, 100, 100, 100]),
    ("RU V — di kilang", 1.9, [0, 0, 0, 0, 0, 50, 100, 100, 100]),
    ("RU VI — persiapan", 1.1, [0, 0, 0, 0, 0, 50, 100, 100, 100]),
    ("RU VI — di kilang", 1.7, [0, 0, 0, 0, 0, 50, 100, 100, 100]),
    ("RU VII — persiapan", 1.7, [0, 0, 0, 0, 0, 50, 100, 100, 100]),
    ("RU VII — di kilang", 2.5, [0, 0, 0, 0, 0, 50, 100, 100, 100]),
]
fmt = lambda x: (f"{x:.1f}".rstrip("0").rstrip(".")).replace(".", ",")
rows = [[nm, fmt(w) + "%"] + [fmt(v) for v in pl] for nm, w, pl in ITEMS]
rows.append(["Rencana kumulatif", "100%", "5,2", "10,4", "31,4", "52,4", "66,1", "77,9", "89,6", "94,8", "100"])
table(["Item", "Bobot", "B1\n11 Jul", "B2\n11 Agu", "B3\n11 Sep", "B4\n11 Okt", "B5\n11 Nov", "B6\n11 Des",
       "B7\n11 Jan", "B8\n11 Feb", "B9\n11 Mar"], rows, [1.55, 0.5] + [0.49] * 9, font=7.8, bold_first=True)
p("Bobot per item dibulatkan ke satu desimal; total tepat 100% di file perhitungan.", size=8.8, italic=True, color=GRAY)

doc.add_heading("5. Rencana pada Tanggal Laporan", level=1)
p("Rencana per 14 Desember 2026 diinterpolasi linear di dalam bulan ke-7 (12 Desember 2026 – 11 Januari 2027), "
  "antara 77,9% (akhir bulan 6) dan 89,6% (akhir bulan 7): 77,9% + (89,6% − 77,9%) × 2/30 ≈ 78,7%, "
  "dibulatkan 79%. Aktual pada tanggal yang sama 72,0%, sehingga selisihnya −6,7 poin (dibulatkan −7).")
box("Tanpa pekerjaan di kilang, progres maksimum yang bisa dicapai LGU adalah 88,8% (seluruh bobot di luar item "
    "\"di kilang\"). Rencana SPK menempatkan seluruh instalasi selesai pada akhir bulan 7 (11 Januari 2027), "
    "sehingga setiap penundaan akses atau izin di kilang langsung menambah selisih terhadap rencana.",
    kind="warn", label="Catatan.")

doc.save(OUT)
print("written", OUT)
