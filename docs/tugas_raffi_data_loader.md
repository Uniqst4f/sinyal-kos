# Tugas Raffi Taqwa (19626008): data_loader

**Peran:** Pengolahan data survei, kuesioner, latar belakang

**File milikmu:** `modules/data_loader.py`, `tests/test_data_loader.py`, `data/data_sinyalkos.csv`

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

### Konstanta
- `STANDARD_COLUMNS`: list 11 nama kolom sesuai urutan di atas.
- `COLUMN_MAP`: dictionary `{"pertanyaan Google Forms": "nama_kolom"}`. Isi dengan header dummy dari `CSV_MENTAH` di file tes **dan** header asli berikut:

```python
COLUMN_MAP = {
    'Kalau boleh tahu, saat ini kamu ngekos di daerah/nama kos mana?': 'daerah',
    'Di lantai berapa kamar kos kamu berada?': 'lantai',
    'Apakah anda lebih memilih menggunakan kartu SIM atau WIFI': 'preferensi',
    'Provider seluler (kartu SIM) utama apa yang kamu pakai di kos?': 'provider',
    'Seberapa sering kamu menggunakan WiFi kosan sehari-hari?': 'frekuensi_wifi',
    'Seberapa lancar sinyal seluler (4G/5G tanpa WiFi) di dalam kamar kos kamu?': 'skor_lancar',
    'Seberapa sering sinyal kartu SIM di kos terasa lambat/gangguan pada waktu-waktu berikut?': 'waktu_gangguan',
    'Seberapa sering sinyal WiFi atau internet di kos terasa lambat/gangguan pada waktu-waktu tersebut?': 'skor_stabil',
    'Kalau kamu menjawab "Jarang" atau "Tidak Pernah" menggunakan WiFi kos pada bagian sebelumnya, apa alasannya?': 'alasan_wifi',
    'Berapa estimasi biaya tambahan per bulan (dalam Rupiah) akibat sinyal buruk? Tulis angka saja tanpa titik atau Rp. Contohnya misalnya: 150000 atau 0 jika tidak ada': 'biaya_ekstra',
    'Ceritakan singkat alasan atau bentuk pengeluaran tambahannya': 'cerita_biaya',
}
```

### 1. `load_and_clean_data(filepath: str) -> pd.DataFrame`
1. Baca dengan `pd.read_csv(filepath)`.
2. Rapikan header (header asli punya spasi ganda dan baris baru): `df.columns = [" ".join(c.split()) for c in df.columns]`, lalu `rename(columns=COLUMN_MAP)`.
3. Ambil hanya 11 kolom standar, sesuai urutan (`Timestamp` otomatis terbuang). Jika ada kolom yang tidak ditemukan, `raise ValueError` yang menyebut nama kolomnya.
4. Isi `NaN` pada `alasan_wifi`, `cerita_biaya`, dan `waktu_gangguan` dengan `""`.
5. `biaya_ekstra`: bersihkan dengan fungsi di bawah, lalu `df["biaya_ekstra"] = bersihkan_biaya(df["biaya_ekstra"])`. Kosong, `-`, dan `Tidak ada` menjadi `0`; isian yang tidak jelas tetap `NaN` supaya ditangkap validator.

```python
def bersihkan_biaya(kolom):
    teks = kolom.astype("string").str.strip().str.lower().fillna("")
    teks = teks.replace({"": "0", "-": "0", "tidak ada": "0"})
    pola = r"^(?:rp\.?\s*)?(\d{1,3}(?:\.\d{3})+|\d+)(?:\.0)?$"
    angka = teks.str.extract(pola)[0].str.replace(".", "", regex=False)
    return pd.to_numeric(angka, errors="coerce").astype("float64")
```

### 2. `parse_likert_columns(df: pd.DataFrame) -> pd.DataFrame`
1. Bekerja pada salinan: `df.copy()`.
2. Untuk `skor_lancar` dan `skor_stabil`, ambil angka di awal teks: `.astype(str).str.extract(r"^\s*(\d+)")`.
3. Konversi dengan `pd.to_numeric(..., errors="coerce").astype("Int64")`. Tipe `Int64` bisa menampung nilai kosong.
4. Harus tetap benar jika isinya sudah angka (`2`).
5. Jangan membuang atau memperbaiki nilai di luar 1–5. Itu urusan validator.

### 3. Kuesioner dan dataset asli
- Simpan unduhan form sebagai `data/raw_gforms.csv` (tidak ikut ter-commit).
- Cek manual, jangan ditebak: biaya `Rp.30.000-Rp.50.0000` (rentang dan salah ketik) serta `100` (kemungkinan salah ketik). Catat keputusannya di laporan.
- Per 30 November 2026 ada 25 responden; targetnya minimal 30. Fokuskan ke daerah yang sudah ada agar tiap kombinasi daerah dan lantai punya ≥ 3 responden.
- Perbaiki bila form masih disebarkan: pertanyaan jam gangguan sebaiknya "Kapan sinyal paling sering lambat?". Pertanyaan sumber `skor_stabil` menanyakan "WiFi atau internet", bukan hanya seluler. Jika diubah, catat tanggalnya karena jawaban lama dan baru berbeda makna.
- Teks pilihan `waktu_gangguan` tidak boleh mengandung koma.
- Setelah unduh hasil ke `data/raw_gforms.csv`, buat dataset bersih:

```bash
python -c "from modules.data_loader import *; parse_likert_columns(load_and_clean_data('data/raw_gforms.csv')).to_csv('data/data_sinyalkos.csv', index=False)"
```

Perintah ini **menimpa** `data_sinyalkos.csv`. Setelah aplikasi menerima laporan baru dari web, jangan dijalankan lagi tanpa mencadangkan file.

## Data dummy dan tes

Salin isi berikut ke file dengan nama yang tertera.

**File: `tests/test_data_loader.py`**

```python
import io
import pandas as pd
from modules.data_loader import COLUMN_MAP, load_and_clean_data, parse_likert_columns

KOLOM = ["daerah", "lantai", "preferensi", "provider", "frekuensi_wifi", "skor_lancar",
         "waktu_gangguan", "skor_stabil", "alasan_wifi", "biaya_ekstra", "cerita_biaya"]

# Header di bawah ini DUMMY (meniru pertanyaan Google Forms)
CSV_MENTAH = '''Timestamp,Di daerah mana kos kamu?,Lantai & posisi kamar,Kamu lebih sering pakai apa?,Provider utama,Seberapa sering pakai WiFi kos?,Kelancaran 4G/5G di kamar,Jam sering lag,Ketahanan sinyal jam sibuk,Alasan jarang pakai WiFi,Biaya ekstra per bulan (Rp),Cerita pengeluaran
2026/11/01 10:00,Ciseke,Lantai 1 Lorong Dalam / Terhalang Bangunan Lain,Menggunakan SIM,Telkomsel / by.U,Jarang,2 ( Cuma Kuat Chat ),"Sore (15.00 – 18.00), Malam (18.00 – 24.00)",2 ( Sering Jelek ),WiFi tidak tembus ke kamar,150000,Beli paket tethering mingguan
2026/11/01 11:00,Ciseke,Lantai Atas,WiFi,Indosat,Sering,5 ( Sangat Ngebut ),Malam (18.00 – 24.00),4 ( Stabil ),,,
2026/11/02 09:00,Sayang,Lantai 1 Dekat Jendela,Menggunakan SIM,XL,Jarang,1 ( Mati Total ),,3 ( Biasa ),,50000,
'''


def main():
    assert set(COLUMN_MAP.values()) == set(KOLOM), "COLUMN_MAP harus menuju 11 nama standar"

    df = load_and_clean_data(io.StringIO(CSV_MENTAH))
    assert list(df.columns) == KOLOM, f"Kolom/urutan salah: {list(df.columns)}"
    assert len(df) == 3
    assert df.loc[1, "alasan_wifi"] == ""
    assert df.loc[1, "cerita_biaya"] == ""
    assert df.loc[2, "waktu_gangguan"] == ""
    assert df.loc[1, "biaya_ekstra"] == 0
    assert df.loc[0, "biaya_ekstra"] == 150000

    hasil = parse_likert_columns(df)
    assert hasil["skor_lancar"].tolist() == [2, 5, 1]
    assert hasil["skor_stabil"].tolist() == [2, 4, 3]
    assert pd.api.types.is_integer_dtype(hasil["skor_lancar"])
    assert df.loc[0, "skor_lancar"] == "2 ( Cuma Kuat Chat )", "Jangan ubah df asli, pakai .copy()"

    # File yang sudah bersih (header standar, skor angka) harus tetap bisa dibaca
    ulang = parse_likert_columns(load_and_clean_data(io.StringIO(hasil.to_csv(index=False))))
    assert list(ulang.columns) == KOLOM
    assert ulang["skor_lancar"].tolist() == [2, 5, 1]

    # Isian rusak tidak boleh diam-diam menjadi 0
    rusak = CSV_MENTAH.replace(",50000,", ",lima puluh ribu,").replace("1 ( Mati Total )", "Tidak tahu")
    r = parse_likert_columns(load_and_clean_data(io.StringIO(rusak)))
    assert pd.isna(r.loc[2, "biaya_ekstra"])
    assert pd.isna(r.loc[2, "skor_lancar"])

    print("SEMUA TES data_loader LULUS")


if __name__ == "__main__":
    main()
```

## Cara menjalankan tes

```bash
python -m tests.test_data_loader
```

Hasil yang benar: `SEMUA TES data_loader LULUS`. Jika ada `AssertionError`, lihat nomor barisnya di file tes.

## Selesai jika

- [ ] Tes lulus.
- [ ] `COLUMN_MAP` sudah berisi header Google Forms asli.
- [ ] `data/data_sinyalkos.csv` asli (≥ 30 responden) sudah dibuat.

## Bagian laporan

- Instrumen kuesioner final dan dataset bersih.
- Latar Belakang Masalah: redaman sinyal beton (*building penetration loss*) di kos padat Jatinangor dan dampaknya pada pengeluaran mahasiswa. Sertakan sumber yang bisa diperiksa.
