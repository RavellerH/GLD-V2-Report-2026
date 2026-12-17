"""Daftar Persiapan Instalasi GLD RU VI Balongan (checklist keberangkatan) — Excel.

Output: Deliverables/Instalasi_GLD_RU-VI_Balongan/Daftar_Persiapan_Instalasi_GLD_RU-VI_Balongan.xlsx
Tanpa harga (repo publik). Status per 9 Des 2026.
"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Deliverables", "Instalasi_GLD_RU-VI_Balongan",
                   "Daftar_Persiapan_Instalasi_GLD_RU-VI_Balongan.xlsx")

S_DONE, S_BDG, S_PROG, S_NO, S_CONF = "Sudah", "Sudah di Bandung", "Proses", "Belum", "Perlu konfirmasi"
T, NT = "Teknis", "Non-teknis"
# Kategori PIC: Teknis = engineering (perangkat, rakit, konfigurasi, uji, dokumen teknis/HSE);
# Non-teknis = pengadaan, fabrikasi order, administrasi, logistik, koordinasi jadwal/izin.
NON_TEKNIS = {"B.3", "B.8", "B.9", "C.1", "C.2", "C.3", "C.4", "D.1", "D.2", "D.3", "D.4", "D.5",
              "E.1", "E.2", "F.6", "G.6", "H.3", "I.1", "I.2", "I.5", "J.1", "J.2", "J.3", "J.4", "J.5"}


SECTIONS = [
    ("A. PERANGKAT GLD (DISIAPKAN & DIBAWA LGU)", [
        ("Gas Leak Detector (GLD-01, GLD-02)", "24 VDC, tanpa baterai; firmware dgn temperature cut-off & fan hanya saat sampling", 2, "unit", "LGU", S_NO, ""),
        ("Cluster Head CH-01", "Catu 5 VDC dari box Ex e (di bawah struktur WHB)", 1, "unit", "LGU", S_NO, ""),
        ("Cluster Head CH-02 + panel surya 10 Wp", "Di luar struktur, panel surya ± 2,5 m di bawah unit CH", 1, "set", "LGU", S_NO, "Panel surya belum dibeli"),
        ("Gateway + adaptor 5 VDC + antena", "Di tepi atap carport kantor; adaptor di dalam kantor", 1, "set", "LGU", S_NO, ""),
        ("Router Wi-Fi 2,4 GHz", "Jaringan lokal Gateway → PC server", 1, "unit", "LGU", S_NO, ""),
        ("PC server (pinjaman lab LGU)", "Sementara sampai PC dari IT RU VI datang; aplikasi, broker MQTT & database terpasang", 1, "unit", "LGU", S_NO, "Arahan 8 Des"),
        ("Kelengkapan PC server", "Monitor, keyboard, mouse, kabel LAN Cat6 patch, stop kontak", 1, "set", "LGU", S_CONF, "Monitor perlu dipastikan (RU VI / LGU)"),
    ]),
    ("B. BOX Ex e BERISI PSU (DISUPLAI LGU)", [
        ("Box panel explosion-proof Ex eb (MAM MAMJB04)", "350×300×230 mm, brand MAM, entry M20 dibuat penjual", 1, "unit", "LGU", S_BDG, "Di ekspedisi Pasteur, perlu diambil; pelunasan menunggu approval RAB"),
        ("Cable gland Ex e M20 armoured", "Paket dari penjual box (5 pcs)", 5, "pcs", "LGU", S_BDG, "Cek rentang bore vs OD kabel"),
        ("Cable gland Ex e M20 armoured — tambahan", "Untuk GLD-01/02, CH-01 & cadangan (total kebutuhan 8)", 3, "pcs", "LGU", S_NO, "Pastikan ukuran ulir entry casing GLD"),
        ("Stopping plug Ex e M20", "Penutup entry cadangan box", 1, "pcs", "LGU", S_BDG, ""),
        ("PSU 24 VDC Mean Well MDR-60-24", "1 terpasang + 1 cadangan", 2, "unit", "LGU", S_DONE, "Sudah dibeli 2 Des"),
        ("PSU 5 VDC Mean Well MDR-60-5", "Untuk CH-01", 1, "unit", "LGU", S_DONE, "Sudah dibeli 2 Des"),
        ("MCB 2P C6A + rel DIN", "Proteksi input 220 VAC di dalam box", 1, "set", "LGU", S_DONE, "Sudah dibeli"),
        ("Terminal fuse berindikator + terminal block", "Fuse 2 A GLD-01, 2 A GLD-02, 3 A CH-01; terminal L/N/PE, +24/0, +5/0", 1, "set", "LGU", S_NO, ""),
        ("Kabel NYAF 1,5 mm², ferrule, label", "Wiring internal box", 1, "set", "LGU", S_NO, ""),
        ("Perakitan PSU di dalam box + uji bench", "Rakit di Bandung, uji tegangan output & beban sebelum dikirim", 1, "lot", "LGU", S_NO, "Setelah box & terminal tersedia"),
    ]),
    ("C. KABEL & JALUR KABEL", [
        ("Kabel 220 VAC armoured 3×2,5 mm²", "XLPE/SWA 0,6/1 kV FR; outlet/panel RU VI → box Ex e", 1, "roll 50 m", "LGU", S_NO, "Panjang final setelah lokasi outlet dipastikan"),
        ("Kabel DC armoured 2×2,5 mm²", "XLPE/SWA 0,6/1 kV FR; box → GLD-01, GLD-02, CH-01", 2, "roll 50 m", "LGU", S_NO, "Cek OD terhadap gland"),
        ("Kabel daya Gateway 2C 1,5 mm² outdoor", "Adaptor di kantor → Gateway di atap", 1, "roll 50 m", "LGU", S_NO, ""),
        ("Conduit & klem jalur kabel Gateway", "Tahan UV, sealant tembusan dinding", 1, "lot", "LGU", S_NO, ""),
    ]),
    ("D. BRACKET, DUDUKAN & TIANG", [
        ("Bracket GLD (pelat U-bolt SS304)", "Pelat 250×250×5 mm + 2 U-bolt 2\" M10", 2, "set", "LGU", S_NO, "Fabrikasi bengkel 3–5 hari kerja"),
        ("Bracket Cluster Head", "Galvanis + U-bolt 2\"", 2, "set", "LGU", S_NO, ""),
        ("Bracket panel surya CH-02", "Galvanis, sudut kemiringan dapat diatur", 1, "set", "LGU", S_NO, ""),
        ("Dudukan Gateway (siku L50×50×5 HDG)", "± 0,5 m + kaki, dibaut ke tepi atap (tanpa las)", 1, "set", "LGU", S_NO, ""),
        ("Stanchion 2\" HDG + pengecoran/anchor", "GLD 1 m ×2, CH-01 1,5 m, CH-02 6 m", 4, "set", "RU VI", S_CONF, "Disediakan RU VI (penawaran 4 Des)"),
    ]),
    ("E. AKSESORIS & GROUNDING", [
        ("Aksesoris terminasi", "Skun/ferrule, heat-shrink, label kabel, cable tie, earth tag", 3, "set", "LGU", S_NO, ""),
        ("Material grounding", "NYA 6 mm², earth clamp, skun; GLD-01, GLD-02, box, CH-01, CH-02", 5, "set", "LGU", S_NO, ""),
    ]),
    ("F. PERSIAPAN TEKNIS DI BANDUNG (SEBELUM BERANGKAT)", [
        ("Firmware GLD final", "Temperature cut-off, fan hanya saat sampling, label/ID perangkat", 2, "unit", "LGU", S_NO, ""),
        ("Konfigurasi jaringan LoRa", "ID node, routing GLD → CH-01 → CH-02 → GW", 1, "lot", "LGU", S_NO, ""),
        ("Setup PC server", "Broker MQTT, backend, database, dashboard; akun & kolom Area RU VI", 1, "lot", "LGU", S_NO, ""),
        ("Uji end-to-end di lab", "Semua perangkat Balongan dirangkai: data normal & alarm push sampai dashboard", 1, "lot", "LGU", S_NO, "Kriteria mengacu C-1…C-8 Rencana Instalasi"),
        ("Nulling / kalibrasi awal sensor", "Di udara bersih, catat hasil per unit", 2, "unit", "LGU", S_NO, ""),
        ("Packing & label pengiriman", "Per perangkat + daftar isi koli", 1, "lot", "LGU", S_NO, ""),
    ]),
    ("G. ALAT KERJA, ALAT UJI & APD", [
        ("Multimeter & tang ampere", "Uji tegangan 24/5 VDC & arus", 1, "set", "LGU", S_NO, ""),
        ("Insulation tester", "Uji isolasi kabel sebelum energize", 1, "unit", "LGU", S_CONF, "Bisa pinjam pelaksana RU VI"),
        ("Tool kit terminasi", "Crimper, stripper, obeng, kunci pas/ring, kunci gland", 1, "set", "LGU", S_NO, ""),
        ("Laptop + kabel USB/serial", "Konfigurasi GLD/CH/GW & cek log", 2, "unit", "LGU", S_NO, ""),
        ("Gas uji untuk tes alarm", "Hanya bila diizinkan RU VI (izin bawa gas ke kilang)", 1, "lot", "LGU", S_CONF, "Konfirmasi ke HSE RU VI"),
        ("APD tim", "Helm, safety shoes, coverall, kacamata, sarung tangan", 1, "set/orang", "LGU", S_NO, ""),
    ]),
    ("H. DOKUMEN", [
        ("Rencana Instalasi rev 0.5, Skenario, Cable Schedule", "Cetak + softcopy", 1, "set", "LGU", S_DONE, "Ada di folder Instalasi RU VI"),
        ("JSA / permohonan izin kerja (PTW)", "Sesuai format RU VI", 1, "set", "LGU + RU VI", S_NO, ""),
        ("Daftar personel & dokumen masuk kilang", "Nama, KTP, surat tugas, MCU/induksi HSE bila disyaratkan", 1, "set", "LGU", S_NO, ""),
        ("Form berita acara instalasi & commissioning", "Termasuk checklist C-1…C-8", 1, "set", "LGU", S_NO, ""),
        ("Datasheet box Ex e, gland, PSU", "Untuk HSE/Reliability RU VI", 1, "set", "LGU", S_NO, "Minta sertifikat box ke penjual"),
    ]),
    ("I. KONFIRMASI KE RU VI SEBELUM BERANGKAT", [
        ("Tanggal mobilisasi & PIC lapangan RU VI", "", 1, "—", "RU VI", S_CONF, ""),
        ("Izin kerja (PTW) & persetujuan HSE titik GLD", "Area risiko rendah selama sertifikat Ex belum terbit", 1, "—", "RU VI", S_CONF, ""),
        ("Sumber 220 VAC + MCB (disarankan RCD 30 mA)", "Feeder ke box Ex e; lokasi outlet/panel & jaraknya", 1, "—", "RU VI", S_CONF, ""),
        ("Persetujuan 220 VAC masuk area proses via box Ex e", "", 1, "—", "RU VI", S_CONF, ""),
        ("Pelaksana instalasi & stanchion", "Pengecoran/anchor, izin bor lantai beton", 1, "—", "RU VI", S_CONF, ""),
        ("Akses atap kantor & jalur kabel Gateway", "", 1, "—", "RU VI", S_CONF, ""),
        ("Lokasi PC server, stop kontak/UPS & izin PC pinjaman", "Termasuk jaringan intranet bila dashboard dibuka dari kantor", 1, "—", "RU VI", S_CONF, ""),
    ]),
    ("J. LOGISTIK & ADMINISTRASI", [
        ("Pelunasan box Ex e (50%)", "Menunggu approval RAB Project Control", 1, "—", "LGU", S_PROG, ""),
        ("Pengambilan box di ekspedisi", "Ekspedisi Pasteur, Bandung", 1, "—", "LGU", S_NO, ""),
        ("Pengadaan material sisa (gland tambahan, kabel, terminal, bracket, aksesoris)", "Sesuai RAB material 4 Des", 1, "lot", "LGU", S_NO, ""),
        ("Pengiriman barang Bandung → Balongan", "Ekspedisi darat + packing", 1, "lot", "LGU", S_NO, ""),
        ("Transport & akomodasi tim", "Jumlah orang & tanggal menyusul", 1, "lot", "LGU", S_NO, ""),
    ]),
]

THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
HDR = PatternFill("solid", fgColor="1F3864")
SEC = PatternFill("solid", fgColor="D9E1F2")
F = lambda **k: Font(name="Arial", size=k.pop("size", 9), **k)
WRAP = Alignment(wrap_text=True, vertical="center")
CEN = Alignment(horizontal="center", vertical="center", wrap_text=True)


def build():
    wb = Workbook()
    ws = wb.active
    ws.title = "Persiapan Balongan"
    N = 10
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=N)
    ws["A1"] = "DAFTAR PERSIAPAN INSTALASI GLD — RU VI BALONGAN"
    ws["A1"].font = F(size=13, bold=True); ws["A1"].alignment = Alignment(horizontal="center")
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=N)
    ws["A2"] = ("Status per 9 Desember 2026. Lingkup: 2 GLD, CH-01 (5 VDC), CH-02 (panel surya), 1 Gateway, box Ex e berisi PSU, "
                "PC server pinjaman LGU. Acuan: Rencana Instalasi rev 0.5 & penawaran material 4 Des 2026. Kolom PIC (Teknis/Non-teknis) dan Status dapat dipilih dari daftar.")
    ws["A2"].font = F(size=8, italic=True); ws["A2"].alignment = Alignment(horizontal="center", wrap_text=True)
    ws.row_dimensions[2].height = 26

    r = 4
    heads = ["No", "Item", "Spesifikasi / Keterangan", "Qty", "Satuan", "Pihak", "PIC", "Status", "Catatan", "Tgl selesai"]
    for c, h in enumerate(heads, 1):
        x = ws.cell(r, c, h); x.font = F(bold=True, color="FFFFFF"); x.fill = HDR; x.alignment = CEN; x.border = BORDER
    ws.row_dimensions[r].height = 22
    first = r + 1
    dv = DataValidation(type="list", formula1=f'"{S_DONE},{S_BDG},{S_PROG},{S_NO},{S_CONF}"', allow_blank=True)
    ws.add_data_validation(dv)
    dvp = DataValidation(type="list", formula1=f'"{T},{NT}"', allow_blank=True)
    ws.add_data_validation(dvp)
    for title, items in SECTIONS:
        r += 1
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=N)
        x = ws.cell(r, 1, title); x.font = F(bold=True); x.fill = SEC
        for c in range(1, N + 1):
            ws.cell(r, c).border = BORDER; ws.cell(r, c).fill = SEC
        code = title.split(".")[0]
        for i, (item, spec, q, sat, pic, st, note) in enumerate(items, 1):
            r += 1
            no = f"{code}.{i}"
            vals = [no, item, spec, q, sat, pic, NT if no in NON_TEKNIS else T, st, note, None]
            for c, v in enumerate(vals, 1):
                x = ws.cell(r, c, v); x.font = F(); x.border = BORDER
                x.alignment = CEN if c in (1, 4, 5, 6, 7, 8, 10) else WRAP
            dv.add(f"H{r}"); dvp.add(f"G{r}")
            longest = max(len(item) / 34, len(spec) / 46, len(note) / 34)
            ws.row_dimensions[r].height = 15 if longest <= 1 else (26 if longest <= 2 else 38)
    last = r
    colors = {S_DONE: "C6EFCE", S_BDG: "C6EFCE", S_PROG: "FFEB9C", S_NO: "FFC7CE", S_CONF: "FFF2CC"}
    for s, col in colors.items():
        ws.conditional_formatting.add(f"H{first}:H{last}",
                                      FormulaRule(formula=[f'$H{first}="{s}"'], fill=PatternFill("solid", fgColor=col)))

    r = last + 2
    ws.cell(r, 2, "Rekap status").font = F(bold=True)
    for c, h in enumerate([T, NT, "Total"], 3):
        x = ws.cell(r, c, h); x.font = F(bold=True); x.alignment = CEN
    sts = [S_DONE, S_BDG, S_PROG, S_NO, S_CONF]
    rng = lambda col: f"${col}${first}:${col}${last}"
    for i, st in enumerate(sts, 1):
        rr = r + i
        ws.cell(rr, 2, st).font = F()
        ws.cell(rr, 3, f'=COUNTIFS({rng("G")},C${r},{rng("H")},$B{rr})').font = F()
        ws.cell(rr, 4, f'=COUNTIFS({rng("G")},D${r},{rng("H")},$B{rr})').font = F()
        ws.cell(rr, 5, f"=C{rr}+D{rr}").font = F()
    rt = r + len(sts) + 1
    ws.cell(rt, 2, "Total item").font = F(bold=True)
    for c in "CDE":
        ws[f"{c}{rt}"] = f"=SUM({c}{r + 1}:{c}{rt - 1})"; ws[f"{c}{rt}"].font = F(bold=True)
    for rr in range(r + 1, rt + 1):
        for c in (3, 4, 5):
            ws.cell(rr, c).alignment = CEN

    for col, w in zip("ABCDEFGHIJ", [6, 34, 46, 6, 10, 11, 12, 16, 34, 11]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A5"
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "4:4"
    wb.save(OUT)
    print("written", OUT)


if __name__ == "__main__":
    build()
