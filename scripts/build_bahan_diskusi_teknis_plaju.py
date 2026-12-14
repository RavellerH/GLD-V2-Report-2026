"""Bahan diskusi teknis (Teams) dengan tim IT & teknis RU III Plaju untuk pemasangan GLD multi-modality.

Disusun dari pelajaran RU IV Cilacap (HAC/MoC) dan RU VI Balongan (survey, catu daya, PC server).
Output: Deliverables/Instalasi_GLD_RU-III_Plaju/Bahan_Diskusi_Teknis_Instalasi_GLD_RU-III_Plaju.docx. Tanpa harga.
"""
import os

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

from build_rencana_instalasi_balongan import ASSET, BLUE, bullet, h, note, page_field, para, table

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUTDIR = os.path.join(ROOT, "Deliverables", "Instalasi_GLD_RU-III_Plaju")
OUT = os.path.join(OUTDIR, "Bahan_Diskusi_Teknis_Instalasi_GLD_RU-III_Plaju.docx")
DOC_NO = "LGU/GLD/DIS-PLJ/2026-001"
REV = "0.1"
TANGGAL = "14 Desember 2026"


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
    r = p2.add_run("Bahan Diskusi Teknis · Instalasi GLD RU III Plaju"); r.font.size = Pt(8)
    c2.paragraphs[0].add_run().add_picture(os.path.join(ASSET, "logo_pertamina.png"), height=Inches(0.3))
    c2.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run(f"{DOC_NO} · Rev {REV} · {TANGGAL} · Halaman "); r.font.size = Pt(8); page_field(fp)

    tp = d.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(2)
    r = tp.add_run("BAHAN DISKUSI TEKNIS"); r.bold = True; r.font.size = Pt(15)
    r.font.color.rgb = RGBColor.from_string(BLUE)
    tp = d.add_paragraph(); tp.alignment = WD_ALIGN_PARAGRAPH.CENTER; tp.paragraph_format.space_after = Pt(10)
    r = tp.add_run("Rencana Pemasangan Gas Leak Detection (GLD) Multi-Modality — RU III Plaju")
    r.bold = True; r.font.size = Pt(11)

    h(d, "1. Tujuan & usulan agenda")
    para(d, "Dokumen ini disiapkan untuk diskusi teknis bersama tim IT dan tim teknis RU III Plaju, agar data dan "
            "keputusan yang dibutuhkan untuk pemasangan dapat dikumpulkan sekaligus. Isinya disusun dari pengalaman "
            "persiapan di RU IV Cilacap dan RU VI Balongan, supaya hal yang dulu menahan pekerjaan di sana dapat "
            "diselesaikan lebih awal di RU III.")
    table(d, ["No", "Agenda", "Durasi"], [
        ("1", "Gambaran sistem GLD dan lingkup pemasangan di RU III (4 GLD, 3 Cluster Head, 1 Gateway, PC Server)", "10 menit"),
        ("2", "Kebutuhan PC Server, jaringan, dan keamanan IT (bagian 3–4)", "25 menit"),
        ("3", "Kebutuhan lapangan: klasifikasi area, lokasi titik, catu daya, mounting (bagian 5)", "15 menit"),
        ("4", "Tahapan pekerjaan dan jadwal site survey (bagian 6)", "10 menit"),
        ("5", "Kesepakatan tindak lanjut dan PIC", "10 menit"),
    ], [0.4, 5.25, 1.2], size=8.8)

    h(d, "2. Gambaran sistem")
    para(d, "Sensor node GLD membaca gas dengan 8 sensor dan model AI di perangkat, lalu mengirim data lewat radio LoRa "
            "(920–923 MHz) ke Cluster Head (mesh) dan Gateway. Gateway meneruskan data ke PC Server lokal (broker MQTT, "
            "backend, database, dashboard web). Dashboard dibuka dari PC di intranet kantor lewat browser. Sistem "
            "berjalan mandiri (standalone/advisory) dan tidak memerlukan akses internet.")
    table(d, ["Perangkat", "Jumlah (alokasi RU III)", "Catu daya", "Lokasi umum"], [
        ("GLD (sensor node)", "4", "24 VDC (±8 W per unit)", "Dekat sumber potensi bocor, di titik hasil survey"),
        ("Cluster Head", "3", "5 VDC, atau panel surya bila terkena matahari", "Pagar/struktur, jalur LoRa ke Gateway"),
        ("Gateway", "1", "5 VDC dari adaptor di dalam ruangan", "Ruang control/shelter; antena di atap/tiang"),
        ("PC Server + router LGU", "1 set", "220 VAC + UPS", "Satu ruangan dengan Gateway (safe area)"),
    ], [1.5, 1.4, 1.9, 2.05], size=8.6)
    para(d, "Lingkup di atas adalah sistem GLD sesuai SPK Field Testing. Bila RU III juga mengharapkan modalitas lain "
            "(misalnya kamera thermal/OGI), mohon disampaikan saat diskusi agar dibahas terpisah.", size=9, italic=True)

    h(d, "3. Pelajaran dari RU IV Cilacap dan RU VI Balongan")
    table(d, ["Yang terjadi", "Dampak", "Usulan untuk RU III"], [
        ("Cilacap: titik GLD ternyata berada di area Class I Div. 2 (HAC SRU), diketahui setelah rencana disusun",
         "Pemasangan GLD menunggu sertifikat Ex (kesimpulan MoC)",
         "Cek gambar HAC sejak awal; pilih titik GLD di area tidak terklasifikasi/risiko rendah untuk field test, dan konfirmasi tertulis oleh HSE RU III"),
        ("Cilacap: MoC / kajian mechanical integrity disusun setelah survey",
         "Menambah waktu sebelum izin kerja",
         "Mulai MoC, TRA/JSA paralel dengan penyusunan rencana instalasi; LGU menyiapkan data teknis yang dibutuhkan"),
        ("Cilacap: jumlah perangkat berbeda antar dokumen (MoC vs tabel alokasi)",
         "BoQ dan register aplikasi harus disinkronkan ulang",
         "Kunci jumlah dan nomor titik (GLD-01…, CH-01…) dalam notulen rapat ini"),
        ("Balongan: salah satu kandidat lokasi bersuhu ±200 °C, di atas batas sensor",
         "Titik dipindah saat survey",
         "Ukur/konfirmasi suhu sekitar titik kandidat; pilih titik yang aman untuk perangkat"),
        ("Balongan: catu 220 VAC menuju area proses memerlukan box Ex d berisi PSU",
         "Pengadaan box Ex d dengan waktu tunggu",
         "Putuskan sumber daya saat survey; utamakan PSU 24 VDC di panel/ruang safe area dan kabel 24 VDC ke titik"),
        ("Balongan: PC Server dari IT RU belum tersedia saat persiapan",
         "LGU meminjamkan PC lab sementara",
         "Mulai pengadaan PC Server segera setelah rapat ini (spesifikasi terlampir)"),
        ("Balongan: jenis kabel lapangan menentukan ukuran cable gland",
         "BoQ belum terkunci",
         "Sepakati jenis kabel 24 VDC dan gland M20×1,5 dalam rencana instalasi"),
        ("Balongan: jarak LoRa CH→Gateway ±90 m; batas aman RSSI −90 dBm",
         "Penempatan CH dan Gateway disesuaikan",
         "Uji sinyal LoRa di lokasi saat survey sebelum titik dikunci"),
    ], [2.4, 1.65, 2.8], size=8.3)

    h(d, "4. Pertanyaan untuk tim IT RU III")
    table(d, ["No", "Topik", "Pertanyaan / data yang diminta"], [
        ("IT-1", "PC Server", "Apakah PC fisik disediakan IT RU III sesuai spesifikasi terlampir? Perkiraan waktu tersedia?"),
        ("IT-2", "Sistem operasi", "Standar OS yang diizinkan (Windows 11 Pro / Ubuntu Server); kebijakan antivirus/endpoint dan pembaruan OS"),
        ("IT-3", "Hak instalasi", "Apakah LGU mendapat hak administrator saat instalasi aplikasi (broker MQTT, backend, dashboard, database)?"),
        ("IT-4", "Database", "Ada standar database (MySQL/MariaDB atau lainnya)? Aplikasi mendukung MySQL/MariaDB"),
        ("IT-5", "Jaringan GLD (LAN-1)", "Izin pemasangan router Wi-Fi 2,4 GHz milik LGU (jaringan tertutup, tanpa internet) di ruang Gateway, atau harus kabel LAN?"),
        ("IT-6", "Intranet (LAN-2)", "1 titik LAN + IP statis untuk PC Server; subnet, gateway, VLAN; lokasi titik LAN terdekat"),
        ("IT-7", "Firewall", "Izin akses masuk TCP 3002 (dashboard) dan 4000 (API) dari subnet kantor ke PC Server"),
        ("IT-8", "Pengguna", "Daftar pengguna/PC yang mengakses dashboard; perlu integrasi login kantor atau akun lokal cukup?"),
        ("IT-9", "Akses remote", "Apakah LGU boleh akses remote untuk pemeliharaan (VPN/jalur resmi), atau semua dilakukan di lokasi?"),
        ("IT-10", "Data & backup", "Kebijakan penyimpanan dan backup data; apakah data perlu dikirim ke server pusat (opsional, via VPN)"),
        ("IT-11", "Keamanan", "Dokumen/kuesioner keamanan yang diwajibkan IT sebelum perangkat terhubung ke intranet"),
        ("IT-12", "Radio", "Ada aturan/penggunaan frekuensi 920–923 MHz atau perangkat radio lain di area yang perlu dikoordinasikan?"),
    ], [0.55, 1.35, 4.95], size=8.4)

    h(d, "5. Kebutuhan lapangan (untuk tim teknis/HSE RU III)")
    table(d, ["No", "Topik", "Data / keputusan yang diminta"], [
        ("L-1", "Klasifikasi area", "Gambar HAC area kandidat; target titik GLD di area tidak terklasifikasi atau dikonfirmasi HSE"),
        ("L-2", "Lokasi & target gas", "Area/unit kandidat, sumber potensi bocor, jenis gas yang ingin dideteksi (untuk dataset on-site)"),
        ("L-3", "Titik perangkat", "Plot plan/layout area untuk menandai GLD-01…04, CH-01…03, Gateway, dan rute kabel"),
        ("L-4", "Catu daya", "Panel/sumber 220 VAC terdekat di safe area untuk PSU 24 VDC dan 5 VDC; MCB cadangan"),
        ("L-5", "Mounting", "Struktur existing yang boleh dipakai (pipa/stanchion 2\") atau perlu tiang baru"),
        ("L-6", "Ruang Gateway & PC", "Ruang control/shelter untuk Gateway + PC + router; jalur antena ke atap/tiang"),
        ("L-7", "Perizinan", "Prosedur MoC, TRA/JSA, izin kerja, dan pelaksana pemasangan fisik dari pihak RU III"),
        ("L-8", "Gas chamber", "Ruang di kantor kilang (non-proses) untuk gas chamber portable saat pengambilan dataset on-site"),
    ], [0.55, 1.35, 4.95], size=8.4)

    h(d, "6. Tahapan pekerjaan yang diusulkan")
    para(d, "Perangkat (GLD, Cluster Head, Gateway, router), aplikasi server, dan gas chamber portable dari LGU sudah "
            "siap. Waktu pekerjaan di RU III terutama ditentukan oleh data lapangan, izin, dan kesiapan PC Server.")
    table(d, ["Tahap", "Kegiatan", "Pihak utama", "Target"], [
        ("1", "Diskusi teknis IT & lapangan (rapat ini); kunci jumlah & PIC", "RU III, LGU", "Minggu ini"),
        ("2", "RU III mengirim data L-1…L-8 dan jawaban IT-1…IT-12", "RU III", "≤ 1 minggu setelah rapat"),
        ("3", "Site survey bersama + uji sinyal LoRa (1 hari)", "RU III, LGU", "Sesuai jadwal RU III"),
        ("4", "Rencana instalasi, cable schedule, BoQ, diagram lokasi (template dari RU VI)", "LGU", "≤ 1 minggu setelah survey"),
        ("5", "MoC, TRA/JSA, izin kerja; pengadaan PC Server & material — berjalan paralel", "RU III", "Paralel dengan tahap 4"),
        ("6", "Pemasangan fisik oleh pelaksana RU III dengan supervisi/QA LGU", "RU III, LGU", "Setelah izin terbit"),
        ("7", "Dataset on-site dengan gas chamber, training & inference model, terminasi, energize, commissioning", "LGU", "±1 minggu di lokasi"),
        ("8", "SAT dan berita acara", "RU III, LGU", "Akhir mobilisasi"),
    ], [0.5, 3.6, 1.35, 1.4], size=8.4)
    note(d, "Target pada tabel adalah usulan untuk mempercepat pekerjaan, bukan jadwal yang sudah disepakati. "
            "Pembagian tanggung jawab mengikuti pola RU IV: pelaksana dari pihak RU mengerjakan pemasangan fisik dan HSE "
            "ketinggian; LGU menyediakan perangkat, basis desain, supervisi/QA, terminasi, dan commissioning.")

    h(d, "7. Lampiran")
    bullet(d, "Spesifikasi PC Server & Jaringan — GLD RU III Plaju (LGU/GLD/PCS-PLJ/2026-001).")
    d.save(OUT)
    print("written", OUT)


if __name__ == "__main__":
    build()
