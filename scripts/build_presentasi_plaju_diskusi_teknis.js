/**
 * Generator deck presentasi: Diskusi Teknis Rencana Pemasangan GLD Multi-Modality di RU III Plaju (Des 2026).
 * Helper & gaya disalin dari build_presentasi_balongan_13nov.js; konten disesuaikan untuk tim IT & teknis RU III.
 *
 * Output : Deliverables/Instalasi_GLD_RU-III_Plaju/Presentasi_Diskusi_Teknis_GLD_RU-III_Plaju.pptx
 * Palet  : biru #2B5FCB + charcoal #262321 (aturan kerja repo).
 * Jalankan: NODE_PATH=<lokasi node_modules pptxgenjs> node scripts/build_presentasi_plaju_diskusi_teknis.js
 */

const path = require("path");
const PptxGenJS = require("pptxgenjs");

const OUT = path.resolve(__dirname, "..", "Deliverables", "Instalasi_GLD_RU-III_Plaju",
  "Presentasi_Diskusi_Teknis_GLD_RU-III_Plaju.pptx");

// ---------------------------------------------------------------- palet
const BLUE = "2B5FCB";
const BLUE_DK = "1E4499";
const CHAR = "262321";
const CHAR_SOFT = "4A4642";
const SURF = "F2F5FC";
const SURF_2 = "E7ECF8";
const LINE = "D5DCEC";
const WHITE = "FFFFFF";
const MUTED = "6E6A66";
const WARN = "B4520F";
const WARN_BG = "FBEEE4";
const OK = "1F7A43";
const OK_BG = "E6F2EB";
const HOLD = "7A6A18";
const HOLD_BG = "F6F1DC";
const PERTAMINA = "2E5F8A";
const PERTAMINA_BG = "E7EFF6";
const VENDOR = "8A4A15";
const VENDOR_BG = "F5EBE1";

const FONT = "Calibri";
const SERIF = "Cambria";

const W = 13.333, H = 7.5;
const M = 0.62;

const pres = new PptxGenJS();
pres.layout = "LAYOUT_WIDE";
pres.author = "LAPI Ganesha Utama";
pres.company = "PT LAPI Ganesha Utama";
pres.title = "Diskusi Teknis Pemasangan GLD Multi-Modality — RU III Plaju";

// ---------------------------------------------------------------- helper
function shadow() {
  return { type: "outer", color: "1A2740", blur: 10, offset: 2, angle: 90, opacity: 0.10 };
}
function slideLight() {
  const s = pres.addSlide();
  s.background = { color: WHITE };
  return s;
}
function slideDark() {
  const s = pres.addSlide();
  s.background = { color: CHAR };
  return s;
}
function heading(s, kicker, title, opts = {}) {
  const y = opts.y === undefined ? 0.46 : opts.y;
  s.addText(kicker.toUpperCase(), {
    x: M, y: y, w: 10.5, h: 0.26, isTextBox: true, margin: 0,
    fontFace: FONT, fontSize: 11, bold: true, charSpacing: 1.6, color: BLUE,
  });
  s.addText(title, {
    x: M, y: y + 0.28, w: opts.w || 11.9, h: opts.h || 0.66, isTextBox: true, margin: 0,
    fontFace: SERIF, fontSize: opts.size || 29, bold: true, color: CHAR, valign: "top",
  });
}
function footnote(s, text, y) {
  s.addText(text, {
    x: M, y: y === undefined ? 6.9 : y, w: W - 2 * M, h: 0.34, isTextBox: true, margin: 0,
    fontFace: FONT, fontSize: 9.5, italic: true, color: MUTED, valign: "top",
  });
}
function card(s, x, y, w, h, fill) {
  s.addShape(pres.ShapeType.roundRect, {
    x, y, w, h, rectRadius: 0.07,
    fill: { color: fill || SURF }, line: { color: LINE, width: 0.75 }, shadow: shadow(),
  });
}
function chip(s, x, y, label, fg, bg, w) {
  const width = w || 1.4;
  s.addShape(pres.ShapeType.roundRect, {
    x, y, w: width, h: 0.27, rectRadius: 0.13,
    fill: { color: bg }, line: { color: bg },
  });
  s.addText(label, {
    x, y, w: width, h: 0.27, isTextBox: true, margin: 0,
    fontFace: FONT, fontSize: 9.5, bold: true, color: fg, align: "center", valign: "middle",
  });
}
function badge(s, x, y, n, d, color) {
  const dia = d || 0.44;
  s.addShape(pres.ShapeType.ellipse, {
    x, y, w: dia, h: dia, fill: { color: color || BLUE }, line: { color: color || BLUE },
  });
  s.addText(String(n), {
    x, y, w: dia, h: dia, isTextBox: true, margin: 0,
    fontFace: FONT, fontSize: 14, bold: true, color: WHITE, align: "center", valign: "middle",
  });
}
/** Progress bar horizontal dengan penanda rencana (opsional). */
function progressBar(s, x, y, w, pct, planPct, color) {
  const h = 0.22;
  s.addShape(pres.ShapeType.roundRect, {
    x, y, w, h, rectRadius: 0.05, fill: { color: "E7EBEE" }, line: { color: "E7EBEE" },
  });
  s.addShape(pres.ShapeType.roundRect, {
    x, y, w: Math.max(w * (pct / 100), 0.06), h, rectRadius: 0.05,
    fill: { color: color || BLUE }, line: { color: color || BLUE },
  });
  if (planPct !== undefined) {
    const px = x + w * (planPct / 100);
    s.addShape(pres.ShapeType.line, {
      x: px, y: y - 0.05, w: 0, h: h + 0.1, line: { color: CHAR, width: 1.25, dashType: "dash" },
    });
  }
}
function prioTag(s, x, y, level) {
  const map = { P1: ["C0392B", "FCE7E4"], P2: [HOLD, HOLD_BG], P3: ["5B7A90", "E9EEF2"] };
  const [fg, bg] = map[level];
  chip(s, x, y, level, fg, bg, 0.5);
}

// ---------------------------------------------------------------- helper tambahan
const ASSET = (p) => path.resolve(__dirname, "assets", p);
function bullets(s, x, y, w, h, items, size, color) {
  s.addText(items.map((t) => ({ text: t, options: { bullet: { indent: 14 }, breakLine: true } })), {
    x, y, w, h, isTextBox: true, margin: 0, valign: "top",
    fontFace: FONT, fontSize: size || 12, color: color || CHAR_SOFT, paraSpaceAfter: 5, lineSpacingMultiple: 1.05,
  });
}
function cardTitle(s, x, y, w, title, color) {
  s.addText(title, {
    x, y, w, h: 0.34, isTextBox: true, margin: 0,
    fontFace: FONT, fontSize: 14, bold: true, color: color || CHAR,
  });
}
function table(s, rows, opts) {
  const head = rows[0].map((t) => ({
    text: t, options: { bold: true, color: WHITE, fill: { color: opts.headColor || CHAR }, fontSize: opts.size || 11 },
  }));
  const body = rows.slice(1).map((r, i) => r.map((t, j) => ({
    text: t, options: {
      fill: { color: i % 2 ? WHITE : SURF }, fontSize: opts.size || 11,
      bold: opts.boldFirst && j === 0, color: CHAR,
    },
  })));
  s.addTable([head, ...body], {
    x: opts.x, y: opts.y, w: opts.w, colW: opts.colW, fontFace: FONT,
    border: { type: "solid", pt: 0.5, color: LINE }, margin: [3, 6, 3, 6], valign: "middle",
    rowH: opts.rowH,
  });
}
const SRC = "Sumber: dokumen teknis GLD V2 (TDS Rev 4.0 & dokumen teknis sertifikasi), Spesifikasi Material Instalasi rev 1.5, tabel alokasi perangkat per RU.";


const SRC_SPEK = "Sumber: Spesifikasi Material & Kebutuhan Instalasi GLD rev 1.5 (disusun untuk RU IV Cilacap) — angka USULAN dapat disesuaikan dengan standar RU III.";
const SRC_MOC = "Sumber: MoC No. 15769/RU IV — Field Test Multi-Modality Gas Leak Detector Area SRU, RU IV Cilacap (Nov 2026).";
function seg(s, x1, y1, x2, y2, o = {}) {
  s.addShape(pres.ShapeType.line, {
    x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1),
    flipV: (x2 - x1) * (y2 - y1) < 0,
    line: { color: o.color || CHAR, width: o.width || 1.25, dashType: o.dash, endArrowType: o.arrow },
  });
}
function box(s, x, y, w, h, text, o = {}) {
  s.addShape(pres.ShapeType.roundRect, {
    x, y, w, h, rectRadius: 0.05, fill: { color: o.fill || WHITE }, line: { color: o.line || CHAR_SOFT, width: 1 },
  });
  s.addText(text, {
    x, y, w, h, isTextBox: true, margin: 0, fontFace: FONT, fontSize: o.size || 9.5, bold: true,
    color: o.color || CHAR, align: "center", valign: "middle",
  });
}
function imgCover(s, p, pw, ph, x, y, bw, bh) {
  const k = Math.max(bw / pw, bh / ph);
  s.addImage({ path: ASSET(p), x, y, w: pw * k, h: ph * k, sizing: { type: "cover", w: bw, h: bh } });
}

function label(s, text, x, y, w, h, o = {}) {
  s.addText(text, {
    x, y, w, h: h || 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: o.size || 10,
    bold: !!o.bold, color: o.color || CHAR_SOFT, align: o.align || "left", valign: o.valign || "middle",
  });
}
const PLJ = path.resolve(__dirname, "..", "Deliverables", "Instalasi_GLD_RU-III_Plaju");

// ================================================================ 1 · sampul
(function cover() {
  const s = slideDark();
  s.addShape(pres.ShapeType.ellipse, { x: 9.5, y: -1.9, w: 6.2, h: 6.2, fill: { color: BLUE_DK, transparency: 68 }, line: { color: BLUE_DK, transparency: 68 } });
  s.addShape(pres.ShapeType.ellipse, { x: 11.0, y: 3.6, w: 3.4, h: 3.4, fill: { color: BLUE, transparency: 80 }, line: { color: BLUE, transparency: 80 } });
  s.addText("PT LAPI GANESHA UTAMA  ·  LAB IoT & FISIKA ITB", { x: M, y: 0.92, w: 9.5, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, bold: true, charSpacing: 1.8, color: "9FB4E6" });
  s.addText("Diskusi Teknis Rencana Pemasangan\nGas Leak Detection (GLD) Multi-Modality — RU III Plaju", { x: M, y: 1.45, w: 11.8, h: 1.9, isTextBox: true, margin: 0, fontFace: SERIF, fontSize: 34, bold: true, color: WHITE, lineSpacing: 40 });
  s.addText("Gambaran sistem, kebutuhan PC server & jaringan untuk tim IT, kebutuhan lapangan, pembagian peran LGU dan RU III, serta tahapan pekerjaan — disusun dari pengalaman RU IV Cilacap dan RU VI Balongan.", { x: M, y: 3.5, w: 10.4, h: 0.95, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 14, color: "CFD8EA", lineSpacing: 20 });
  s.addShape(pres.ShapeType.roundRect, { x: M, y: 4.7, w: 6.6, h: 0.6, rectRadius: 0.1, fill: { color: BLUE }, line: { color: BLUE } });
  s.addText("Microsoft Teams  ·  Desember 2026", { x: M + 0.2, y: 4.7, w: 6.2, h: 0.6, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13, bold: true, color: WHITE, valign: "middle" });
  s.addText("Tim IT & tim teknis RU III Plaju · Pertamina Patra Niaga · LGU & ITB", { x: M, y: 5.45, w: 9, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11, color: "8E9AB4" });
  s.addNotes("Pembuka: terima kasih kepada Mas Simon dan tim IT RU III Plaju atas undangannya. Tujuan rapat: menyepakati kebutuhan PC server dan jaringan, data lapangan yang dibutuhkan, pembagian peran, dan jadwal site survey. Perangkat dari LGU sudah siap, sehingga waktu pekerjaan di RU III terutama ditentukan oleh data, izin, dan PC server.");
})();

// ================================================================ 2 · agenda
(function agenda() {
  const s = slideLight();
  heading(s, "Agenda", "Enam hal yang akan kita bahas");
  const items = [
    ["1", "Apa itu GLD", "Fungsi, mekanisme pengukuran, arsitektur, komponen, dan hasil uji."],
    ["2", "Peran LGU dan RU III", "Pembagian tanggung jawab — default mengikuti pola RU IV Cilacap."],
    ["3", "PC server & jaringan", "Spesifikasi PC, LAN-1/LAN-2, port, firewall — pertanyaan untuk tim IT."],
    ["4", "Pelajaran dari Cilacap & Balongan", "Hal yang dulu menahan pekerjaan dan cara mencegahnya di RU III."],
    ["5", "Kebutuhan lapangan & sertifikasi", "Klasifikasi area, titik, catu daya, mounting, gas target."],
    ["6", "Tahapan & konfirmasi", "Urutan kerja, jadwal site survey, PIC, dan keputusan hari ini."],
  ];
  items.forEach((it, i) => {
    const y = 1.6 + i * 0.8;
    badge(s, M, y, it[0], 0.44);
    s.addText(it[1], { x: M + 0.66, y: y - 0.05, w: 11.4, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 15, bold: true, color: CHAR });
    s.addText(it[2], { x: M + 0.66, y: y + 0.25, w: 11.4, h: 0.28, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, color: CHAR_SOFT });
  });
  footnote(s, "Dokumen pendamping: Bahan Diskusi Teknis (LGU/GLD/DIS-PLJ/2026-001) dan Spesifikasi PC Server & Jaringan RU III (LGU/GLD/PCS-PLJ/2026-001).", 6.62);
  s.addNotes("Fokus utama untuk tim IT adalah bagian 3. Bagian 2 menegaskan siapa mengerjakan apa supaya tidak ada pekerjaan yang menunggu karena belum jelas pemiliknya.");
})();

// ================================================================ 3 · posisi program
(function program() {
  const s = slideLight();
  heading(s, "Pendahuluan", "GLD Tahap 2 — enam Refinery Unit, RU III mulai persiapan");
  card(s, M, 1.65, 5.6, 4.95, SURF);
  cardTitle(s, M + 0.3, 1.85, 5.0, "Posisi program saat ini");
  const rows = [
    ["RU VII Kasim", "GLD V1 telah diuji di lapangan (Desember 2025)."],
    ["RU IV Cilacap", "Survey selesai; MoC field test area SRU terbit. Infrastruktur disiapkan lebih dulu, pemasangan GLD menunggu sertifikat Ex."],
    ["RU VI Balongan", "Survey 17 Nov; rencana instalasi, box PSU, dan PC server disiapkan."],
    ["RU III Plaju", "Diskusi teknis (rapat ini), lalu site survey."],
  ];
  rows.forEach((r, i) => {
    const y = 2.35 + i * 1.03;
    chip(s, M + 0.3, y, r[0], WHITE, i === 3 ? BLUE : CHAR_SOFT, 1.55);
    s.addText(r[1], { x: M + 2.0, y: y - 0.05, w: 3.45, h: 0.95, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11, color: CHAR_SOFT, valign: "top" });
  });
  cardTitle(s, 6.65, 1.7, 6.0, "Alokasi perangkat per RU (rencana)");
  table(s, [
    ["Refinery Unit", "GLD", "Cluster Head", "Gateway"],
    ["RU II Dumai", "10", "3", "1"],
    ["RU III Plaju", "4", "3", "1"],
    ["RU IV Cilacap", "3", "2", "1"],
    ["RU V Balikpapan", "2", "1", "1"],
    ["RU VI Balongan", "4", "2", "2"],
    ["RU VII Kasim", "5", "11", "1"],
    ["Total", "28", "22", "7"],
  ], { x: 6.65, y: 2.1, w: 6.05, colW: [2.45, 1.1, 1.4, 1.1], size: 12, boldFirst: true, rowH: 0.42 });
  s.addShape(pres.ShapeType.rect, { x: 6.65, y: 2.1 + 0.42 * 2, w: 6.05, h: 0.42, fill: { color: BLUE, transparency: 85 }, line: { color: BLUE, width: 1.5 } });
  s.addText("Jumlah CH dan Gateway final ditetapkan dari uji sinyal LoRa saat site survey. Tiap RU mendapat 1 PC server lokal.", { x: 6.65, y: 5.6, w: 6.05, h: 0.7, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11, italic: true, color: MUTED });
  footnote(s, "Sumber alokasi: tabel alokasi perangkat per RU (3 Nov 2026).");
  s.addNotes("RU III direncanakan 4 GLD, 3 Cluster Head, 1 Gateway. Perangkat untuk RU III sudah siap di LGU.");
})();

// ================================================================ 4–9 · sistem (sama dengan deck RU VI)
(function fitur() {
  const s = slideLight();
  heading(s, "1 · Apa itu GLD", "Penjelasan fungsional — apa yang dilakukan GLD");
  s.addImage({ path: ASSET("assembly_photos_0710/IMG_14.35.32.jpg"), x: M, y: 1.65, w: 4.3, h: 4.3 * 737 / 1000 });
  s.addText("GLD V2: mengenali jenis gas, membunyikan alarm lokal, dan mengirim data ke server — standalone & advisory.", { x: M, y: 1.65 + 4.3 * 737 / 1000 + 0.08, w: 4.3, h: 0.5, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 10, italic: true, color: MUTED });
  const feats = [
    ["Multi-sensor 8 kanal", "8 sensor gas MOS dibaca bersamaan — pola respons gabungan, bukan satu sensor tunggal."],
    ["AI di dalam perangkat", "Klasifikasi Clean Air / LPG / H₂ langsung di ESP32-S3; akurasi validasi lab >99%."],
    ["Alarm lokal & ke server", "Beacon visual + audible di unit; alarm dikirim otomatis ke server (±10 detik)."],
    ["Komunikasi LoRa mesh", "920–923 MHz; jarak diperpanjang lewat Cluster Head multi-hop (teruji 8 CH)."],
    ["Antarmuka RS-485", "Modbus RTU read-only — dapat dibaca sistem lain bila diperlukan."],
    ["Catu daya 24 VDC", "Konsumsi maks. ±8 W (≈0,33 A); PSU di luar unit."],
  ];
  feats.forEach((f, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 5.25 + col * 3.85, y = 1.65 + row * 1.6;
    card(s, x, y, 3.7, 1.45, SURF);
    s.addText(f[0], { x: x + 0.2, y: y + 0.12, w: 3.3, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13, bold: true, color: BLUE });
    s.addText(f[1], { x: x + 0.2, y: y + 0.45, w: 3.3, h: 0.95, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, color: CHAR_SOFT, valign: "top" });
  });
  footnote(s, "Kelas gas saat ini: Clean Air, LPG, H₂. Gas lain (mis. H₂S, metana) ditambahkan lewat pengambilan dataset di lokasi.");
  s.addNotes("Keunggulan multi-sensor + AI: pola 8 sensor sekaligus untuk mengenali jenis gas. Kelas gas saat ini 3; gas tambahan per RU memerlukan dataset dari chamber di lokasi.");
})();

(function mekanisme() {
  const s = slideLight();
  heading(s, "1 · Apa itu GLD", "Mekanisme pengukuran — dari gas menjadi label jenis gas");
  const steps = [
    ["Gas masuk", "Udara sekitar masuk melalui wire mesh stainless; kipas kecil membantu aliran ke ruang sensor."],
    ["8 sensor merespons", "Resistansi tiap sensor MOS berubah — tiap sensor punya kepekaan berbeda terhadap tiap gas."],
    ["Pembacaan sinyal", "Tegangan 8 kanal dibaca bersamaan oleh ADC 24-bit."],
    ["Pola gas", "Gabungan respons 8 sensor membentuk pola khas untuk tiap jenis gas."],
    ["Klasifikasi AI di unit", "Model AI di ESP32-S3 → label jenis gas + confidence, <166 ms."],
    ["Alarm & kirim data", "Beacon menyala; data dikirim lewat LoRa ke Cluster Head → Gateway → server."],
  ];
  steps.forEach((st, i) => {
    const y = 1.6 + i * 0.8;
    badge(s, M, y, i + 1, 0.42);
    s.addText(st[0], { x: M + 0.6, y: y - 0.05, w: 6.6, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13.5, bold: true, color: CHAR });
    s.addText(st[1], { x: M + 0.6, y: y + 0.24, w: 6.6, h: 0.5, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11, color: CHAR_SOFT, valign: "top" });
  });
  const x0 = 8.05, pw = 2.0, ph = pw * 256 / 282;
  s.addImage({ path: ASSET("balongan_13nov/sensor_array_foto.jpg"), x: x0, y: 1.6, w: pw, h: ph });
  label(s, "Papan sensor: 8 sensor gas seri MQ dalam satu unit GLD.", x0 + pw + 0.15, 1.6, W - M - x0 - pw - 0.15, ph, { size: 10.5, valign: "middle" });
  const cw = W - M - x0, ch = cw * 300 / 430;
  s.addImage({ path: ASSET("balongan_13nov/respons_sensor_h2.jpg"), x: x0, y: 3.65, w: cw, h: ch });
  label(s, "Contoh respons 8 sensor saat paparan H₂ (uji lab).", x0, 3.7 + ch, cw, 0.4, { size: 9.5, color: MUTED, valign: "top" });
  card(s, M, 6.45, 7.2, 0.6, OK_BG);
  s.addText("Keluaran GLD: label jenis gas & confidence — bukan konsentrasi (%LEL/ppm). GLD melengkapi detektor FGDS eksisting.", { x: M + 0.2, y: 6.45, w: 6.8, h: 0.6, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 10.5, bold: true, color: OK, valign: "middle" });
  s.addNotes("Perbedaan dengan detektor konvensional: FGDS memberi konsentrasi satu jenis gas; GLD mengenali jenis gas dari pola 8 sensor.");
})();

(function arsitektur() {
  const s = slideLight();
  heading(s, "1 · Arsitektur sistem", "Dari GLD hingga server — berjalan lokal, tanpa internet");
  s.addImage({ path: ASSET("rapat_22okt/block_diagram.jpg"), x: M, y: 1.6, w: 7.9, h: 7.9 * 819 / 1600 });
  s.addText("Block diagram: area FIELD dan BUILDING. Biru = disuplai LGU, kuning = instalasi, mounting & infrastruktur oleh pihak RU.", { x: M, y: 1.6 + 7.9 * 819 / 1600 + 0.06, w: 8.3, h: 0.4, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 10, italic: true, color: MUTED });
  const steps = [
    ["GLD", "Deteksi gas & klasifikasi AI di unit, alarm lokal"],
    ["Cluster Head", "Relay LoRa mesh; panel surya atau 5 VDC"],
    ["Gateway", "Antena di atap/tiang, adaptor di dalam ruangan"],
    ["Router → PC server", "Wi-Fi lokal → LAN; MQTT broker + dashboard"],
    ["Intranet kantor", "LAN kedua PC: akses dashboard/API saja"],
  ];
  steps.forEach((st, i) => {
    const y = 1.6 + i * 0.98;
    badge(s, 9.25, y, i + 1, 0.42);
    s.addText(st[0], { x: 9.8, y: y - 0.04, w: 3.0, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13, bold: true, color: CHAR });
    s.addText(st[1], { x: 9.8, y: y + 0.27, w: 3.0, h: 0.6, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 10.5, color: CHAR_SOFT, valign: "top" });
  });
  card(s, M, 6.25, 12.1, 0.55, OK_BG);
  s.addText("Sistem standalone & advisory — tidak tersambung ke F&G/DCS kilang dan tidak memerlukan koneksi internet.", { x: M + 0.25, y: 6.25, w: 11.6, h: 0.55, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 12, bold: true, color: OK, valign: "middle" });
  s.addNotes("Alur data: GLD → LoRa → CH → Gateway → Wi-Fi → router LGU → Cat6 → PC server. LAN kedua PC ke intranet kantor hanya untuk dashboard/API; PC tidak meneruskan lalu lintas antar jaringan.");
})();

(function spesifikasi() {
  const s = slideLight();
  heading(s, "1 · Komponen", "Spesifikasi yang relevan untuk instalasi");
  table(s, [
    ["Parameter", "GLD", "Cluster Head", "Gateway"],
    ["Catu daya", "24 VDC, maks. ±8 W; kabel 2 inti dari PSU", "Panel surya + baterai, atau 5 VDC", "Adaptor 5 VDC dari UPS di ruangan"],
    ["Pemasangan", "Pelat U-bolt 250 × 250 mm ke pipa 2\" (OD 60,3 mm)", "Tiang/pagar 3–5 m; U-bolt sesuai OD", "Antena di atap/tiang; koaksial ≤15 m + arrester"],
    ["Dimensi / berat", "200 × 90 × 290 mm / ±2,4 kg", "—", "—"],
    ["Kabel masuk", "Cable gland M20 × 1,5", "—", "Kabel daya & koaksial"],
    ["Komunikasi", "LoRa 920–923 MHz ke CH", "LoRa mesh antar-CH", "LoRa → Wi-Fi 2,4 GHz ke router"],
    ["Lingkungan", "−20 s/d +60 °C; IP66 (target)", "Outdoor", "Outdoor (antena)"],
    ["Area pasang", "Sesuai HAC; area terklasifikasi menunggu sertifikat Ex", "Area aman / unclassified", "Area aman / unclassified"],
  ], { x: M, y: 1.65, w: 12.1, colW: [1.9, 4.0, 3.1, 3.1], size: 11.5, boldFirst: true, rowH: 0.5 });
  card(s, M, 5.85, 12.1, 0.75, WARN_BG);
  s.addText("Usulan klasifikasi sertifikasi GLD: II 2G Ex db IIC T4 Gb (Zona 1). Sertifikat belum terbit.", { x: M + 0.25, y: 5.85, w: 11.6, h: 0.75, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, bold: true, color: WARN, valign: "middle" });
  footnote(s, SRC);
  s.addNotes("Hanya spesifikasi yang relevan untuk instalasi. Datasheet lengkap tersedia bila diminta.");
})();

(function pengujian() {
  const s = slideLight();
  heading(s, "1 · Komponen", "Hasil pengujian yang sudah dilakukan");
  const rows = [
    ["Factory Acceptance Test (FAT)", "7 dari 7 item lulus", "Uji laboratorium, Okt 2026", OK, OK_BG],
    ["Push alarm otomatis", "GLD disemprot LPG → alarm muncul di server tanpa permintaan", "Demo mesh kampus, Agu 2026", OK, OK_BG],
    ["Jaringan mesh multi-hop", "8 Cluster Head, failover parent berjalan", "Uji se-kampus ITB", OK, OK_BG],
    ["Ketahanan RF", "Stabil terhadap interferensi co-channel 10–25 dBm", "Hasil awal, Sep 2026", HOLD, HOLD_BG],
    ["EMC", "Pengujian di Telkom Test House", "Okt–Des 2026", HOLD, HOLD_BG],
    ["Uji lapangan GLD V1", "Pengujian lapangan versi pertama", "RU VII Kasim, Des 2025", OK, OK_BG],
  ];
  rows.forEach((r, i) => {
    const y = 1.65 + i * 0.78;
    card(s, M, y, 12.1, 0.66, WHITE);
    s.addShape(pres.ShapeType.rect, { x: M, y, w: 0.1, h: 0.66, fill: { color: r[3] }, line: { color: r[3] } });
    s.addText(r[0], { x: M + 0.3, y, w: 3.4, h: 0.66, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13, bold: true, color: CHAR, valign: "middle" });
    s.addText(r[1], { x: 4.4, y, w: 5.2, h: 0.66, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, color: CHAR_SOFT, valign: "middle" });
    chip(s, 9.75, y + 0.19, r[2], r[3], r[4], 2.8);
  });
  footnote(s, "Uji di atas adalah uji laboratorium/kampus — validasi kinerja di lingkungan kilang dilakukan saat field test di RU.", 6.45);
  s.addNotes("Sampaikan apa adanya: lulus di lab/kampus, validasi lapangan kilang V2 justru tujuan field test di RU.");
})();

// ================================================================ 2 · peran (default pola RU IV Cilacap)
(function peran() {
  const s = slideLight();
  heading(s, "2 · Peran LGU dan RU III", "Pembagian tanggung jawab — default pola RU IV Cilacap");
  const cols = [
    ["LGU & ITB", BLUE, SURF, [
      "Unit GLD, Cluster Head (termasuk panel surya & bracket), Gateway + antena",
      "Router lapangan, konfigurasi jaringan GLD (LAN-1)",
      "Instalasi aplikasi server: broker MQTT, backend, dashboard, database",
      "Basis desain mounting, rencana instalasi, cable schedule, BoQ",
      "Gas chamber, dataset on-site, training & inference model AI",
      "Supervisi teknis & QA selama pemasangan",
      "Terminasi 24 VDC, energize, commissioning, SAT, pelatihan operator",
    ]],
    ["Pertamina RU III", PERTAMINA, PERTAMINA_BG, [
      "PIC, akses site, safety induction, pendampingan",
      "Gambar HAC; penetapan titik bersama LGU; MoC, TRA/JSA, izin kerja",
      "Pelaksana instalasi fisik (internal/kontraktor RU), termasuk HSE ketinggian",
      "Material: tiang/pondasi, pelat U-bolt, JB, PSU 24 VDC, kabel, gland, grounding",
      "Ruang Gateway, mast antena, koaksial & penangkal petir",
      "PC server, UPS, stopkontak (IT RU III)",
      "Titik LAN intranet, IP statis, aturan firewall (IT RU III)",
    ]],
  ];
  cols.forEach((c, i) => {
    const x = M + i * 6.15;
    card(s, x, 1.65, 5.95, 4.95, c[2]);
    s.addShape(pres.ShapeType.rect, { x, y: 1.65, w: 5.95, h: 0.5, fill: { color: c[1] }, line: { color: c[1] } });
    s.addText(c[0], { x: x + 0.25, y: 1.65, w: 4.0, h: 0.5, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 15, bold: true, color: WHITE, valign: "middle" });
    c[3].forEach((t, k) => {
      const ry = 2.3 + k * 0.6;
      if (k > 0) s.addShape(pres.ShapeType.line, { x: x + 0.2, y: ry - 0.06, w: 5.55, h: 0, line: { color: LINE, width: 0.75 } });
      s.addShape(pres.ShapeType.rect, { x: x + 0.25, y: ry + 0.13, w: 0.24, h: 0.24, fill: { color: WHITE }, line: { color: c[1], width: 1.25 } });
      s.addText(t, { x: x + 0.65, y: ry, w: 5.15, h: 0.5, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 12, color: CHAR, valign: "middle" });
    });
  });
  footnote(s, "Pola RU IV Cilacap: RU penyedia material & pelaksana instalasi fisik; LGU perangkat, supervisi/QA, dan pekerjaan elektrikal khusus GLD. Dapat disesuaikan dengan praktik RU III dan disepakati di rapat ini.");
  s.addNotes("Default-nya sama dengan RU IV Cilacap. Tegaskan bahwa pemasangan fisik, termasuk kerja di ketinggian dan HSE-nya, dilakukan pelaksana dari pihak RU; LGU tidak menjadi pelaksana fisik. Bila RU III ingin pembagian lain, dicatat sebagai keputusan rapat.");
})();

(function peranTahap() {
  const s = slideLight();
  heading(s, "2 · Peran LGU dan RU III", "Siapa mengerjakan apa — per tahap");
  table(s, [
    ["Tahap", "LGU & ITB", "Pertamina RU III"],
    ["Diskusi teknis & data awal", "Bahan diskusi, spesifikasi PC & jaringan", "Jawaban IT, gambar HAC, plot plan, gas target"],
    ["Site survey", "Uji sinyal LoRa, usulan titik GLD/CH/GW", "Akses, pendampingan, penetapan titik, konfirmasi HSE"],
    ["Desain & dokumen", "Rencana instalasi, cable schedule, BoQ, diagram lokasi", "Review & persetujuan; MoC, TRA/JSA"],
    ["Persiapan", "Perangkat, router, aplikasi, gas chamber (siap)", "Material, PC server, UPS, LAN/IP, izin kerja"],
    ["Pemasangan fisik", "Supervisi & QA", "Pelaksana instalasi + HSE ketinggian"],
    ["Dataset & model", "Chamber di kantor kilang, training, inference", "Ruang non-proses, bantuan sampel gas"],
    ["Commissioning & SAT", "Terminasi, energize, uji alarm, pelatihan", "Saksi, berita acara, serah terima"],
    ["Field test", "Monitoring, evaluasi, laporan", "Operasi advisory, umpan balik"],
  ], { x: M, y: 1.6, w: 12.1, colW: [2.6, 4.75, 4.75], size: 11.5, boldFirst: true, rowH: 0.52 });
  footnote(s, "Pengecualian di RU VI Balongan (box Ex d berisi PSU dan PC server pinjaman dari LGU) bukan pola default; bila diperlukan di RU III, dibahas terpisah.", 6.6);
  s.addNotes("Tabel ini menurunkan pembagian peran ke tiap tahap. Untuk tim IT, porsi utama ada di tahap persiapan: PC server, UPS, LAN, IP statis, firewall.");
})();

// ================================================================ 3 · PC server & jaringan
(function server() {
  const s = slideLight();
  heading(s, "3 · PC server & jaringan", "Jaringan GLD (LAN-1) terpisah dari intranet kantor (LAN-2)");
  const iw = 7.2, ih = iw * 1068 / 2145;
  s.addImage({ path: path.join(PLJ, "Diagram_Jaringan_PC_Server_GLD_RU-III_Plaju.png"), x: M, y: 1.6, w: iw, h: ih });
  table(s, [
    ["Komponen", "Minimum"],
    ["Bentuk", "PC fisik (bukan VM)"],
    ["Prosesor", "4 core (rek. Core i5 gen-12)"],
    ["Memori", "8 GB (rek. 16 GB)"],
    ["Penyimpanan", "SSD 256 GB (rek. 512 GB)"],
    ["Jaringan", "2 port LAN Gigabit"],
    ["OS", "Windows 11 Pro / Ubuntu Server"],
    ["Daya", "220 VAC + UPS ±1 kVA"],
  ], { x: 8.5, y: 1.6, w: 4.2, colW: [1.4, 2.8], size: 11, boldFirst: true, rowH: 0.4 });
  table(s, [
    ["Port", "Layanan", "Ke intranet?"],
    ["TCP 3002", "Dashboard web", "Ya"],
    ["TCP 4000", "API backend", "Ya"],
    ["TCP 1884 / 1880", "MQTT / Node-RED", "Tidak (LAN-1)"],
  ], { x: M, y: 1.6 + ih + 0.15, w: 7.2, colW: [1.9, 3.3, 2.0], size: 10.5, boldFirst: true, rowH: 0.3 });
  card(s, 8.5, 5.05, 4.2, 1.45, OK_BG);
  s.addText("Tanpa internet. PC tidak meneruskan lalu lintas antara LAN-1 dan LAN-2. Aplikasi mendukung MySQL/MariaDB.", { x: 8.7, y: 5.05, w: 3.85, h: 1.45, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, bold: true, color: OK, valign: "middle" });
  footnote(s, "Detail: Spesifikasi PC Server & Jaringan — GLD RU III Plaju (LGU/GLD/PCS-PLJ/2026-001). Port 1884 = nilai pengembangan, dikonfirmasi saat instalasi.", 6.95);
  s.addNotes("Untuk tim IT: yang dibuka ke intranet hanya TCP 3002 dan 4000 dari subnet kantor ke IP PC server. Broker MQTT dan Node-RED hanya di jaringan GLD. Pengalaman Balongan: pengadaan PC dari IT RU butuh waktu, mohon dimulai segera.");
})();

(function pertanyaanIT() {
  const s = slideLight();
  heading(s, "3 · PC server & jaringan", "Pertanyaan untuk tim IT RU III");
  const qs = [
    ["PC server", "Disediakan IT RU III? Kapan tersedia?"],
    ["Sistem operasi", "Standar OS, antivirus/endpoint, pembaruan"],
    ["Hak instalasi", "Hak administrator untuk LGU saat instalasi aplikasi"],
    ["Database", "Ada standar (MySQL/MariaDB atau lainnya)?"],
    ["Router LGU", "Boleh router Wi-Fi 2,4 GHz tertutup, atau harus kabel?"],
    ["Intranet", "1 titik LAN + IP statis; subnet, gateway, VLAN"],
    ["Firewall", "Izin masuk TCP 3002 & 4000 dari subnet kantor"],
    ["Pengguna", "Daftar pengguna; akun lokal atau login kantor?"],
    ["Akses remote", "Boleh pemeliharaan jarak jauh lewat jalur resmi?"],
    ["Data & backup", "Kebijakan backup; perlu kirim ke server pusat?"],
    ["Keamanan", "Kuesioner/dokumen keamanan yang diwajibkan"],
    ["Radio", "Aturan frekuensi 920–923 MHz di area"],
  ];
  qs.forEach((q, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = M + col * 6.15, y = 1.6 + row * 0.85;
    card(s, x, y, 5.95, 0.72, i < 7 ? SURF : WHITE);
    badge(s, x + 0.15, y + 0.15, i + 1, 0.42, i < 7 ? BLUE : CHAR_SOFT);
    s.addText(q[0], { x: x + 0.72, y: y + 0.04, w: 5.1, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13, bold: true, color: CHAR });
    s.addText(q[1], { x: x + 0.72, y: y + 0.34, w: 5.1, h: 0.32, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, color: CHAR_SOFT });
  });
  footnote(s, "Butir 1–7 (biru) dibutuhkan sebelum mobilisasi; butir 8–12 dapat dijawab menyusul.", 6.75);
  s.addNotes("Daftar yang sama ada di Bahan Diskusi Teknis (IT-1 s/d IT-12). Bila belum bisa dijawab di rapat, mohon jawaban tertulis maksimal satu minggu.");
})();

// ================================================================ 4 · pelajaran
(function pelajaran() {
  const s = slideLight();
  heading(s, "4 · Pelajaran dari Cilacap & Balongan", "Hal yang dulu menahan pekerjaan — dicegah sejak awal di RU III");
  table(s, [
    ["Yang terjadi", "Usulan untuk RU III"],
    ["Cilacap: titik GLD ternyata di area Class I Div. 2 — pemasangan GLD menunggu sertifikat Ex", "Cek HAC sejak awal; pilih titik GLD di area tidak terklasifikasi/risiko rendah, dikonfirmasi tertulis HSE"],
    ["Cilacap: MoC disusun setelah survey, menambah waktu sebelum izin", "Mulai MoC, TRA/JSA paralel dengan rencana instalasi"],
    ["Cilacap: jumlah perangkat berbeda antar dokumen", "Kunci jumlah & nomor titik di notulen rapat"],
    ["Balongan: kandidat lokasi bersuhu ±200 °C", "Konfirmasi suhu sekitar titik saat survey"],
    ["Balongan: 220 VAC ke area proses → perlu box Ex d berisi PSU", "Utamakan PSU 24 VDC di panel/ruang safe area"],
    ["Balongan: PC server dari IT RU belum tersedia", "Mulai pengadaan PC segera setelah rapat ini"],
    ["Balongan: jenis kabel belum final → ukuran gland belum terkunci", "Sepakati kabel 24 VDC & gland M20×1,5 di rencana instalasi"],
    ["Balongan: jarak CH→Gateway ±90 m, batas aman RSSI −90 dBm", "Uji sinyal LoRa di lokasi sebelum titik dikunci"],
  ], { x: M, y: 1.6, w: 12.1, colW: [6.0, 6.1], size: 11.5, boldFirst: false, rowH: 0.52 });
  s.addNotes("Bagian ini inti dari permintaan 'agar pekerjaan bisa cepat selesai': hampir semua penundaan di dua RU sebelumnya berasal dari data/keputusan yang datang terlambat, bukan dari perangkat.");
})();

// ================================================================ 5 · lapangan, gas, sertifikasi
(function lapangan() {
  const s = slideLight();
  heading(s, "5 · Kebutuhan lapangan", "Data yang dibutuhkan dari tim teknis & HSE RU III");
  const items = [
    ["Klasifikasi area", "Gambar HAC area kandidat"],
    ["Lokasi & gas target", "Area/unit, sumber potensi bocor, jenis gas"],
    ["Titik perangkat", "Plot plan untuk GLD-01…04, CH-01…03, Gateway, rute kabel"],
    ["Catu daya", "Panel 220 VAC safe area untuk PSU 24 VDC & 5 VDC; MCB cadangan"],
    ["Mounting", "Struktur existing (pipa 2\") atau tiang baru"],
    ["Ruang Gateway & PC", "Ruang control/shelter + jalur antena ke atap"],
    ["Perizinan", "Prosedur MoC, TRA/JSA, izin kerja, pelaksana fisik"],
    ["Gas chamber", "Ruang di kantor kilang (non-proses) untuk dataset on-site"],
  ];
  items.forEach((it, i) => {
    const col = i % 4, row = Math.floor(i / 4);
    const x = M + col * 3.05, y = 1.65 + row * 2.45, w = 2.9;
    card(s, x, y, w, 2.25, SURF);
    badge(s, x + 0.2, y + 0.2, i + 1, 0.42, PERTAMINA);
    s.addText(it[0], { x: x + 0.2, y: y + 0.75, w: w - 0.4, h: 0.4, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 14, bold: true, color: CHAR });
    s.addText(it[1], { x: x + 0.2, y: y + 1.15, w: w - 0.4, h: 1.0, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, color: CHAR_SOFT, valign: "top" });
  });
  footnote(s, "Idealnya dikirim sebelum site survey, agar survey cukup satu hari dan rencana instalasi bisa langsung disusun.", 6.7);
  s.addNotes("Daftar L-1 s/d L-8 di Bahan Diskusi Teknis.");
})();

(function chamber() {
  const s = slideLight();
  heading(s, "5 · Gas target", "Gas disesuaikan dengan RU III — dataset diambil di lokasi");
  s.addImage({ path: ASSET("chamber_3d/chamber_3d_render.png"), x: M, y: 1.65, w: 3.9, h: 3.9 * 540 / 570 });
  s.addText("Desain 3D gas test chamber portable: tabung gas, regulator, chamber transparan dengan unit GLD, kipas sirkulasi, dan kotak kontrol.", { x: M, y: 1.65 + 3.9 * 540 / 570 + 0.06, w: 3.9, h: 0.6, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 10, italic: true, color: MUTED });
  const steps = [
    ["Chamber dibawa ke kilang", "Ditempatkan di kantor kilang (bukan area proses)."],
    ["Pengambilan dataset", "Sampel gas sesuai kebutuhan RU III dialirkan ke GLD di chamber."],
    ["Training & inference", "Model dilatih dan diuji dengan dataset lokasi."],
    ["Model ke GLD", "Model dimasukkan ke firmware unit di tempat."],
    ["Verifikasi", "Uji respons sebelum unit dipasang di titik."],
  ];
  steps.forEach((st, i) => {
    const y = 1.65 + i * 0.86;
    badge(s, 4.85, y, i + 1, 0.44);
    s.addText(st[0], { x: 5.45, y: y - 0.04, w: 7.2, h: 0.32, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13.5, bold: true, color: CHAR });
    s.addText(st[1], { x: 5.45, y: y + 0.29, w: 7.2, h: 0.4, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, color: CHAR_SOFT });
  });
  card(s, 4.85, 6.0, 7.85, 0.8, HOLD_BG);
  s.addText("Pertanyaan untuk RU III: gas apa yang paling relevan di area kandidat? Dapatkah RU membantu menyediakan sampel gas? Sampel gas berbahaya tidak dapat dikirim lewat kurir umum.", { x: 5.05, y: 6.0, w: 7.5, h: 0.8, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11, bold: true, color: HOLD, valign: "middle" });
  s.addNotes("Pola standar semua RU: chamber dibawa ke lokasi sehingga tidak perlu mengirim sampel gas berbahaya.");
})();

(function sertifikasi() {
  const s = slideLight();
  heading(s, "5 · Sertifikasi & penempatan", "Status sertifikasi Ex GLD dan penentuan lokasi");
  card(s, M, 1.65, 5.9, 3.7, SURF);
  cardTitle(s, M + 0.3, 1.85, 5.3, "Sertifikasi GLD (lingkup LGU)");
  bullets(s, M + 0.3, 2.3, 5.3, 3.0, [
    "Target ATEX/IECEx: II 2G Ex db IIC T4 Gb (Zona 1).",
    "Berkas dan sampel sudah di agen sertifikasi; menunggu hasil.",
    "EMC & RF di Telkom Test House; IP sedang diurus.",
    "Sertifikat Ex belum terbit.",
  ], 14);
  card(s, 6.75, 1.65, 5.95, 3.7, PERTAMINA_BG);
  cardTitle(s, 7.05, 1.85, 5.4, "Lokasi pemasangan (kewenangan RU III)", PERTAMINA);
  bullets(s, 7.05, 2.3, 5.4, 3.0, [
    "Titik & klasifikasi area ditetapkan RU III berdasarkan HAC dan kebijakan HSE.",
    "LGU memberi masukan: jangkauan LoRa, tinggi sensor per gas, daya, mounting.",
    "Cluster Head, Gateway, PC di area aman / unclassified.",
  ], 14);
  card(s, M, 5.55, 12.1, 0.75, WARN_BG);
  s.addText("Agar field test bisa segera dimulai: pilih titik GLD di area tidak terklasifikasi/risiko rendah (seperti RU VI Balongan). Titik di area terklasifikasi menunggu sertifikat Ex (seperti RU IV Cilacap).", { x: M + 0.25, y: 5.55, w: 11.6, h: 0.75, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 12, bold: true, color: WARN, valign: "middle" });
  s.addNotes("Keputusan lokasi adalah kewenangan RU III. Sampaikan dua pengalaman: Cilacap tertahan karena titik di Div. 2; Balongan memilih area bawah berisiko rendah sehingga bisa jalan lebih cepat.");
})();

// ================================================================ 6 · tahapan & konfirmasi
(function tahapan() {
  const s = slideLight();
  heading(s, "6 · Tahapan", "Urutan kerja yang diusulkan untuk RU III Plaju");
  const steps = [
    ["Diskusi teknis", "Rapat ini; kunci jumlah & PIC", "RU III + LGU"],
    ["Data & jawaban IT", "HAC, plot plan, jawaban IT", "RU III · ≤1 minggu"],
    ["Site survey", "1 hari + uji sinyal LoRa", "RU III + LGU"],
    ["Rencana instalasi", "Cable schedule, BoQ, diagram", "LGU · ≤1 minggu"],
    ["MoC & persiapan", "Izin, material, PC server — paralel", "RU III"],
    ["Pemasangan fisik", "Pelaksana RU, supervisi LGU", "RU III + LGU"],
    ["Dataset & commissioning", "Chamber, model, energize", "LGU · ±1 minggu"],
    ["SAT & field test", "Berita acara, monitoring", "RU III + LGU"],
  ];
  const n = steps.length, gap = 0.1, w = (12.1 - gap * (n - 1)) / n;
  s.addShape(pres.ShapeType.line, { x: M + 0.2, y: 2.12, w: 11.7, h: 0, line: { color: LINE, width: 2 } });
  steps.forEach((st, i) => {
    const x = M + i * (w + gap);
    badge(s, x + w / 2 - 0.25, 1.87, i + 1, 0.5, i === 0 ? OK : BLUE);
    card(s, x, 2.6, w, 2.6, i === 0 ? OK_BG : SURF);
    s.addText(st[0], { x: x + 0.1, y: 2.72, w: w - 0.2, h: 0.75, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 12, bold: true, color: CHAR, valign: "top" });
    s.addText(st[1], { x: x + 0.1, y: 3.5, w: w - 0.2, h: 1.0, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11.5, color: CHAR_SOFT, valign: "top" });
    s.addText(st[2], { x: x + 0.1, y: 4.65, w: w - 0.2, h: 0.45, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11, bold: true, color: BLUE, valign: "top" });
  });
  card(s, M, 5.5, 12.1, 0.95, PERTAMINA_BG);
  s.addText("Perangkat, aplikasi server, dan gas chamber dari LGU sudah siap. Waktu penyelesaian terutama ditentukan oleh langkah 2 dan 5 (data, izin, PC server) — keduanya dapat berjalan paralel.", { x: M + 0.25, y: 5.5, w: 11.6, h: 0.95, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 12, color: PERTAMINA, bold: true, valign: "middle" });
  footnote(s, "Durasi adalah usulan untuk mempercepat pekerjaan, bukan jadwal yang sudah disepakati.", 6.6);
  s.addNotes("Tidak menjanjikan tanggal instalasi; target hari ini adalah tanggal site survey dan tenggat jawaban IT.");
})();

(function konfirmasi() {
  const s = slideDark();
  s.addText("KEPUTUSAN YANG DIHARAPKAN HARI INI", { x: M, y: 0.46, w: 11, h: 0.26, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11, bold: true, charSpacing: 1.6, color: "9FB4E6" });
  s.addText("Untuk memulai persiapan RU III Plaju", { x: M, y: 0.74, w: 12, h: 0.66, isTextBox: true, margin: 0, fontFace: SERIF, fontSize: 27, bold: true, color: WHITE });
  const qs = [
    "PIC RU III: IT, HSE, elektrikal/instrumen, operasi",
    "Pembagian peran: setuju pola RU IV Cilacap?",
    "PC server: penyedia & perkiraan waktu tersedia",
    "Router LGU & titik LAN/IP statis: disetujui IT?",
    "Tanggal site survey & syarat masuk site",
    "Area kandidat, gambar HAC, gas target",
    "Jumlah perangkat: 4 GLD, 3 CH, 1 GW",
    "Prosedur MoC & izin kerja, pelaksana fisik",
    "Tenggat jawaban tertulis IT-1…IT-12",
    "Ruang gas chamber di kantor kilang",
  ];
  qs.forEach((q, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = M + col * 6.15, y = 1.75 + row * 0.98;
    badge(s, x, y, i + 1, 0.46, i < 4 ? "1ABB9C" : BLUE);
    s.addText(q, { x: x + 0.62, y: y - 0.06, w: 5.35, h: 0.6, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 13.5, bold: true, color: WHITE, valign: "middle" });
  });
  s.addText("Hijau = mohon disepakati di rapat ini.", { x: M, y: 6.8, w: 11, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 10.5, italic: true, color: "8E9AB4" });
  s.addNotes("Catat jawaban sebagai notulen; butir yang belum terjawab diberi tenggat dan PIC.");
})();

(function penutup() {
  const s = slideLight();
  heading(s, "Penutup", "Terima kasih");
  card(s, M, 1.75, 12.1, 2.9, SURF);
  cardTitle(s, M + 0.35, 1.95, 11, "Tindak lanjut setelah rapat");
  bullets(s, M + 0.35, 2.4, 11.4, 2.2, [
    "RU III: PIC, jawaban IT, gambar HAC/plot plan, tanggal site survey.",
    "IT RU III: mulai pengadaan PC server; siapkan titik LAN, IP statis, aturan firewall.",
    "LGU: menyiapkan tim survey; menyusun rencana instalasi segera setelah survey.",
  ], 13.5, CHAR);
  s.addText("PT LAPI Ganesha Utama & Lab IoT / Fisika ITB — Jl. Dederuk No. 30, Bandung", { x: M, y: 5.0, w: 11, h: 0.3, isTextBox: true, margin: 0, fontFace: FONT, fontSize: 11, color: MUTED });
  s.addNotes("Tutup dengan merangkum PIC, tanggal survey, dan tenggat jawaban IT.");
})();

pres.writeFile({ fileName: OUT }).then(() => console.log("written", OUT));
