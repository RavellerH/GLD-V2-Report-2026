# Blockers, Gates & Metrics (sumber angka)

> Ini **satu sumber kebenaran** untuk angka kunci. File lain merujuk ke sini.

## Status progres TERKINI (di-reassess 17 Nov 2026 — dec:228)
- **Per 14 Des (dec:241, baseline SPK): Field Testing 72% vs rencana 79% (−7); Assessment 50% vs rencana 57% (−7).** Catatan lama: **Progres pilot Cilacap: 66%** vs rencana **78%** (per 17 Nov) → **−12 poin**, seluruhnya dari aktivitas lapangan (instalasi/field trial/evaluasi) yg menunggu sertifikat Ex (kesimpulan MoC 15769). Tren: +20 (24 Jul) → +1 (4 Sep) → −3 (17 Sep) → −1 (30 Sep, 61%/62%) → **−12 (17 Nov)**.
- Per aktivitas: kick-off 100 · site survey 100 · design 100 · prototype 100 · lab test 95 · AI 90 · integration 95 · HSE/permit prep (sisi LGU) 100 · field installation 0 · field trial 0 · evaluation 0 · roadmap 15 → 795/12. Batas atas sebelum instalasi ≈67%.
- Proyeksi bersyarat (asumsi sertifikat Ex terbit, instalasi Jan 2027): 68% (31 Des) → 80% (31 Jan) → 92% (28 Feb).
- **Kurva-S Persiapan Instalasi RU IV (rev 1.1, 17 Nov — dec:231): 48%** (19/40) — LGU & ITB 100% (15/15), Pertamina RU IV 21% (3/14), Vendor 9% (1/11). Sebelumnya 38% (18 Sep & 28 Okt).
- Kesiapan dokumen sertifikasi ≈43% = angka 30 Sep, **belum dihitung ulang**.

## Status progres historis (17 Sep 2026 — sebelumnya per 4 Sep 2026, per 24 Jul 2026)
- **Progres pilot Cilacap: 49%** vs baseline resmi **52%** (per 17 Sep) → **-3 poin** (murni sisi engineering lab, BUKAN kesiapan lapangan; jangan over-claim). Melanjutkan tren menyusut: **+20 poin (24 Jul) → +1 poin (4 Sep) → -3 poin (17 Sep)** — bukan krn progres melambat, tapi krn sisa pekerjaan makin bergantung gate eksternal (scoping ATEX, TRA/JSA, sampel gas) yg tak bisa dipercepat murni lewat rekayasa & rencana terus naik.
- **Metodologi reassessment** (rata-rata 12 aktivitas Gantt baseline Kick-Off, tidak berubah): perubahan 17 Sep — "Site survey" 65%→75% (checklist &amp; bracket diserahkan vendor, lokasi Jalur C dikonfirmasi perimeter SRU), "Detailed design" 90%→92% (casing v3 cadangan sertifikasi), "Prototype build" 62%→68% (laporan chamber gas versi terbaru 14 Sep), "Lab test" 55%→65% (uji ketahanan RF thd interferensi 17 Sep), "Integration test" 75%→80% (6 gate ditutup), "HSE review & permit prep" 5%→22% (checklist instalasi, daftar persiapan vendor, draf permintaan material — TRA/JSA tetap belum disahkan), "AI model training/validation" 75%→**85%** (dinaikkan eksplisit atas permintaan user, alasan: model sudah mendekati final utk gas yg sudah dicakup). Aktivitas lapangan murni (field install/trial/evaluation) **tidak berubah** — masih 0%, krn belum ada eksekusi fisik RU.
- Action items: **41** (7 berjalan, 31 terbuka, 1 selesai, 2 lainnya — dihitung otomatis dari array di Dashboard). Isu & risiko: **17** (4 prioritas tinggi).
- **Update 19 Agu:** inferensi AI (CNN Dual-Branch) **sudah on-device di ESP32-S3 GLD**, dikonfirmasi user — bukan lagi "PC + emulator" seperti tercatat di notulen 24/30 Jul. **Dataset konsisten & siap pakai** (isu konsistensi resolved). **Jangkauan LoRa disiasati mesh** (bukan blocker keras).
- Detail reassessment 4 Sep → `decisions.md` dec:62. Detail reassessment 17 Sep (angka terkini di atas) → `decisions.md` dec:121.
- **Update 10 Sep (konfirmasi user):** status RU IV tetap **survey selesai, belum instalasi/commissioning**; sertifikasi masih **persiapan dokumen**. Thermal camera tidak lagi scope aktif. Pekerjaan lanjutan chamber yang sebelumnya terbuka kini dikonfirmasi **selesai**, dengan caveat belum ada bukti tertulis pasca-laporan Week 2 September.
- **Update 11 Sep — Termin 1 field testing 20%:** konfirmasi user menetapkan kunjungan PT Pertamina Patra Niaga ke **Lab IoT, Instrumentation and Computations, Gedung Laboratorium Fisika Terpadu, Institut Teknologi Bandung**, sebelum visit Cilacap sebagai witness tahap FAT/FIT. Pihak yang terlibat: LAPI Ganesha Utama, Lab IoT/Instrumentation and Computation ITB, dan PT Pertamina Patra Niaga. Dengan bukti detail engineering, kesiapan perangkat, firmware, integrasi end-to-end, mesh/failover, dan alarm push, paket dinilai layak diajukan sebagai substantial completion. Sisa administratif: tanda tangan pengesahan FAT/laporan dan BAST. Status ini **tidak** menutup gate instalasi/SAT RU IV dan **tidak** mengubah audit Termin 1 sertifikasi 40% pada dec:80.

## Blocker kritis aktif (0 — lih. "Diminimalkan/resolved" utk 3 item dideprioritaskan)
Tidak ada blocker kritis aktif per 4 Sep 2026. blk:power/blk:tpl/blk:conv dideprioritaskan (bukan diselesaikan teknis) — lihat entri di bawah.

## Diminimalkan / resolved
- ~~blk:lora~~ → jangkauan LoRa ~100 m/hop **disiasati mesh multi-hop** (uji 8-CH se-kampus, Layer 3). Konsekuensi: butuh lebih banyak CH (mis. RU VII 11 CH). Risiko, bukan blocker.
- ~~isu konsistensi data~~ → **dataset konsisten & siap dipakai**.
- CH catu daya → **teratasi 2 panel** (surplus 1,5–4,4 Wh/hari).
- ~~risiko "push alarm belum dicoba"~~ (dari 30 Jul) → **diuji & berhasil** 6–8 Agu: GLD disemprot LPG di uji mesh kampus (GW+CH1+CH2+CH3), status server berubah alarm **otomatis tanpa pull request**. Catatan: ini uji di **mesh kampus/lab**, bukan validasi di lapangan produksi RU — lih. `decisions.md` dec:34.
- ~~blk:ai-edge~~ (deploy inferensi AI ke ESP32 on-device) → **DIKONFIRMASI SELESAI 19 Agu** (user langsung, di luar dokumen sumber tertulis): CNN Dual-Branch berjalan on-board ESP32-S3 GLD (int8, 9,14 KB), bukan lagi PC+emulator. Supersede status "PC + emulator" yang tercatat di notulen 24/30 Jul — sumber tertulis pendukung belum ditemukan di repo, tapi dianggap otoritatif karena konfirmasi langsung user.
- ~~gate:mqtt-adapter~~ → **DIKONFIRMASI SELESAI 4 Sep** (user langsung): adapter MQTT→backend sudah dibangun, menutup gap yang sempat ditemukan audit repo terkunci (commit `660febbf`/`69a493c3`, dec:56). Jalur data lapangan→dashboard kini tersambung penuh di level aplikasi.
- ~~gate:net-registration~~ / ~~"satukan jaringan Gateway+server"~~ → **TIDAK RELEVAN** (dikonfirmasi user 4 Sep): field network LGU independen (GW→CH→PC-server via router LGU sendiri, dec:46) — tidak perlu registrasi MAC Gateway atau penyatuan jaringan ke IT kilang. Yang tetap perlu koordinasi dgn Pertamina hanya sisi dashboard-access (NIC kedua PC dedicated ke intranet kantor) — lih. `gate:dashboard-exposure` yang masih terbuka.
- ~~gate:ch-power-spec~~ → **DIREKONSILIASI 4 Sep** (dikonfirmasi user): input power CH 5VDC (spek EMC) adalah titik referensi internal board (post-regulator), bukan kontradiksi dgn konfigurasi solar+18650 — dua hal berbeda, bukan gap.
- ~~gate:db-baseline~~ → **BUKAN BLOCKER** (dikonfirmasi user 4 Sep): SQLite adalah keputusan sadar dalam arsitektur sistem independen LGU (PC server + jaringan sendiri), bukan menunggu keputusan Pertamina. Migrasi ke Postgres/TimescaleDB tetap opsi masa depan bila volume rollout 6-RU membutuhkannya, tapi tidak menahan commissioning pilot RU IV.
- ~~"data collision belum diuji"~~ (dari 30 Jul) → **SUDAH DIUJI** (dikonfirmasi user 4 Sep, detail hasil belum didokumentasikan tertulis).
- ~~blk:power~~ / ~~blk:tpl~~ / ~~blk:conv~~ (autonomi baterai GLD, TPL5010, DC converter) → **DIDEPRIORITASKAN** (dikonfirmasi user 4 Sep): GLD versi baterai portable **tidak digunakan untuk saat ini** — fokus deployment adalah 24VDC saja. Ketiga item ini terkait jalur baterai portable, jadi tidak lagi relevan sbg blocker aktif. Bukan diselesaikan secara teknis — jalur baterai portable bisa dilanjutkan terpisah di masa depan bila diperlukan.
- ~~AI on-device belum diverifikasi dokumen tertulis~~ → **DIPERKUAT** (dikonfirmasi user 4 Sep): status fungsional **didemokan langsung sebelum kunjungan Cilacap** (sebelum 9-10 Agu). Dokumen firmware tertulis terpisah masih menyusul — bukan lagi murni klaim verbal, tapi didukung demo.
- ~~gate:cert-height~~ (untuk LGU) → **BUKAN TANGGUNG JAWAB LGU** (dikonfirmasi user 4 Sep, "ini penting, ingat"): **instalasi fisik RU IV Cilacap dilakukan vendor Pertamina**, termasuk sertifikasi HSE ketinggian — LGU berperan **supervisi teknis & QA** saja, bukan eksekutor fisik. Ini mengubah asumsi dasar JSA-02/JSA-03 (draft JSA/HSE direvisi total, lih. dec:63) — sebelumnya diasumsikan tim LGU yang fisik memasang.
- **gate:dashboard-exposure diperjelas** (dikonfirmasi user 4 Sep, TETAP TERBUKA sbg gate formal): PC dedicated LGU hanya expose **API/dashboard endpoint** ke intranet kantor kilang via NIC kedua, bukan akses jaringan penuh — mengurangi risiko yg sempat dikhawatirkan, tapi belum ada review keamanan formal.
- **gate:capacity — mitigasi jelas, gate tetap terbuka** (dikonfirmasi user 4 Sep): bisa diatur via **adjust interval kirim per sensor**, trade-off dgn bandwidth LoRa yg terbatas. Angka resmi/load test formal tetap belum ada.

## Mesh LoRa (uji 8-CH, 16 Jul)
Deployment se-kampus ITB: GW ← Layer 1 (CH3/CH5/CH8) ← Layer 2 (CH1/CH4) ← Layer 3 (CH2). Route depth 1–3, status installed. Downlink (GW→CH→GLD 0xF020) tembus lewat mesh + fix firmware.

## Gate
| ID | Gate | Status |
|---|---|---|
| gate:jsa | TRA/JSA | Survey RU IV telah selesai; status pengesahan TRA/JSA tidak dikonfirmasi. Untuk **instalasi** tetap diperlukan izin kerja/HSE dan dokumen yang disahkan |
| gate:atex-docs | Dokumentasi sertifikasi ATEX | **Persiapan dokumen** per konfirmasi user 10 Sep; belum boleh dianggap sudah diajukan, diuji, atau tersertifikasi |
| gate:cert-height | Sertifikasi ketinggian pemasangan | ⚠️ **Update 4 Sep**: percobaan di kilang baru setinggi orang, belum tersertifikasi utk instalasi permanen (rapat resmi 6 Agu) — **TAPI ini kini tanggung jawab vendor Pertamina yg eksekusi fisik instalasi, bukan LGU** (dikonfirmasi user). Gate tetap terbuka secara umum (perlu Pertamina/vendor selesaikan), tapi bukan lagi blocker bagi LGU |
| gate:gas-extra | Requirement gas tambahan (Benzena/CO/H2S) | Belum direkonsiliasi dgn gate 6-kelas (dec:17/dec:30) — status verifikasi belum ada. Model AI resmi saat ini (**CNN Dual-Branch**, dec:36) sudah cakup H2 (gate lama) tapi **masih TIDAK cakup H2S/Benzena** — gate ini belum tertutup. ⚠️ **Blocker awal (dec:48, ~awal Sep)**: sampel gas (H2S, metana, amonia, dll.) dari Pertamina **belum diterima sampai sekarang**; LGU sudah cari suplier di Bandung (masih aktif, **lebih cepat bila Pertamina sediakan langsung**) tapi **masih sulit dapat sampel gas-gas ini** — tanpa sampel, dataset/model utk gas-gas tambahan ini tidak bisa dikembangkan/divalidasi. ✅ **Update 18 Sep (dec:123)**: sampel **H2S ternyata sudah disiapkan RU IV Cilacap** — blocker bergeser dari ketersediaan sampel ke **logistik pengiriman** (lih. `gate:hazmat-gas-logistics`); rencana kerja: chamber dibawa ke Cilacap, training on-site pakai sampel yg sudah ada di RU (bukan menunggu sampel dikirim ke Bandung). **Mitigasi (dec:77)**: portable chamber yang sudah selesai dibawa ke **kantor HQ kilang** (bukan area proses) untuk pengambilan data serta training/validasi model di lokasi saat sampel tersedia. Ini alternatif; pencarian suplier/penyediaan Pertamina tetap paralel. ✅ **Digeneralisasi jadi metodologi rollout (dec:108, 17 Sep)**: chamber dibawa ke tiap lokasi kilang (bukan cuma Cilacap), dataset+training+inject firmware dilakukan on-site, gas yang dilatih **disesuaikan permintaan tiap RU** — implikasinya model AI GLD berpotensi **tidak seragam antar-RU** (belum jelas apakah 4-kelas CNN Dual-Branch jadi baseline wajib + tambahan per lokasi, atau beda total per RU — perlu diklarifikasi ke depan). |
| gate:tds-ai-profile | Profil AI TDS R4 vs model resmi | 🆕 TDS GasleakDetector R4 (4 Sep) mengonfirmasi inferensi lokal secara generik, tetapi hanya menyebut **Clean Air/LPG/H2** dan tidak menyebut CO2, nama CNN Dual-Branch, akurasi 99,20%, kuantisasi int8, atau ukuran 9,14KB. Ini **belum membatalkan dec:36** (konfirmasi user: CNN Dual-Branch 4 kelas LPG/CO2/Clean Air/H2); perlu revisi TDS atau bukti firmware/model tertulis agar klaim client-facing sepenuhnya sinkron. |
| gate:capacity | Kapasitas GW/CH vs jumlah sensor | TDS R4 kini memberi **resource limits firmware**, bukan sizing deployment: CH 8 kandidat parent, 32 cache node, 8 alarm queue, 8 TX queue, 16 pending downlink; Gateway 8 pesan MQTT volatil/≤1023B. **Maksimum sensor/CH, CH/GW, throughput, collision margin, dan capacity acceptance test end-to-end tetap belum ada** — action item dec:28 masih terbuka. ⚠️ **Mitigasi (dec:63, 4 Sep)**: bisa diatur via adjust interval kirim per sensor (trade-off bandwidth LoRa) — jalur mitigasi jelas, tapi angka resmi tetap belum ada. |
| gate:telemetry-cadence | Interpretasi interval endpoint vs polling Server | 🆕 TDS GLD R4 menyebut scan 500ms, laporan radio periodik 10s, receive window 2s; TDS Whole System menyebut telemetri normal cache/pull. Dec:43 menyebut alarm push ~10s dan normal pull/polling ~90s. Interpretasi paling konsisten: **10s GLD→CH**, **~90s Server→CH**, tetapi pembagian layer ini belum dinyatakan eksplisit pada satu sumber—wajib dibedakan dalam diagram/deliverable sampai dikonfirmasi. |
| gate:solar-cert | Sertifikasi solar panel (CH) utk hazardous area | **Belum disourcing** — PIC LGU (dec:41) |
| gate:ch-batt-safety | Keamanan baterai Li-ion 18650 CH **dan Node Sensor GLD** di kondisi kilang | **Belum didokumentasikan** — perlu verifikasi sertifikasi sel/BMS (mis. IEC 62133/UN38.3) — PIC LGU (dec:41). ⚠️ **Update dec:54 (gap-analysis repo `repo:cert`, 27 Agu)**: bukan cuma baterai CH — Node Sensor GLD juga pakai Li-ion 18650 cadangan yg sama sekali belum diverifikasi; dokumen sumber sertifikasi tulis "28000 mAh" (dicurigai typo dari ~2800mAh, belum dikonfirmasi) |
| gate:bracket-tools | Ukuran kunci/mur-baut bracket GLD & CH | **Belum ditentukan** — PIC LGU/Tim Mekanik (dec:40) |
| gate:atex-scoping | Kelompok gas (IIC/IIB/IIA), kelas temperatur (T1–T6), klasifikasi zona (0/1/2 atau 20/21/22) utk GLD V2 | ⚠️ **DIREVISI 5 Sep (dec:68)** — **sebagian sudah settled**, bukan "sama sekali belum ditentukan" spt tercatat 27 Agu (temuan itu belum sempat menyilangkan proposal formal). Proposal sertifikasi (`PROPOSAL SERTIFIKASI...[21 FEB 2026].pdf`) sudah eksplisit menargetkan **Zona 1, Kategori 2G, Grup II, T4 (≤135°C)**. Yang masih genuinely terbuka: **grup gas spesifik (IIC/IIB/IIA)** — direkomendasikan **IIC** (dec:68, krn H2 termasuk 4 kelas gas resmi model AI) — dan **metode proteksi Ex i vs Ex d** (belum diputuskan, proposal sengaja sisakan sbg keputusan kick-off). Sensor MQ heater ~300–400°C tetap risiko utama T4 — belum ada perhitungan/pengukuran hot-spot sama sekali (blocker teknis, bukan cuma dokumentasi). Material enclosure: **Aluminum alloy + Stainless steel** (grade spesifik blm ditentukan). Detail lengkap → `Deliverables/Dashboard_Sertifikasi_GLD_ATEX_IECEx.html` |
| gate:atex-basic-info | Informasi dasar aplikasi & organisasi (formulir ExCB, izin usaha, struktur org, profil fasilitas manufaktur, ISO 9001) | 🆕 **Gate baru (dec:68, 5 Sep)** — ditemukan dari dokumen asli Inggris `IECEx ATEX Certification Information Requirements_EN.pdf` (diberikan user langsung dari ExCB) yg punya kategori "Basic Information" terpisah dari dokumentasi teknis — kategori ini **belum pernah dilacak sama sekali** di checklist/gap-analysis repo `repo:cert` sebelumnya (yg hanya cover bagian teknis+sampel). Bukan gate teknis, tapi tetap wajib sebelum submission bisa jalan |
| gate:atex-flame-arrestor | Flame arrestor sinter-metal bersertifikat di elemen sensing sensor MQ | 🆕 **Gate baru (dec:69, 5 Sep)** — ditemukan saat verifikasi klaim suhu heater MQ: elemen sensing MQ sengaja terekspos ke udara sekitar (lewat mesh, bukan tersembunyi di enclosure tersegel) agar bisa mendeteksi gas — produk komersial sejenis biasanya pakai flame arrestor sinter-metal bersertifikat Ex di atas elemen sensing utk mencegah penyalaan merambat keluar. Item BOM ini **belum pernah disebut sama sekali** di checklist §1.3 (BOM) manapun — kemungkinan celah tambahan yg belum teridentifikasi tim sertifikasi |
| gate:server-spec | Spesifikasi PC fisik dekat Gateway (dec:46), disediakan Pertamina | LGU sudah usulkan rekomendasi minimum (dec:44) — **menunggu konfirmasi/pengadaan Pertamina**. Field network sendiri sudah independen (lih. resolved di atas) — gate ini murni soal pengadaan unit fisiknya |
| gate:gw-ethernet | Gateway punya port Ethernet fisik (spek EMC) selain Wi-Fi | **Konflik sumber makin jelas (dec:57):** spek EMC dec:45 menyebut port Ethernet tersedia, tetapi TDS Gateway R4 menyatakan interface native hanya **Wi-Fi STA**, “Ethernet native: tidak”, dan Wi-Fi→Ethernet hanya aksesori eksternal. Perlu klarifikasi apakah port fisik benar ada tetapi belum didukung firmware, atau spek EMC/TDS salah. |
| gate:dashboard-exposure | Keamanan akses dashboard dari PC server LGU ke LAN kantor kilang | **Direncanakan langsung via NIC kedua** (dec:46) — belum ada review keamanan formal. ⚠️ **Diperjelas (dec:63, 4 Sep)**: akses dibatasi hanya ke API/dashboard endpoint, bukan akses jaringan penuh — mengurangi risiko eksposur ke seluruh intranet kantor. Satu-satunya sisi jaringan yang masih perlu koordinasi dgn Pertamina, karena field network sudah independen |
| gate:hazmat-gas-logistics | Logistik pengiriman sampel gas berbahaya (H2S dkk.) | 🆕 **Gate baru (dec:106, 17 Sep)** — pengadaan sampel gas berbahaya (`gate:gas-extra`) tersendat bukan cuma krn ketersediaan supplier, tapi krn **gas (termasuk H2S) tergolong Dangerous Goods** di bawah UU Pos No.38/2009 dan **tidak bisa dikirim via kurir umum** (JNE/J&T menolak barang mudah terbakar/gas) — diverifikasi via web search. H2S lebih ketat lagi (toksik + mudah terbakar), butuh kurir kargo hazmat berlisensi dgn kemasan/izin khusus. ✅ **Mitigasi eksplisit (dec:108)**: bukan gas yang dikirim ke lab, tapi **chamber portable yang dibawa ke lokasi kilang** — dataset diambil & model dilatih on-site, lalu di-inject ke firmware di tempat. Ini jadi pola standar rollout 6 RU (bukan hanya Cilacap), sekaligus alasan efisiensi waktu (tak perlu menunggu logistik sampel). ✅ **Kasus konkret pertama (dec:123, 18 Sep)**: sampel H2S **sudah disiapkan RU IV Cilacap** — kendala murni pengiriman (bukan lagi ketersediaan, lih. `gate:gas-extra`), rencana: chamber dibawa ke Cilacap, training dilakukan on-site pakai sampel yg sudah ada di RU |
| gate:area-classification-writeup | Konfirmasi tertulis klasifikasi area (safe/hazardous) per titik pasang RU IV Cilacap | 🆕 Muncul dari klarifikasi arah instalasi (dec:106, 17 Sep): rencana **Jalur C (instalasi permanen) akan dijalankan hanya di lokasi yang tidak memerlukan ATEX** (safe area) — tapi klasifikasi resmi area tsb dari HSE/Engineering RU IV **belum ada bukti tertulis**. Tanpa ini, klaim "lokasi X tidak perlu ATEX" masih asumsi kerja, bukan keputusan resmi Pertamina. ✅ **Menyempit (dec:109, 17 Sep)**: lokasi sudah dikonfirmasi Pertamina — **area aman di perimeter Sulfur Recovery Unit (SRU)**, bukan di dalam proses SRU. Gate tetap terbuka, tapi kini murni menunggu **dokumen klasifikasi area tertulis resmi** dari HSE/Engineering RU IV utk lokasi yg sudah pasti, bukan lagi menunggu keputusan lokasi itu sendiri 🔴 **Update 2 Nov (dec:218)**: HAC SRU Pertamina (Tabel 10) keluar — **GLD-01…04 di Class I Groups C/D Div. 2 (indikatif) → "Belum Memenuhi"**; CH-01…05, JB-01, Gateway "Memenuhi". Gate kini bukan menunggu dokumen, tapi butuh relokasi titik GLD / proteksi alternatif / sertifikasi. 📄 **3 Nov (dec:224)**: dituangkan resmi di **MoC 15769/RU IV** — GLD wajib Ex min. setara Zone 2 IIB T3; infrastruktur boleh disiapkan dulu, GLD dipasang setelah sertifikat terbit. |

## Metrik daya (Update Timeline Juli, 16 Jul 2026)
**GLD node (baterai 7P = 7×4000 mAh = 28 Ah, ~70,4 Wh usable):**
- Draw ON 5,75 W (5V×1,15A). Duty 29% (T_ON 65s / T_OFF 159s) → runtime 1,76 hari.
- Variasi T_ON: 10s→8,63 hari · 30s→3,22 hari · 60s→1,86 hari.
- Variasi baterai: 7P→1,76 · 14P→3,52 · 30P→7,54 · 60P→15,08 · 120P→30,16 hari.
- Target 30 hari: ~120 sel (tak realistis) **atau** perpanjang OFF ~63 mnt (ON tetap 65s).

**Cluster Head:**
- Konsumsi 84 mA ≈ 7,56 Wh/hari. 1 panel: defisit −0,66 Wh/hari. **2 panel: surplus 1,5–4,4 Wh/hari** (Isc 1,29 A, Pmax ~6,51 W) → teratasi.
- Power path: Panel (7,77 V/0,74 A) → BQ25185 → 18650 → TPS63020 3,3 V → beban.
- Ketahanan: 1 baterai LitoKala ~40 jam (transmit 10s); lapangan CH3 8 hari / CH5 5 hari.

## Metrik RF LoRa
- Terbuka: 100 m @ −71 dBm PDR 100%. LFT 177 m PDR 100%. Gerbang Utara 242 m PDR 100%. STEI 200 m PDR 87%. Batas: −112 dBm PDR 26%.
- Antena RX 6 m memperbaiki link area gedung+pohon (−81 dBm PDR 100%).

## Metrik AI & data
- Dataset GLD-F001: **14.477 sampel**, 9 sesi, 8 kanal MQ, 4 jenis gas (~2,7 jam).
- TCN LPG 8 model: semua **≥92%**, terbaik **MQ4V 93,9%** (F1 0,923), TFLite int8 ~72 KB.
- **CNN Dual-Branch — model klasifikasi gas resmi saat ini** (menggantikan CNN 1D, dec:36): 1.870 pembacaan unik (1.496 train/374 test); **akurasi resmi 99,20%** (on-chip ESP32-S3 int8, 9,14 KB; versi PC 99,73% pre-kuantisasi); 1.347 parameter; kelas **LPG/CO2/Udara Bersih/H2** — masih TIDAK cakup H2S/Benzena. Detail lengkap → `entities.md` § Model AI.

## Bobot sub-sistem (untuk % dashboard)
net 20 · ai 22 · power 15 · chamber 12 · sw 13 · integ 10 · ruprep 8 · (inisiasi 10 — bila dipakai). Baseline 12-aktivitas → lihat `overview.md`.

## Meeting 24 Jul 2026 — update & catatan rekonsiliasi
> Sumber: `Notulen Meeting GLD 24 Juli 2026.docx` (LGU–Pertamina, 09:32–11:00 WIB).

- **Target battery baru:** konsumsi sensor MQ ~10W (1A/8 sensor) → target diturunkan ke **<100mA**; lifetime min **30 hari**, desain baru berpotensi **6–8 bulan** (rechargeable). Ini **target/arah**, bukan pengganti angka terukur `blk:power` (draw ON 5,75 W, 7P=1,76 hari) — belum ada data pengujian baru yang mengonfirmasi <100mA tercapai.
- **24V (power supply): siap sertifikasi**, proses administratif jalan via biro di Shanghai — jalur deployment ini **tidak menunggu** battery version (dec:16).
- **Gas capability gate baru:** minimum 6 kelas (H₂, LPG, Metana, CO₂, Clean Air) harus terverifikasi sebelum deployment (dec:17) — status verifikasi: **action item terbuka** (PIC Pak Farhan/Ilma, deadline 10 Agu 2026).
- **Gate administratif baru (RU Cilacap):** izin visitor (maks 3 hari) utk survey; izin kerja + surat masuk barang utk instalasi; dokumen HSE (APD non-merah, template dari RU). Melengkapi `gate:jsa` yang sudah ada.
- **Risiko baru dari meeting** (belum ada di daftar 8 isu/risiko existing):
  - Data alarm hilang saat transmisi → mitigasi: retry/recovery mechanism + local buffering + heartbeat monitoring (action item PIC Beni, deadline 15 Agu 2026).
  - Perizinan masuk kilang terlambat/ditolak → mitigasi: koordinasi early dgn HSE & PIC RU Cilacap, dokumen lengkap jauh-jauh hari.
- **Action items meeting:** 18 item dengan PIC & deadline (Agustus 2026, next meeting RAP ~15 Agu). ⚠️ **Belum direkonsiliasi** satu-per-satu dengan angka "25 action items (5 berjalan/15 terbuka/1 selesai)" di atas — kemungkinan overlap sebagian, perlu verifikasi sebelum dashboard diupdate.

### Klaim dari notulen 24 Jul — status rekonsiliasi
| Klaim di notulen 24 Jul | Status | Catatan |
|---|---|---|
| Model **"CNN 1D" akurasi 97,6%** | ✅ **DIREKONSILIASI** (30 Jul, ditemukan source pptx) | Bukan konflik dgn TCN ≥92% — **model berbeda**: CNN 1D = klasifikasi jenis gas 3-kelas (Clean Air/LPG/CO2), TCN = prediksi leak LPG time-series per-sensor. Sumber: `Sumber Dokumen/Deteksi_Gas_CNN_Presentasi.pptx` (Lab IoT ITB) — 97,6% akurasi test (374 holdout, F1-macro 97,55%), versi ESP32-S3 int8 97,3%. Detail lengkap → `entities.md` bagian Model AI. **Boleh dipakai di deliverable** sebagai model AI kedua (klasifikasi gas), terpisah dari TCN (prediksi leak). |
| **Flame detection (camera-based)**: model develop 79%, hardware Jetson Nano (sudah dibeli), dataset dari Google + kamera infrared | ⚠️ **Masih belum dikonfirmasi** | Tidak ada file sumber pendukung ditemukan di repo (beda dgn OGI/`LangGas_Top6000_Progress.pptx` yang eksplisit dihapus). Teknologi berbeda dari OGI tapi domain mirip. **Status: pengembangan tambahan terpisah, BELUM masuk scope dashboard/report** (dec:18) — perlu arahan user. |
| **Sensor arah angin** untuk early warning (prediksi dispersi gas/flame) | ⚠️ Rencana masa depan | Tidak ada di scope/sub-sistem manapun saat ini; belum ada timeline/PIC konkret di notulen. |

## Meeting mingguan 30 Jul 2026 — update lapangan, arsitektur & risiko baru
> Sumber: notulen mentah weekly meeting tim (belum ada file terpisah di `Sumber Dokumen/`).

**Jadwal (menggantikan tanggal 24 Jul — lihat `decisions.md` dec:22):**
- Kunjungan Cilacap **9–10 Agustus 2026** = survey + instalasi **digabung dalam satu kunjungan**. Berangkat Minggu 9 Agu, instalasi Senin 10 Agu. Jadwal tim wajib dikosongkan.

**Arsitektur diperjelas (bukan konflik — detail dari dec:14, lihat `decisions.md` dec:23–24):**
- **App + database penuh berjalan lokal** di site RU IV **dan** kantor pusat Jakarta (request Pak Pindoan, Pertamina, untuk monitoring terpusat). **Cloud hanya berperan sebagai gateway/relay ringan**, bukan sistem paralel penuh.
- **Wi-Fi ESP32** dikonfirmasi **hanya untuk config/serial lokal** (perintah enable/disable WiFi diperlukan). **LoRa tetap backbone telemetri utama, selalu aktif** — tidak ada perubahan arsitektur komunikasi data.
- ⚠️ **Hardware fix diperlukan:** antena Wi-Fi 2,4G masih di dalam casing — perlu dikeluarkan agar channel config berfungsi andal.
- Biaya cloud "hanya untuk GW" disebut **~USD 5** — satuan (per bulan? per device?) **belum jelas**, perlu konfirmasi sebelum dipakai di deliverable biaya.

**Risiko & gap baru:**
| Item | Catatan |
|---|---|
| Kondensasi/genangan air dalam casing | Perlu mekanisme pencegahan — opsi: lubang kecil sirkulasi, kipas berkala, pemanas. Belum dipilih. |
| Potensi data collision multi-sensor (LoRa) | Probabilitas kecil menurut tim, tapi **belum diuji** — perlu test eksplisit. |
| Push alarm | **Belum dicoba sama sekali** — perlu masuk rencana pengujian. |
| Protokol missed-report GLD portable | Kekhawatiran: GLD portable bisa melewatkan gas saat non-aktif (duty-cycle OFF). Perlu mekanisme/protokol: jika GLD tak lapor sesuai jadwal, cek kondisi (baterai, sensor, dll). **Perluasan** dari risiko "data alarm hilang" 24 Jul (retry/heartbeat, PIC Beni) — protokol spesifik ini belum didefinisikan. |
| Portable GLD versi baterai | Butuh **magnet** untuk mounting — belum disourcing. |
| Test chamber portable | **Sudah dibangun** (dikonfirmasi user, ~awal Sep, dec:49) — dibawa ke **kantor kilang** (bukan area proses/hazardous), konsisten dgn dec:32. Training dilakukan di luar kilang. Dimensi/berat/spek teknis **masih belum diberikan**. Salah satu jalur dapat sampel gas dari Pertamina langsung di lokasi, tapi dikonfirmasi user **"itu alternatif saja"** — bukan pengganti pencarian suplier Bandung, keduanya jalan paralel (dec:51). |
| Gas capability gate (dec:17, min 6 kelas) | Status: baru **3 dari 6 kelas tervalidasi** (Clean Air, LPG, CO2 — sesuai scope `model:cnn1d`). LPG sudah diuji semprot langsung, hasil OK. H₂, Metana, dan validasi CO₂/Clean Air lebih lanjut masih diperlukan. |
| ⚠️ **Akurasi model dipertanyakan ulang** (dibahas "hari Jumat") | Tim sendiri mengangkat kekhawatiran akurasi CNN 1D/TCN yang terlihat tinggi — **direkomendasikan cek ulang** (potensi data leakage/overfitting, terutama karena dataset lab relatif kecil). Perlu jadi action item verifikasi independen sebelum klaim akurasi dipakai lebih jauh ke client. |

**Catatan teknis chamber/sensor (belum tentu actionable, tapi relevan utk R&D & ML):**
- MQ perlu dipanaskan dulu (~30 menit) sampai stabil sebelum mulai siklus on-off duty-cycle.
- Heater MQ berfungsi menstabilkan permukaan sensor; referensi suhu **~200°C disebut dari ChatGPT** — **belum diverifikasi ke datasheet MQ resmi**, jangan dikutip sebagai fakta terverifikasi.
- Semprot O₂ langsung → tegangan sensor turun (negatif) — melengkapi temuan 16 Jul (O₂ vs CO₂ pada baseline).
- Ide R&D: jika duty-cycle terbukti memengaruhi temperatur kerja sensor, ini bisa jadi **fitur tambahan untuk model ML** (bukan hanya gangguan). Pendekatan alternatif: panaskan cepat, atau jaga panas sensor agar tak meluruh cepat.
- Sensor suhu tambahan **tidak bisa dipasang** — keterbatasan ruang dalam housing chamber.
- Saat kunjungan lapangan (9–10 Agu), perlu **catat suhu lapangan manual** untuk melihat pengaruh variasi duty-cycle vs temperatur optimum kerja sensor.
- Model ESP32-S3 dipangkas **~84%** menurut catatan verbal tim — **konsisten** dengan angka 83% di `Deteksi_Gas_CNN_Presentasi.pptx` (selisih kecil, wajar untuk catatan verbal vs angka presisi pptx).

**Prinsip kerja tambahan (lihat `decisions.md` dec:25–26):**
- Dokumentasi progres harus jadi **knowledge base tim internal**, bukan hanya untuk client.
- Parameter konfigurasi akan disederhanakan, tapi operator tetap perlu memahami sejumlah konfigurasi inti.

**Item administratif terbuka (bukan blocker teknis):**
- Tanya **Pak Tresnandi** soal sisa anggaran proyek (sudah didistribusikan) — belum ada jawaban di notulen.
- Kabel HDMI panjang tersedia di lab untuk sesi berikutnya (logistik minor).
- Disebutkan rencana proyek berikutnya pasca-GLD, kemungkinan "susi-sensor proposal" — **nama tidak jelas/kemungkinan salah transkrip**, perlu klarifikasi bila relevan untuk dicatat lebih lanjut.

## Rapat resmi 6 Agustus 2026 — instalasi, mounting & requirement tambahan
> Sumber: `Sumber Dokumen/Notulensi_Rapat_5Agustus2026_GLD.pdf`; lokasi dan pihak dikoreksi melalui konfirmasi user 11 Sep 2026: **Lab IoT, Instrumentation and Computations, Gedung Laboratorium Fisika Terpadu, Institut Teknologi Bandung**; pihak yang terlibat adalah **LAPI Ganesha Utama, Lab IoT/Instrumentation and Computation ITB, dan PT Pertamina Patra Niaga**.
>
> ⚠️ **Catatan tanggal:** badan teks notulensi resmi tertulis "Tanggal: 5 Agustus 2026" — namun ini **typo pada dokumen**; tanggal rapat yang benar dikonfirmasi **6 Agustus 2026 (Kamis)**, sesuai nama file sumber (`NOTULENSI_RAPAT_060826` = 06-08-26) dan konfirmasi user. Beberapa detail konten di bawah tetap direvisi (ditandai ⚠️) karena versi notulensi resmi lebih presisi/berbeda dari catatan informal awal — itu terlepas dari isu tanggal.

**Mounting & instalasi (dibandingkan sistem Corrosion Monitoring Emerson, konsep WirelessHART, sudah terpasang di kilang):**
- Mounting GLD/CH mengikuti standar mounting existing di kilang — **tidak memerlukan desain struktur baru**.
- CH besar karena: jangkauan LoRa lebih luas, kapasitas komunikasi lebih besar, mendukung pengembangan sistem masa depan. Sistem sekarang **multi-channel** (vs implementasi Kasim sebelumnya yang single-channel).
- **Bracket tipe L / U-clamp** dipasang pada struktur existing, **tanpa pengeboran maupun pengelasan**. Pemilihan bracket disesuaikan dgn kebutuhan Gateway, CH, **maupun** sensor GLD.
- Vendor mekanik dilibatkan **sejak awal** proses desain & instalasi.
- Tim diminta menyusun **skenario instalasi lengkap** (dimensi pemasangan, kebutuhan bracket, baut, mur, komponen pendukung) — **belum dibuat**.
- **Material PVC dihindari** — dinilai kurang sesuai utk lingkungan kilang.
- Jumlah CH diupayakan **seminimal mungkin** utk kurangi kompleksitas instalasi; pengujian di ITB: **2 CH** sudah cukup mencakup area pengujian.
- **3 repeater** yang sudah terpasang di kilang jadi referensi penempatan (terbukti memberi cakupan baik).
- Instalasi harus perhatikan keselamatan **teknis maupun visual** (cegah persepsi negatif operator/personel lapangan). Krn lokasi di area kilang, perangkat harus penuhi **persyaratan sertifikasi**. Tahap uji coba: pemasangan **dibatasi setinggi manusia** — perangkat belum bersertifikasi utk **instalasi permanen** (`gate:cert-height`).

**Topologi jaringan & evaluasi teknologi:**
- **Sistem GLD diharapkan dapat mengadopsi topologi tsb sehingga CH juga dapat berfungsi sebagai repeater** (lih. `decisions.md` dec:28). ⚠️ **Catatan revisi:** notulensi resmi TIDAK menyatakan sistem corrosion monitoring "sudah terbukti bypass-ke-GW" atau "mesh-tree sudah diterapkan" sbg fakta established seperti sempat dicatat dari sumber informal — itu simplifikasi berlebih. Yang resmi: **tim diminta mengevaluasi** kapasitas GW/CH thd jumlah sensor yg bisa dilayani & sediakan indikator bila perlu tambah perangkat (action item, PIC Tim Komunikasi ITB) — **BELUM ada angka pasti** (bukan "<30 sensor" seperti sempat dicatat).
- Kebutuhan berbeda: **GLD berorientasi safety**, perlu komunikasi lebih intensif; **corrosion monitoring** menekankan keandalan alat, kirim data **~2×/hari** (jauh lebih jarang).
- Pemilihan teknologi komunikasi ke depan perlu pertimbangkan **chipset** yg dipakai shg implementasi tak perlu dibangun sepenuhnya dari awal.
- **Menarik dibandingkan** dgn performa jaringan sistem corrosion monitoring komersial (mis. Emerson), termasuk kemungkinan pakai konsep **WirelessHART** — action item studi banding (PIC Tim Komunikasi ITB), **belum dilakukan**.

**Catu Daya — Solar Panel (dibahas Pak Raihan, RU VII Kasim, dalam rapat 6 Agustus):**
- **Pak Raihan** menanyakan kebutuhan **solar panel** bila GLD menggunakan kombinasi baterai + solar. Pertamina menyatakan **ukuran fisik besar tidak masalah** (dicontohkan setara panel lampu PJU atau lebih).
- ⚠️ **Diminta juga cost-benefit analysis**: solar panel **vs** catu daya kabel (grid), termasuk **CAPEX kabel** (biaya pengadaan & instalasi kabel) sbg pembanding — bukan cuma hitungan Wp solar sendirian.
- **Tindak lanjut** (lih. tabel di bawah, PIC Beny/ITB Fisika): perhitungan Wp & cost-benefit **belum dibuat** per follow-up WA 8 Agustus — dilanjutkan/dikonfirmasi via WhatsApp krn perlu waktu hitung. Diskusi sebelumnya (di luar rapat ini): solar panel dinilai **menyulitkan instalasi & sempat tidak diizinkan Pertamina**; akan dihitung bila ternyata tidak masalah.
- ⚠️ Notulensi resmi (`Notulensi_Rapat_5Agustus2026_GLD.pdf`) **tidak mencatat poin ini secara tertulis** — direkonstruksi dari catatan informal + konfirmasi user (9 Agu) bahwa ini bagian dari pembahasan rapat 6 Agustus oleh Pak Raihan. Sudah ditambahkan ke `Deliverables/Notulen_Meeting_GLD_6Agustus2026.{docx,pdf}` sbg bagian 07.

**Status produksi unit (per 6 Agu):**
| Item | Jumlah |
|---|---|
| CH besar (seukuran paket baterai GLD — dec:171) | 9 |
| CH kecil | 7 |
| GLD (sesuai permintaan saat ini) | 4 |

**Requirement resmi pengembangan sistem GLD (Bab 4 notulensi):**
1. Sistem dirancang mampu deteksi **Benzene, Carbon Monoxide (CO), Hydrogen Sulfide (H2S)** — lih. dec:30, **belum direkonsiliasi** dgn `gate:gas-extra`/gate 6-kelas dec:17.
2. Sampel gas **tidak diambil langsung di area kilang** — disiapkan & dibawa tim Pertamina ke lokasi pengujian (dec:32).
3. ⚠️ **Sistem harus menampilkan nilai konsentrasi gas (ppm) secara real-time** — requirement eksplisit yang sempat terlewat dari catatan informal awal.
4. **Alarm dikonfigurasi berdasarkan threshold**: gas mudah terbakar → alarm setelah lewat batas bahaya kebakaran; gas toksik (CO, H2S) → alarm **segera** begitu lewat ambang batas keselamatan (dec:29).
5. Aplikasi perlu tampilkan info lokasi perangkat: kolom **Area DAN identitas Equipment** (dec:33) — ⚠️ bukan cuma "Area" seperti sempat dicatat.
6. **Jalur pembuangan gas** pasca-sampling perlu dievaluasi agar tak timbulkan paparan ke pengguna/lingkungan — action item (PIC Tim Instrumentasi ITB), **belum dijawab**.

**9 Tindak Lanjut resmi (dengan PIC) — menggantikan PIC generik yang sempat dipakai:**
| # | Tindak Lanjut | PIC |
|---|---|---|
| 1 | Menyusun desain mounting & bracket sesuai standar kilang | Tim Mekanik ITB |
| 2 | Menyusun skenario instalasi lengkap + dimensi pemasangan | Tim Mekanik & Vendor Mekanik |
| 3 | Mengevaluasi kapasitas Gateway & Cluster Head | Tim Komunikasi ITB |
| 4 | Mengembangkan fitur alarm berbasis threshold gas | Tim AI ITB |
| 5 | Menambahkan info Area & Equipment pada dashboard | Tim UI ITB |
| 6 | Mengkaji sistem pembuangan gas pasca-sampling | Tim Instrumentasi ITB |
| 7 | Studi perbandingan topologi dgn sistem Emerson/WirelessHART | Tim Komunikasi ITB |
| 8 | Menyusun rencana sertifikasi perangkat utk kilang | Tim ITB bersama Pertamina |
| 9 | Menghitung kebutuhan solar panel (Wp) & cost-benefit analysis vs catu daya kabel (+ CAPEX kabel) | Beny (ITB Fisika) |

**Follow-up WhatsApp (6–8 Agustus 2026) — kelanjutan pembahasan rapat 6 Agu:**
- **6 Agu 12:00** (Farhan Budiman): contoh desain repeater & bracket Emerson utk memudahkan mounting pada struktur existing, cc **Raihan Fakhar (RU VII Kasim)** — orang yang sama dgn "Pak Raihan" yang mengangkat topik solar panel di rapat.
- **6 Agu 12:12 & 12:17** (Farhan Budiman): contoh app **"Gateway Manager"** — jumlah device terdaftar/terhubung per GW, kapasitas GW, device tak terhubung, & visualisasi jaringan → **requirement fitur baru** utk dashboard/Operator Hub, belum ada di scope sw saat ini.
- **8 Agu 09:16** (Farhan Budiman): meneruskan pertanyaan solar panel dari rapat ke Beny utk dihitung.
- **8 Agu 12:49** (Beny Agustirandi, ITB Fisika): **belum ada perhitungan Wp** solar panel maupun cost-benefit analysis vs kabel — akan dihitung.

**Demo persiapan sebelum kunjungan Cilacap (6–8 Agu, mesh kampus):**
- Tiang **GW, CH1, CH2, CH3** disiapkan; **semua CH sudah masuk/terhubung ke GW**.
- Uji star GLD di **CH1 & CH2**: data masuk saat direquest (pull) — OK.
- Uji alarm real-time: GLD disemprot LPG → status server jadi **alarm otomatis tanpa pull request** — **push alarm berhasil** (lih. `decisions.md` dec:34, resolved di atas).
- Urutan demo: **aktifkan server → pasang GW → pasang CH → pasang GLD 24V.**

## Pre-scan EMC Telkom Test House (Okt 2026, dec:211)
| Perangkat | Uji | Hasil | Margin terkecil di luar band LoRa |
|---|---|---|---|
| GLD | Radiasi 30 MHz–1 GHz QP | Lulus kecuali 919,6–920,4 MHz (LoRa) | **0,51 dB @117,9 MHz** (pol H) |
| GLD | Radiasi 1–6 GHz Peak/AV | Lulus | 33,97 dB AV @1,81 GHz |
| GLD | Konduksi AC L1/L2 | Lulus | 6,03 dB QP @324 kHz |
| CH besar | Radiasi 30 MHz–1 GHz QP | Lulus kecuali 920,97 MHz (LoRa) | 3,28 dB @978,9 MHz |
| CH besar | Radiasi 1–6 GHz | Lulus | 5,56 dB AV @1,8425 GHz (≈2× LoRa) |
| CH besar | Konduksi DC | Lulus | >40 dB |
- Gate baru **gate:emc-lora-exclusion** — konfirmasi lab bahwa band pemancar LoRa dikecualikan dari EN 55032 (atau ulang ukur TX idle). **gate:emc-margin-118mhz** — margin GLD <1 dB di 117–127 MHz, rawan gagal di uji resmi; cari sumber (clock/DC-DC) sebelum uji akreditasi.
- Belum ada: uji imunitas (EN 61000-6-2), Gateway, CH kecil, laporan resmi.
