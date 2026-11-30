# Tugas Alogo Hasiholan Napitupulu (19626134): scoring_engine

**Peran:** Algoritma skoring & pemeringkatan, desain algoritma, abstraksi data

**File milikmu:** `modules/scoring_engine.py`, `tests/test_scoring_engine.py`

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

Modul ini murni perhitungan: tidak membaca file dan tidak memakai Streamlit. Tidak ada fungsi yang boleh mengubah DataFrame input atau error saat datanya kosong.

### 1. `compute_individual_scores(df)`
Kembalikan salinan `df` dengan kolom `skor_mahasiswa = (skor_lancar + skor_stabil) / 2`.

> Catatan data: pertanyaan survei untuk `skor_stabil` menanyakan "sinyal WiFi atau internet", sedangkan `skor_lancar` menanyakan seluler tanpa WiFi. Rumus tetap rata-rata sesuai blueprint; tulis hal ini sebagai **keterbatasan** di laporan. Jangan ubah rumus tanpa kesepakatan tim.

### 2. `classify_zone_status(mean_score: float) -> dict`
1. Jika `pd.isna(mean_score)`, kembalikan status `Tidak Ada Data`.
2. Bulatkan: `skor = round(float(mean_score), 2)`.
3. Klasifikasikan sesuai tabel zona di atas. Lebar interval (5 − 1) / 3 = 1.33.

### 3. `rank_providers(subset_df)`
Input sudah punya kolom `skor_mahasiswa`.
1. Jika kosong, kembalikan DataFrame kosong dengan 4 kolom output.
2. `groupby("provider", as_index=False)`: rata-rata `skor_mahasiswa` → `rata_skor`, rata-rata `biaya_ekstra` → `rata_biaya`, jumlah baris → `jumlah_responden`.
3. Bulatkan kedua rata-rata ke 2 desimal.
4. Urutkan: `rata_skor` turun; jika seri, `rata_biaya` naik, lalu `provider` abjad. Reset index.

### 4. `analyze_peak_hours(subset_df) -> pd.Series`
1. Untuk setiap isi `waktu_gangguan`, `split(",")` lalu `strip()`. Abaikan yang kosong.
2. Hitung frekuensi tiap rentang jam.
3. Urutkan frekuensi terbesar dulu; jika seri, urut abjad.
4. Jika tidak ada data, kembalikan `pd.Series(dtype="int64")`.

### 5. `calculate_hidden_cost(subset_df, durasi_bulan, selisih_sewa_atas) -> dict`
1. `rata_biaya_bulanan` = rata-rata `biaya_ekstra` (`0.0` jika kosong).
2. `total_kerugian_kuota` = rata-rata × durasi.
3. `total_selisih_sewa` = selisih sewa × durasi.
4. `selisih` = total kuota − total sewa.
5. `rekomendasi` sesuai aturan di atas. Semua angka bertipe `float`.

Catatan: responden dengan biaya 0 tetap ikut dirata-rata.

## Data dummy dan tes

Salin isi berikut ke file dengan nama yang tertera.

**File: `tests/test_scoring_engine.py`**

```python
import pandas as pd
from modules.scoring_engine import (compute_individual_scores, classify_zone_status,
                                    rank_providers, analyze_peak_hours, calculate_hidden_cost)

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
S = "Sore (15.00 – 18.00)"
M = "Malam (18.00 – 24.00)"


def main():
    df = pd.DataFrame(DATA, columns=KOLOM)

    skor = compute_individual_scores(df)
    assert skor["skor_mahasiswa"].tolist() == [2.0, 1.5, 2.5, 4.0, 4.5, 3.0, 3.5, 2.5]
    assert "skor_mahasiswa" not in df.columns, "Jangan ubah df asli"

    batas = {1.0: "Merah", 2.33: "Merah", 7 / 3: "Merah", 2.34: "Kuning", 3.67: "Kuning",
             11 / 3: "Kuning", 3.68: "Hijau", 5.0: "Hijau"}
    for nilai, status in batas.items():
        assert classify_zone_status(nilai)["status"] == status, (nilai, status)
    assert classify_zone_status(2.0) == {"status": "Merah", "label": "Blind-Spot", "warna": "red"}
    assert classify_zone_status(3.0) == {"status": "Kuning", "label": "Cukup", "warna": "yellow"}
    assert classify_zone_status(4.0) == {"status": "Hijau", "label": "Lancar", "warna": "green"}
    assert classify_zone_status(float("nan"))["status"] == "Tidak Ada Data"

    sub = skor[(skor["daerah"] == "Ciseke") & (skor["lantai"] == D1)]
    assert sub["skor_mahasiswa"].mean() == 2.0

    rank = rank_providers(sub)
    assert list(rank.columns) == ["provider", "rata_skor", "rata_biaya", "jumlah_responden"]
    assert rank["provider"].tolist() == ["Telkomsel / by.U", "Indosat"]
    assert rank["rata_skor"].tolist() == [2.25, 1.5]
    assert rank["rata_biaya"].tolist() == [125000, 200000]
    assert rank["jumlah_responden"].tolist() == [2, 1]

    jam = analyze_peak_hours(sub)
    assert jam.to_dict() == {M: 3, S: 1}
    assert jam.index[0] == M

    biaya = calculate_hidden_cost(sub, 6, 100000)
    assert biaya == {"rata_biaya_bulanan": 150000.0, "total_kerugian_kuota": 900000.0,
                     "total_selisih_sewa": 600000.0, "selisih": 300000.0,
                     "rekomendasi": "pindah_atas"}, biaya
    assert calculate_hidden_cost(sub, 6, 150000)["rekomendasi"] == "tetap"

    # Data kosong tidak boleh membuat error
    kosong = skor.iloc[0:0]
    assert rank_providers(kosong).empty
    assert list(rank_providers(kosong).columns) == list(rank.columns)
    assert analyze_peak_hours(kosong).empty
    assert calculate_hidden_cost(kosong, 6, 100000)["total_kerugian_kuota"] == 0

    print("SEMUA TES scoring_engine LULUS")


if __name__ == "__main__":
    main()
```

## Cara menjalankan tes

```bash
python -m tests.test_scoring_engine
```

Hasil yang benar: `SEMUA TES scoring_engine LULUS`.

Hitungan manual untuk Ciseke, lorong dalam (bisa dipakai di laporan sebagai **contoh perhitungan**, bukan temuan):
- Skor individu 2.0, 1.5, 2.5 → rata-rata 2.0 → Merah.
- Rata-rata biaya (150.000 + 200.000 + 100.000) / 3 = 150.000; 6 bulan = 900.000.
- Selisih sewa 100.000 × 6 = 600.000 → `pindah_atas`.

## Selesai jika

- [ ] Tes lulus.
- [ ] Tidak ada `streamlit` atau `read_csv` di modul.

## Bagian laporan

- Abstraksi Data: atribut esensial (lokasi, lantai, operator, skor Likert, biaya) dan apa yang sengaja diabaikan.
- Desain Algoritma: flowchart dan pseudocode indeks komposit, ambang 1.33 (termasuk aturan pembulatan), pemeringkatan, kalkulator biaya.
