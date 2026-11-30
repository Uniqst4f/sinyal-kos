# Tugas Geosefin Rosario P.O.M.S (19626212): app

**Peran:** Integrator, dekomposisi persoalan, laporan utama

**File milikmu:** `app.py`, `requirements.txt`, `tests/test_app.py`, `dev_geosefin/` (`__init__.py` kosong, `stubs.py`, `run_with_stubs.py`)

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

Kamu tidak perlu menunggu 4 modul lain. `stubs.py` menyediakan modul palsu dengan nama yang sama. Tulis `app.py` seolah modul asli sudah ada, misalnya `from modules.data_loader import load_and_clean_data, parse_likert_columns`. Saat modul asli selesai, `app.py` tidak perlu diubah.

### `requirements.txt`
```text
streamlit
pandas
```

### Struktur `app.py`
- `DATA_PATH = os.environ.get("SINYALKOS_DATA", "data/data_sinyalkos.csv")`
- Semua tampilan berada di dalam `main()`, ditutup dengan `if __name__ == "__main__": main()` agar tes bisa meng-import fungsi tanpa menjalankan UI.

### 1. `main()`
1. `st.set_page_config(page_title="SinyalKos", layout="wide")`, judul.
2. Jika file data tidak ada: `st.error` lalu `st.stop()`.
3. `df = parse_likert_columns(load_and_clean_data(DATA_PATH))`.
4. `ok, pesan = validate_dataset(df)`. Jika tidak `ok`, tampilkan pesan dalam `st.expander`. Jika ada kolom wajib hilang, `st.stop()`.
5. Buang baris anomali sebelum dihitung (file CSV tidak diubah):
```python
lancar = pd.to_numeric(df["skor_lancar"], errors="coerce")
stabil = pd.to_numeric(df["skor_stabil"], errors="coerce")
biaya = pd.to_numeric(df["biaya_ekstra"], errors="coerce")
valid = lancar.between(1, 5).fillna(False) & stabil.between(1, 5).fillna(False) & (biaya >= 0).fillna(False)
df = df[valid.astype(bool)].astype({"skor_lancar": int, "skor_stabil": int})
```
6. Jika `df` kosong, beri info dan jangan tampilkan analisis (tab tambah laporan tetap harus bisa dipakai).
7. `df = compute_individual_scores(df)`.
8. `daerah, lantai, durasi, selisih = render_sidebar_filters(get_filter_options(df))`.
9. Buat 3 tab: "Analisis Kamar", "Tambah Laporan Kamar Baru", "Rekap Statistik Keseluruhan".

**Tab Analisis**, berurutan:
```python
subset, is_low_sample = filter_kamar(df, daerah, lantai)
mean_score = subset["skor_mahasiswa"].mean()      # NaN jika kosong
zone = classify_zone_status(mean_score)
cost = calculate_hidden_cost(subset, durasi, selisih)
```
Jika `is_low_sample`, tampilkan `st.warning` bahwa responden kurang dari 3. Lalu panggil `render_status_cards(mean_score, zone, cost, len(subset))`, `render_provider_ranking(rank_providers(subset))`, dan `render_peak_hours_and_notes(analyze_peak_hours(subset), subset)`.

### 2. `save_new_report(row: dict, filepath: str) -> None`
1. Susun satu baris dengan 11 kolom standar berurutan (definisikan listnya di `app.py`).
2. Tambahkan ke akhir CSV dengan `to_csv(..., index=False)`; tulis header hanya jika file belum ada atau kosong.
3. Jika file lama tidak diakhiri baris baru, tambahkan `\n` dulu agar baris tidak menempel.
4. Gunakan `encoding="utf-8"` dan buka file dengan `newline=""`.

### 3. Form tambah laporan
- Pakai `st.form(..., clear_on_submit=True)`.
- `selectbox` untuk daerah, lantai, preferensi, provider, frekuensi WiFi; `slider` 1–5 untuk kedua skor; `multiselect` jam gangguan; `number_input` biaya (min 0); `text_input` / `text_area` untuk dua teks.
- Pilihan lantai, preferensi, dan provider: pakai tabel "Pilihan jawaban di survei asli". Daerah, frekuensi WiFi, dan jam gangguan: salin persis dari Google Forms.
- Gabungkan jam dengan `", ".join(jam)`.
- Setelah simpan: tampilkan `st.success` dan `st.rerun()` bila ingin data langsung muncul (simpan pesan sukses di `st.session_state` agar tidak hilang).
- Jika memakai `@st.cache_data`, panggil `st.cache_data.clear()` setelah menyimpan.
- Jika di-deploy ke hosting, file lokal bisa hilang saat server restart. Untuk demo lokal aman.

### 4. `build_recap_table(df) -> pd.DataFrame`
Input sudah punya `skor_mahasiswa`. Per `daerah` (urut abjad):

| Kolom output | Rumus |
|---|---|
| `daerah` | |
| `jumlah_responden` | jumlah baris |
| `mean_skor` | rata-rata `skor_mahasiswa` |
| `std_dev` | standar deviasi sampel (`std`, ddof=1); `0` jika hanya 1 responden |
| `tcr_persen` | `mean_skor / 5 * 100` |

Bulatkan ke 2 desimal. Tampilkan di tab rekap dengan `st.dataframe`.

### 5. Integrasi (setelah modul lain selesai)
1. `python -m tests.test_data_loader`, lalu `test_filter_validator`, `test_scoring_engine`, `test_app`.
2. `streamlit run app.py` (tanpa stub).
3. Uji: kombinasi dengan data banyak, < 3 responden, tanpa data, tambah laporan baru, dan CSV berisi baris anomali (pakai salinan data).

Selama masih memakai stub, hasil analisis yang tampil adalah angka tetap (selalu Merah), dan itu normal. Jangan commit `dev_geosefin/data_dummy.csv`.

## Data dummy dan tes

Salin isi berikut ke file dengan nama yang tertera.

**File: `dev_geosefin/stubs.py`**

```python
"""Modul PALSU untuk Geosefin. Nilai kembaliannya tetap, bukan perhitungan asli."""
import sys
import types

import pandas as pd
import streamlit as st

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


def load_and_clean_data(filepath):
    return pd.read_csv(filepath).fillna({"alasan_wifi": "", "cerita_biaya": "",
                                         "waktu_gangguan": ""})


def parse_likert_columns(df):
    return df.copy()


def validate_dataset(df):
    return True, []


def get_filter_options(df):
    return {"daerah": sorted(df["daerah"].unique()), "lantai": sorted(df["lantai"].unique())}


def filter_kamar(df, daerah, lantai):
    sub = df[(df["daerah"] == daerah) & (df["lantai"] == lantai)]
    return sub, len(sub) < 3


def compute_individual_scores(df):
    return df.assign(skor_mahasiswa=(df["skor_lancar"] + df["skor_stabil"]) / 2)


def classify_zone_status(mean_score):
    return {"status": "Merah", "label": "Blind-Spot", "warna": "red"}


def rank_providers(subset_df):
    return pd.DataFrame({"provider": ["Telkomsel / by.U"], "rata_skor": [2.25],
                         "rata_biaya": [125000], "jumlah_responden": [2]})


def analyze_peak_hours(subset_df):
    return pd.Series({"Malam (18.00 – 24.00)": 3})


def calculate_hidden_cost(subset_df, durasi_bulan, selisih_sewa_atas):
    return {"rata_biaya_bulanan": 150000.0, "total_kerugian_kuota": 900000.0,
            "total_selisih_sewa": 600000.0, "selisih": 300000.0,
            "rekomendasi": "pindah_atas"}


def render_sidebar_filters(options):
    return (st.sidebar.selectbox("Daerah Kos", options["daerah"]),
            st.sidebar.selectbox("Lantai & Posisi Kamar", options["lantai"]), 6, 100000)


def render_status_cards(mean_score, zone_info, cost_info, sample_count):
    st.write("[STUB] kartu status", mean_score, zone_info, cost_info, sample_count)


def render_provider_ranking(ranking_df):
    st.write("[STUB] ranking", ranking_df)


def render_peak_hours_and_notes(peak_series, subset_df):
    st.write("[STUB] jam rawan", peak_series, subset_df)


def pasang_stub():
    """Daftarkan modul palsu dengan nama modules.* sebelum app.py di-import."""
    daftar = {
        "data_loader": [load_and_clean_data, parse_likert_columns],
        "filter_validator": [validate_dataset, get_filter_options, filter_kamar],
        "scoring_engine": [compute_individual_scores, classify_zone_status, rank_providers,
                           analyze_peak_hours, calculate_hidden_cost],
        "ui_components": [render_sidebar_filters, render_status_cards,
                          render_provider_ranking, render_peak_hours_and_notes],
    }
    paket = types.ModuleType("modules")
    paket.__path__ = []
    sys.modules["modules"] = paket
    for nama, fungsi in daftar.items():
        modul = types.ModuleType(f"modules.{nama}")
        for f in fungsi:
            setattr(modul, f.__name__, f)
        sys.modules[f"modules.{nama}"] = modul
        setattr(paket, nama, modul)


def tulis_csv_dummy(path):
    pd.DataFrame(DATA, columns=KOLOM).to_csv(path, index=False)
```

**File: `dev_geosefin/run_with_stubs.py`**

```python
import os
import runpy
import sys

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, AKAR)

from dev_geosefin.stubs import pasang_stub, tulis_csv_dummy

pasang_stub()
path_dummy = os.path.join(AKAR, "dev_geosefin", "data_dummy.csv")
if not os.path.exists(path_dummy):
    tulis_csv_dummy(path_dummy)
os.environ["SINYALKOS_DATA"] = path_dummy
runpy.run_path(os.path.join(AKAR, "app.py"), run_name="__main__")
```

**File: `tests/test_app.py`**

```python
import os
import tempfile

import pandas as pd
from dev_geosefin.stubs import pasang_stub, tulis_csv_dummy, compute_individual_scores, KOLOM

pasang_stub()
from app import save_new_report, build_recap_table  # noqa: E402


def main():
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "data.csv")
        tulis_csv_dummy(path)

        baru = {"daerah": "Sayang", "lantai": "Lantai Atas", "preferensi": "WiFi",
                "provider": "XL", "frekuensi_wifi": "Sering", "skor_lancar": 4,
                "waktu_gangguan": "Sore (15.00 – 18.00), Malam (18.00 – 24.00)",
                "skor_stabil": 5, "alasan_wifi": "", "biaya_ekstra": 0,
                "cerita_biaya": 'Ada koma, dan "tanda kutip"'}
        save_new_report(baru, path)
        df = pd.read_csv(path)
        assert len(df) == 9 and list(df.columns) == KOLOM
        assert df.iloc[-1]["cerita_biaya"] == baru["cerita_biaya"]
        assert df.iloc[-1]["waktu_gangguan"] == baru["waktu_gangguan"]

        # File belum ada: harus dibuat beserta header
        path_baru = os.path.join(folder, "baru.csv")
        save_new_report(baru, path_baru)
        assert list(pd.read_csv(path_baru).columns) == KOLOM

        # File tanpa baris kosong di akhir: baris baru tidak boleh menempel
        with open(path, encoding="utf-8") as f:
            isi = f.read().rstrip("\r\n")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(isi)
        save_new_report(baru, path)
        assert len(pd.read_csv(path)) == 10

    tulis = pd.DataFrame({"daerah": ["Ciseke", "Ciseke", "Sayang"],
                          "skor_lancar": [2, 4, 3], "skor_stabil": [2, 4, 3]})
    rekap = build_recap_table(compute_individual_scores(tulis))
    assert list(rekap.columns) == ["daerah", "jumlah_responden", "mean_skor",
                                   "std_dev", "tcr_persen"]
    assert rekap["daerah"].tolist() == ["Ciseke", "Sayang"]
    assert rekap["jumlah_responden"].tolist() == [2, 1]
    assert rekap["mean_skor"].tolist() == [3.0, 3.0]
    assert rekap["std_dev"].tolist() == [1.41, 0.0]
    assert rekap["tcr_persen"].tolist() == [60.0, 60.0]

    print("SEMUA TES app LULUS")


if __name__ == "__main__":
    main()
```

## Cara menjalankan tes

```bash
python -m tests.test_app
streamlit run dev_geosefin/run_with_stubs.py
```

Tes harus mencetak `SEMUA TES app LULUS`. Aplikasi dengan stub harus terbuka; coba kirim satu laporan lalu cek `dev_geosefin/data_dummy.csv` bertambah satu baris (hapus file itu untuk mengulang dari awal).

## Selesai jika

- [ ] Tes lulus.
- [ ] Aplikasi dengan stub jalan, ketiga tab berfungsi.
- [ ] Setelah integrasi, aplikasi dengan modul asli jalan di semua skenario.

## Bagian laporan

- Dekomposisi Persoalan: akuisisi data, validasi, pemodelan skor, simulasi biaya, visualisasi.
- Kompilasi laporan utama, Kesimpulan & Saran, *Lesson Learned*.
