# Tugas Jensen Ciardi Liyanto (19626032): ui_components

**Peran:** Frontend & desain visual, deskripsi UI, pengenalan pola

**File milikmu:** `modules/ui_components.py`, `dev_jensen/demo_ui.py`

## Aturan bersama (sama di kelima file tugas, jangan diubah sendiri)

### Struktur folder

```text
sinyalkos-project/
├── app.py                      # Geosefin
├── requirements.txt            # Geosefin
├── data/data_sinyalkos.csv     # Raffi
├── modules/
│   ├── __init__.py             # file kosong
│   ├── data_loader.py          # Raffi
│   ├── filter_validator.py     # Rizali
│   ├── scoring_engine.py       # Alogo
│   └── ui_components.py        # Jensen
├── tests/
│   ├── __init__.py             # file kosong
│   └── test_<nama_modul>.py    # milik pembuat modulnya
├── dev_jensen/                 # alat uji Jensen
└── dev_geosefin/               # modul palsu untuk Geosefin
```

- Buat folder dan file `__init__.py` kosong sendiri kalau belum ada. Tidak perlu menunggu siapa pun.
- Hanya edit file milikmu.
- Semua nama file, fungsi, dan variabel memakai `snake_case`; konstanta memakai `UPPER_SNAKE_CASE`.
- Nama fungsi, parameter, kolom, dan key dictionary harus **persis** seperti di bawah.
- Jalankan semua perintah dari folder `sinyalkos-project/`. Di Mac/Linux, ganti `python` dengan `python3` bila perlu.
- Instalasi: `pip install streamlit pandas`
- Semua data dummy hanya untuk uji coba. **Jangan dipakai sebagai hasil survei di laporan.**

### 11 kolom data (urutan tetap)

| Kolom | Tipe | Keterangan |
|---|---|---|
| `daerah` | teks | wilayah kos |
| `lantai` | teks | lantai & posisi kamar |
| `preferensi` | teks | `Menggunakan SIM` / `WiFi` |
| `provider` | teks | operator seluler |
| `frekuensi_wifi` | teks | intensitas pakai WiFi |
| `skor_lancar` | int 1–5 | kelancaran sinyal |
| `waktu_gangguan` | teks | pilihan ganda, dipisah koma |
| `skor_stabil` | int 1–5 | kestabilan jam sibuk |
| `alasan_wifi` | teks | boleh kosong |
| `biaya_ekstra` | angka ≥ 0 | Rupiah per bulan |
| `cerita_biaya` | teks | boleh kosong |

### Pilihan jawaban di survei asli

| Kolom | Nilai |
|---|---|
| `lantai` | `Lantai 1 Lorong Dalam / Terhalang Bangunan Lain`, `Lantai 1 Dekat Jendela / Menghadap Area Terbuka`, `Lantai 2`, `Lantai 3`, `Lantai-Lantai Selanjutnya` |
| `preferensi` | `Menggunakan SIM`, `Menggunakan WiFi` |
| `provider` | `Telkomsel / by.U`, `Indosat (IM3 / Tri)`, `XL / Axis`, `Smartfren` |

Nama lain di data dummy (`Ciseke`, `Lantai Atas`, `WiFi`, dan sebagainya) hanya untuk tes.

### Fungsi antar-modul

| Fungsi | Mengembalikan |
|---|---|
| `load_and_clean_data(filepath)` | DataFrame 11 kolom |
| `parse_likert_columns(df)` | DataFrame, skor sudah integer |
| `validate_dataset(df)` | `(bool, list[str])` |
| `get_filter_options(df)` | `{"daerah": list, "lantai": list}` |
| `filter_kamar(df, daerah, lantai)` | `(DataFrame, is_low_sample)` |
| `compute_individual_scores(df)` | DataFrame + kolom `skor_mahasiswa` |
| `classify_zone_status(mean_score)` | `{"status", "label", "warna"}` |
| `rank_providers(subset_df)` | DataFrame `provider, rata_skor, rata_biaya, jumlah_responden` |
| `analyze_peak_hours(subset_df)` | Series: index = jam, nilai = frekuensi |
| `calculate_hidden_cost(subset_df, durasi_bulan, selisih_sewa_atas)` | `{"rata_biaya_bulanan", "total_kerugian_kuota", "total_selisih_sewa", "selisih", "rekomendasi"}` |
| `render_sidebar_filters(options)` | `(daerah, lantai, durasi_bulan, selisih_sewa_atas)` |
| `render_status_cards(mean_score, zone_info, cost_info, sample_count)` | tidak ada |
| `render_provider_ranking(ranking_df)` | tidak ada |
| `render_peak_hours_and_notes(peak_series, subset_df)` | tidak ada |

Nilai `zone_info`:

| status | label | warna | rentang (setelah `round(skor, 2)`) |
|---|---|---|---|
| `Merah` | `Blind-Spot` | `red` | ≤ 2.33 |
| `Kuning` | `Cukup` | `yellow` | > 2.33 dan ≤ 3.67 |
| `Hijau` | `Lancar` | `green` | > 3.67 |
| `Tidak Ada Data` | `-` | `gray` | skor `NaN` |

`rekomendasi` bernilai `"pindah_atas"` jika `total_kerugian_kuota > total_selisih_sewa`, selain itu `"tetap"`. `selisih_sewa_atas` adalah selisih sewa **per bulan**.

> Pembulatan 2 desimal sebelum klasifikasi menutup celah di blueprint: rata-rata 7/3 = 2.333… tidak masuk `≤ 2.33` maupun `≥ 2.34`.

## Tugas kamu

Modul ini hanya **menampilkan** data. Jangan menghitung skor dan jangan membaca CSV. Jangan panggil `st.set_page_config` di dalam modul (itu tugas `app.py` dan demo). Semua input sudah disediakan oleh demo.

### Fungsi bantu: `format_rupiah(nilai) -> str`
`150000` → `"Rp150.000"`. Contoh: `f"Rp{nilai:,.0f}".replace(",", ".")`

### 1. `render_sidebar_filters(options) -> (daerah, lantai, durasi_bulan, selisih_sewa_atas)`
Semua widget di `st.sidebar`:
- `selectbox` "Daerah Kos" dari `options["daerah"]`.
- `selectbox` "Lantai & Posisi Kamar" dari `options["lantai"]`.
- `slider` "Durasi Sewa (bulan)": 1–12, default 6.
- `number_input` "Selisih Harga Sewa Lantai Atas vs Bawah per bulan (Rp)": minimum 0, default 100000, step 50000. Pakai tipe `int` untuk semua argumen angkanya.

### 2. `render_status_cards(mean_score, zone_info, cost_info, sample_count)`
1. Jika `sample_count == 0`: tampilkan `st.info("Belum ada data untuk kombinasi ini.")` lalu `return`.
2. `st.columns(3)`:
   - Kartu 1: label, rata-rata skor (2 desimal), jumlah responden. Pakai `st.error` (Merah), `st.warning` (Kuning), `st.success` (Hijau).
   - Kartu 2: `st.metric` biaya ekstra per bulan (`rata_biaya_bulanan`).
   - Kartu 3: `st.metric` total kerugian selama sewa (`total_kerugian_kuota`), lalu `st.caption` berisi total selisih sewa dan saran: `pindah_atas` → "Kamar lantai atas lebih hemat", `tetap` → "Pindah ke atas belum lebih hemat".
3. Selain warna, selalu tulis teks statusnya agar terbaca oleh pengguna buta warna.

Peringatan sampel sedikit **tidak** dibuat di sini (tugas `app.py`).

### 3. `render_provider_ranking(ranking_df)`
1. Jika kosong, `st.info` lalu `return`.
2. Tabel dengan judul kolom ramah (Operator, Skor, Biaya Ekstra, Responden). Ubah pada salinan, bukan data asli.
3. `st.bar_chart` dari `ranking_df.set_index("provider")["rata_skor"]`.

### 4. `render_peak_hours_and_notes(peak_series, subset_df)`
1. Jam rawan: jika ada data, `st.bar_chart(peak_series)` dan sebutkan jam teratas; jika kosong, `st.info`.
2. Catatan penghuni: gabungkan isi `cerita_biaya` dan `alasan_wifi` yang tidak kosong, tampilkan sebagai daftar atau kutipan.
3. Teks ini ketikan pengguna: tampilkan dengan `st.text`, dan jangan pakai `unsafe_allow_html=True`.
4. Jika tidak ada catatan, tampilkan keterangannya.

## Data dummy dan tes

Salin isi berikut ke file dengan nama yang tertera.

**File: `dev_jensen/demo_ui.py`**

```python
import os
import sys

import pandas as pd
import streamlit as st

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from modules.ui_components import (render_sidebar_filters, render_status_cards,
                                   render_provider_ranking, render_peak_hours_and_notes)

# SEMUA DATA DI BAWAH INI DUMMY
OPSI = {"daerah": ["Ciseke", "Sayang"],
        "lantai": ["Lantai 1 Dekat Jendela",
                   "Lantai 1 Lorong Dalam / Terhalang Bangunan Lain", "Lantai Atas"]}

SKENARIO = {
    "Merah": (2.0, {"status": "Merah", "label": "Blind-Spot", "warna": "red"}),
    "Kuning": (3.0, {"status": "Kuning", "label": "Cukup", "warna": "yellow"}),
    "Hijau": (4.25, {"status": "Hijau", "label": "Lancar", "warna": "green"}),
    "Kosong": (float("nan"), {"status": "Tidak Ada Data", "label": "-", "warna": "gray"}),
}

st.set_page_config(page_title="Demo UI SinyalKos", layout="wide")

daerah, lantai, durasi, selisih = render_sidebar_filters(OPSI)
st.write("Nilai kembalian sidebar:", (daerah, lantai, durasi, selisih))

pilih = st.radio("Skenario uji", list(SKENARIO), horizontal=True)
skor, zona = SKENARIO[pilih]
kosong = pilih == "Kosong"

rata = 0.0 if kosong else 150000.0
total_kuota = rata * durasi
total_sewa = float(selisih * durasi)
biaya = {"rata_biaya_bulanan": rata, "total_kerugian_kuota": total_kuota,
         "total_selisih_sewa": total_sewa, "selisih": total_kuota - total_sewa,
         "rekomendasi": "pindah_atas" if total_kuota > total_sewa else "tetap"}

ranking = pd.DataFrame({"provider": ["Telkomsel / by.U", "Indosat"], "rata_skor": [2.25, 1.5],
                        "rata_biaya": [125000, 200000], "jumlah_responden": [2, 1]})
jam = pd.Series({"Malam (18.00 – 24.00)": 3, "Sore (15.00 – 18.00)": 1})
catatan = pd.DataFrame({
    "cerita_biaya": ["Beli paket tethering mingguan", "Sering ke kafe untuk kuliah daring", ""],
    "alasan_wifi": ["WiFi tidak tembus ke kamar", "WiFi sering putus", ""]})

if kosong:
    ranking, jam, catatan = ranking.iloc[0:0], jam.iloc[0:0], catatan.iloc[0:0]

render_status_cards(skor, zona, biaya, 0 if kosong else 3)
render_provider_ranking(ranking)
render_peak_hours_and_notes(jam, catatan)
```

## Cara menjalankan tes

```bash
streamlit run dev_jensen/demo_ui.py
```

Browser akan membuka demo. Periksa:

| Skenario | Yang harus terlihat |
|---|---|
| Merah | Kotak merah "Blind-Spot", skor 2.00, 3 responden |
| Kuning | Kotak kuning "Cukup", skor 3.00 |
| Hijau | Kotak hijau "Lancar", skor 4.25 |
| Kosong | Pesan info di semua bagian, tanpa traceback |

Dengan default (6 bulan, Rp100.000): biaya bulanan Rp150.000, total Rp900.000, selisih sewa Rp600.000, lantai atas lebih hemat. Ubah selisih ke 150.000 atau lebih: saran harus berganti.

## Selesai jika

- [ ] Keempat skenario sesuai tabel.
- [ ] Slider dan input mengubah nilai kembalian sidebar.
- [ ] Tampilan dicek pada jendela sempit.

## Bagian laporan

- Deskripsi Antarmuka: wireframe, palet warna indikator, tangkapan layar tiap halaman (ambil versi akhir setelah integrasi).
- Analisis Pengenalan Pola: lorong dalam vs dekat jendela, Lantai 2, Lantai 3, dan lantai selanjutnya, jam sibuk malam, hubungan skor rendah dan biaya tambahan. **Tulis kesimpulannya hanya dari data survei asli**; kalau datanya tidak menunjukkan pola itu, laporkan apa adanya. Kerangka tulisan bisa disiapkan sekarang.
