"""Justifikasi pemilihan & keselamatan PSU (Mean Well MDR-60-24 / MDR-60-5) untuk box Ex e GLD RU VI Balongan. Tanpa harga."""
import os

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

from build_rencana_instalasi_balongan import ASSET, BLUE, bullet, figure, h, note, page_field, para, table

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "Deliverables", "Instalasi_GLD_RU-VI_Balongan",
                   "Justifikasi_Keselamatan_PSU_GLD_RU-VI_Balongan.docx")
DOC_NO = "LGU/GLD/JP-BLG/2026-001"
REV = "0.3"


def build():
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
    r = p2.add_run("Justifikasi Keselamatan PSU · Instalasi GLD RU VI Balongan"); r.font.size = Pt(8)
    c2.paragraphs[0].add_run().add_picture(os.path.join(ASSET, "logo_pertamina.png"), height=Inches(0.3))
    c2.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run(f"{DOC_NO} · Rev {REV} · Halaman "); r.font.size = Pt(8); page_field(fp)

    tp = d.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(2)
    r = tp.add_run("JUSTIFIKASI PEMILIHAN & KESELAMATAN PSU"); r.bold = True; r.font.size = Pt(15)
    r.font.color.rgb = RGBColor.from_string(BLUE)
    tp = d.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(10)
    r = tp.add_run("Catu daya 24 VDC (GLD) dan 5 VDC (Cluster Head) di dalam box Ex e — Field Test RU VI Balongan")
    r.bold = True; r.font.size = Pt(11)

    h(d, "1. Latar belakang")
    para(d, "Rapat koordinasi 30 November 2026 menetapkan bahwa PSU tidak dapat ditempatkan di panel safe area. PSU dipasang "
            "di dalam box explosion-proof Ex eb (MAM MAMJB04) bersertifikat di lapangan (dalam battery limit), dicatu 220 VAC dari outlet "
            "terdekat. 24 VDC untuk GLD dan 5 VDC untuk Cluster Head disediakan oleh dua PSU terpisah. Dokumen ini menjelaskan "
            "dasar pemilihan PSU dan aspek keselamatannya berdasarkan datasheet resmi pabrikan.")

    h(d, "2. PSU yang dipilih")
    table(d, ["Fungsi", "Model", "Output", "Beban", "Jumlah"], [
        ("Catu GLD-01 & GLD-02", "Mean Well MDR-60-24", "24 VDC 2,5 A (60 W)", "2 × ± 8 W ≈ 16 W (≈ 0,67 A)", "1 + 1 cadangan"),
        ("Catu CH-01", "Mean Well MDR-60-5", "5 VDC 10 A (50 W)", "1 Cluster Head (diukur saat uji lab)", "1"),
    ], [1.5, 1.45, 1.35, 1.85, 0.7], size=8.6)
    para(d, "Contoh acuan RU VI (TDK-Lambda DLP240-24-1, 240 W) sudah tidak diproduksi. MDR-60 dipilih karena kapasitasnya "
            "sesuai beban dan, berbeda dengan seri DIN rail 240 W, memiliki sertifikasi hazardous location (lihat 3a). "
            "Bodinya ramping (40 mm), sehingga box Ex e yang dibutuhkan lebih kecil.", size=9.5)

    h(d, "3. Justifikasi keselamatan (sumber: datasheet resmi MDR-60-SPEC, 25 Juli 2025)")
    table(d, ["Aspek", "Data pabrikan", "Arti untuk instalasi"], [
        ("a. Sertifikasi", "UL508, UL62368-1, TUV BS EN/EN62368-1, EAC TP TC 004; Class I, Div. 2, Group A, B, C, D "
                           "Hazardous Locations T4",
         "Disertifikasi untuk area berbahaya Class I Div 2 semua grup gas; suhu permukaan maks. 135 °C (T4). "
         "Lapisan perlindungan kedua di samping box Ex e."),
        ("b. Proteksi beban lebih", "105–150 % daya nominal, constant current limiting, pulih otomatis",
         "Hubung singkat di kabel/GLD tidak merusak PSU dan tidak memicu panas berlebih."),
        ("c. Proteksi tegangan lebih", "24 V: 31,2–36 V · 5 V: 6,25–7,25 V, output dimatikan",
         "Kegagalan regulator tidak meneruskan tegangan berlebih ke GLD/CH."),
        ("d. Isolasi", "I/P–O/P 3 kVAC; I/P–FG 2 kVAC; O/P–FG 0,5 kVAC; resistansi isolasi > 100 MΩ; arus bocor < 1 mA",
         "Sisi 220 VAC terisolasi galvanis dari sisi DC ke lapangan; terminal FG dihubungkan ke grounding box."),
        ("e. Suhu kerja", "−20 s/d +70 °C (dengan derating); 20–90 % RH non-condensing",
         "Beban 24 V hanya ± 27 % dari nominal, jauh di bawah kurva derating walau box terkena panas matahari."),
        ("f. Panas yang dibuang", "Efisiensi 87 % (24 V), 78 % (5 V)",
         "Rugi daya 24 V ≈ 2,4 W pada beban 16 W; total panas di dalam box diperkirakan < 5 W."),
        ("g. EMC", "Emisi EN55032 Class B; imunitas EN61000-6-2 (heavy industry)",
         "Sesuai lingkungan industri; tidak mengganggu radio LoRa GLD/CH."),
        ("h. Mekanik & keandalan", "DIN rail TS35; getaran IEC60068-2-6; MTBF 489,9 rb jam (MIL-HDBK-217F)",
         "Pemasangan rel DIN di dalam box; tahan getaran area proses."),
    ], [1.3, 2.75, 2.8], size=8.3)

    h(d, "4. Box BOX-01 dan cable gland (data sertifikat)")
    table(d, ["Item", "Data sertifikat", "Catatan"], [
        ("Box BOX-01", "MAM Explosion-proof Technology (Shanghai), terminal box MAMJB04; EU-type examination ECM 20 ATEX-B TW75 "
                       "(ECM, NB 1282; rev. 31/03/2021); EN 60079-0/-7/-11/-31",
         "Marking II 2G Ex eb IIC T6…T4 Gb · II 2D Ex tb IIIC T80°C Db IP66; 1100 VAC/DC maks.; Tamb −60…+60 °C; anti-korosi WF2"),
        ("Ukuran & batas disipasi", "Aluminium die-cast (kode L), ± 350 × 300 × 230 mm → kelas VIII(H) (≤ 350 × 300 × 250)",
         "Disipasi maks. 180 / 210 / 340 W untuk T6 / T5 / T4; panas PSU di box diperkirakan < 5 W"),
        ("Cable gland & stopping plug", "CABTEK (Akshar Brass Industries); Intertek ETL22ATEX0109X Issue 00 (11 Mei 2022); "
                                        "II 2 G D Ex db IIC Gb / Ex eb IIC Gb / Ex tb IIIC Db",
         "M20 × 1,5; A2F/E1FW −60…+125 °C IP67; instalasi tetap, kabel di-clamp, ≥ 5 ulir penuh, torsi sesuai pabrikan, EN 60079-14"),
    ], [1.3, 2.85, 2.7], size=8.2)
    figure(d, os.path.join(HERE, "assets", "rab_balongan", "foto_box01_psu_rakitan.jpg"),
           "Foto 1. BOX-01 setelah dirakit dan diuji bertegangan di workshop LGU: 2 × MDR-60-24 (1 cadangan), MDR-60-5, MCB 2P C6 "
           "Schneider, bonding grounding ke pelat dan badan box; 6 entry M20 di sisi bawah. Lampu DC OK ketiga PSU menyala.", Inches(3.0))
    note(d, "Catatan deviasi (wajib disampaikan ke HSE RU VI): sertifikat MAMJB04 adalah increased safety (Ex eb) untuk terminal box. "
            "PSU dan MCB di dalamnya bukan komponen Ex dan tidak termasuk lingkup sertifikat tersebut, sehingga rakitan BOX-01 "
            "secara keseluruhan tidak tercakup sertifikat pabrikan. Mitigasi: PSU bersertifikat Class I Div 2 T4, disipasi jauh di "
            "bawah batas box, box tidak dibuka bertegangan (LOTO + gas test). Pemasangan di battery limit memerlukan persetujuan "
            "tertulis HSE/Reliability RU VI. Sertifikat ECM tercantum kedaluwarsa 16/04/2025: sertifikat yang berlaku dan kode "
            "model lengkap unit diminta ke pemasok.", fill="FDECEA", line="C0392B")

    h(d, "5. Batasan")
    for t_ in [
        "MDR-60 bukan perangkat Ex dan tidak bersertifikat ATEX/IECEx. Sertifikasi Class I Div 2 adalah sistem Amerika Utara "
        "(UL/NEC) dan berlaku untuk perangkat tipe open yang dipasang di enclosure yang sesuai. Box Ex eb melindungi terminal dan "
        "sambungan; PSU di dalamnya berada di luar lingkup sertifikat box (lihat catatan deviasi bagian 4).",
        "Klasifikasi area lokasi box mengikuti penetapan RU VI (perlu konfirmasi tertulis).",
        "Arus inrush cold start 60 A pada 230 VAC: proteksi sisi 220 VAC memakai MCB kurva C (atau fuse slow-blow), bukan kurva B.",
        "Label sertifikasi pada unit yang diterima dicek dan difoto saat barang datang; nomor file UL diverifikasi bila diminta RU.",
        "Konsumsi CH-01 dan tegangan di terminal CH diukur saat uji lab; output 5 V dapat disetel 5–6 V untuk mengompensasi "
        "jatuh tegangan kabel, tanpa melebihi batas input CH.",
    ]:
        bullet(d, t_)

    h(d, "6. Lampiran")
    bullet(d, "Mean Well MDR-60 series — Specification (MDR-60-SPEC, 2025-07-25), sumber: meanwell.com.")
    bullet(d, "Sertifikat ECM 20 ATEX-B TW75 (MAM MAMJB04) dan Intertek ETL22ATEX0109X (CABTEK).")
    note(d, "Kesimpulan: MDR-60-24 dan MDR-60-5 memadai dari sisi kapasitas dan memiliki proteksi listrik serta sertifikasi "
            "keselamatan industri, termasuk Class I Div 2 T4. BOX-01 (MAM MAMJB04, Ex eb, 350 × 300 × 230 mm, 6 entry M20) sudah "
            "dirakit dan diuji bertegangan. Karena PSU berada di luar lingkup sertifikat Ex eb box, pemasangan di battery limit "
            "memerlukan persetujuan tertulis HSE/Reliability RU VI.")
    d.save(OUT)
    print("written", OUT)


if __name__ == "__main__":
    build()
