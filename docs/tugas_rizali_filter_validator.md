# Tugas Rizali Hadi Zam Zami (19626122): filter_validator

**Peran:** Pencarian & filter, batasan masalah, validasi dataset

**File milikmu:** `modules/filter_validator.py`, `tests/test_filter_validator.py`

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

Input kamu adalah DataFrame yang **sudah** dibersihkan (11 kolom, skor angka). Kamu tidak perlu kode Raffi karena data dummy sudah berbentuk bersih.

### Konstanta
- `REQUIRED_COLUMNS`: list 11 nama kolom.
- `MIN_SAMPLE = 3`

### 1. `validate_dataset(df) -> tuple[bool, list[str]]`
1. Cek setiap kolom wajib. Untuk yang hilang, tambahkan pesan yang menyebut nama kolomnya. Lanjutkan tanpa error (cek nilai hanya untuk kolom yang ada).
2. `skor_lancar` dan `skor_stabil` harus angka 1–5. Kosong atau bukan angka dianggap anomali.
3. `biaya_ekstra` harus angka ≥ 0. Kosong atau bukan angka dianggap anomali.
4. Gunakan `pd.to_numeric(df[kolom], errors="coerce")`, lalu tandai yang `isna()` atau di luar rentang.
5. Buat satu pesan per masalah, berisi nomor baris CSV (`index + 2`, karena baris 1 adalah header) dan nama kolom. Contoh: `"Baris 2: skor_lancar tidak valid"`.
6. Kembalikan `(True, [])` jika bersih, selain itu `(False, daftar_pesan)`.
7. Jangan mengubah `df`.

### 2. `get_filter_options(df) -> dict`
Kembalikan `{"daerah": [...], "lantai": [...]}` berisi nilai unik, terurut abjad, tanpa `NaN` atau teks kosong.

### 3. `filter_kamar(df, daerah, lantai) -> tuple[pd.DataFrame, bool]`
1. Ambil baris yang `daerah` **dan** `lantai`-nya sama persis.
2. `is_low_sample = len(hasil) < MIN_SAMPLE`.
3. Jika tidak ada yang cocok, kembalikan DataFrame kosong dengan kolom lengkap dan `True`.

## Data dummy dan tes

Salin isi berikut ke file dengan nama yang tertera.

**File: `tests/test_filter_validator.py`**

```python
import pandas as pd
from modules.filter_validator import validate_dataset, get_filter_options, filter_kamar

KOLOM = [
    "daerah", "lantai", "preferensi", "provider",
    "frekuensi_wifi", "skor_lancar", "waktu_gangguan", "skor_stabil",
    "alasan_wifi", "biaya_ekstra", "cerita_biaya",
]

# DATA DUMMY, bukan hasil survei
DATA = [
    ["Ciseke", "Lantai 1 Lorong Dalam / Terhalang Bangunan Lain", "Menggunakan SIM", "Telkomsel / by.U", "Jarang", 2, "Sore (15.00 – 18.00), Malam (18.00 – 24.00)", 2, "WiFi tidak tembus ke kamar", 150000, "Beli paket tethering mingguan"],
    ["Ciseke", "Lantai 1 Lorong Dalam / Terhalang Bangunan Lain", "Menggunakan SIM", "Indosat", "Jarang", 1, "Malam (18.00 – 24.00)", 2, "WiFi sering putus", 200000, "Sering ke kafe untuk kuliah daring"],
    ["Ciseke", "Lantai 1 Lorong Dalam / Terhalang Bangunan Lain", "Menggunakan SIM", "Telkomsel / by.U", "Tidak Pernah", 3, "Malam (18.00 – 24.00)", 2, "", 100000, ""],
    ["Ciseke", "Lantai Atas", "WiFi", "Indosat", "Sering", 4, "Malam (18.00 – 24.00)", 4, "", 0, ""],
    ["Ciseke", "Lantai Atas", "Menggunakan SIM", "XL", "Jarang", 5, "", 4, "", 20000, ""],
    ["Sayang", "Lantai 1 Dekat Jendela", "Menggunakan SIM", "XL", "Jarang", 3, "Pagi (06.00 – 12.00), Malam (18.00 – 24.00)", 3, "WiFi lambat", 50000, ""],
    ["Sayang", "Lantai 1 Dekat Jendela", "WiFi", "Telkomsel / by.U", "Sering", 4, "Sore (15.00 – 18.00)", 3, "", 0, ""],
    ["Sayang", "Lantai 1 Dekat Jendela", "Menggunakan SIM", "Indosat", "Jarang", 2, "Malam (18.00 – 24.00)", 3, "", 100000, "Tambah kuota tiap akhir bulan"],
]

D1 = "Lantai 1 Lorong Dalam / Terhalang Bangunan Lain"


def main():
    df = pd.DataFrame(DATA, columns=KOLOM)

    ok, pesan = validate_dataset(df)
    assert ok is True and pesan == [], pesan

    ok, pesan = validate_dataset(df.drop(columns=["biaya_ekstra"]))
    assert ok is False and any("biaya_ekstra" in p for p in pesan), pesan

    for kolom, nilai in [("skor_lancar", 0), ("skor_lancar", 6), ("skor_stabil", None),
                         ("biaya_ekstra", -5000), ("biaya_ekstra", None),
                         ("biaya_ekstra", "banyak")]:
        rusak = df.astype(object)
        rusak.loc[0, kolom] = nilai
        ok, pesan = validate_dataset(rusak)
        assert ok is False, f"{kolom}={nilai} harus ditolak"
        assert any(kolom in p and "2" in p for p in pesan), f"Pesan harus sebut kolom & baris CSV 2: {pesan}"

    opsi = get_filter_options(df)
    assert opsi["daerah"] == ["Ciseke", "Sayang"]
    assert opsi["lantai"] == sorted(["Lantai 1 Dekat Jendela", D1, "Lantai Atas"])

    sub, sedikit = filter_kamar(df, "Ciseke", D1)
    assert len(sub) == 3 and sedikit is False
    sub, sedikit = filter_kamar(df, "Ciseke", "Lantai Atas")
    assert len(sub) == 2 and sedikit is True
    sub, sedikit = filter_kamar(df, "Sayang", "Lantai Atas")
    assert sub.empty and sedikit is True and list(sub.columns) == KOLOM

    print("SEMUA TES filter_validator LULUS")


if __name__ == "__main__":
    main()
```

## Cara menjalankan tes

```bash
python -m tests.test_filter_validator
```

Hasil yang benar: `SEMUA TES filter_validator LULUS`.

## Selesai jika

- [ ] Tes lulus.
- [ ] Setelah dataset asli tersedia, jalankan `validate_dataset` dan catat anomalinya (langkah ini tidak menghambat pengerjaan kode).

## Bagian laporan

- Batasan Masalah: 15 wilayah hunian Jatinangor, fokus posisi *Lantai 1 Lorong Dalam* vs *Dekat Jendela*, kriteria responden.
- Dokumentasi pembersihan dan validasi dataset (jumlah baris awal, anomali, tindakan, jumlah akhir).
