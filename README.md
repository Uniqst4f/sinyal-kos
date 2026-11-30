# SinyalKos

Pemeta blind-spot sinyal dan kalkulator biaya tersembunyi kamar kos (Python, Pandas, Streamlit).

## Menjalankan

```bash
pip install -r requirements.txt
streamlit run app.py
```

Aplikasi baru bisa dipakai setelah semua modul selesai dan `data/data_sinyalkos.csv` tersedia.

## Pembagian tugas

| Anggota | File | Instruksi |
|---|---|---|
| Raffi | `modules/data_loader.py` | [tugas](docs/tugas_raffi_data_loader.md) |
| Rizali | `modules/filter_validator.py` | [tugas](docs/tugas_rizali_filter_validator.md) |
| Alogo | `modules/scoring_engine.py` | [tugas](docs/tugas_alogo_scoring_engine.md) |
| Jensen | `modules/ui_components.py` | [tugas](docs/tugas_jensen_ui_components.md) |
| Geosefin | `app.py` | [tugas](docs/tugas_geosefin_app.md) |

File tes sudah tersedia, tidak perlu disalin lagi dari dokumen tugas.

## Alur Git

```bash
git clone <alamat-repo>
git checkout -b nama-kamu
# kerjakan file milikmu
git add <file-milikmu>
git commit -m "Pesan singkat"
git push -u origin nama-kamu
```

Lalu buat Pull Request ke `main`.
