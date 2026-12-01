import pandas as pd

STANDARD_COLUMNS = [
    "daerah",
    "lantai",
    "preferensi",
    "provider",
    "frekuensi_wifi",
    "skor_lancar",
    "waktu_gangguan",
    "skor_stabil",
    "alasan_wifi",
    "biaya_ekstra",
    "cerita_biaya",
]

COLUMN_MAP = {
    # Header dummy dari tests/test_data_loader.py
    "Di daerah mana kos kamu?": "daerah",
    "Lantai & posisi kamar": "lantai",
    "Kamu lebih sering pakai apa?": "preferensi",
    "Provider utama": "provider",
    "Seberapa sering pakai WiFi kos?": "frekuensi_wifi",
    "Kelancaran 4G/5G di kamar": "skor_lancar",
    "Jam sering lag": "waktu_gangguan",
    "Ketahanan sinyal jam sibuk": "skor_stabil",
    "Alasan jarang pakai WiFi": "alasan_wifi",
    "Biaya ekstra per bulan (Rp)": "biaya_ekstra",
    "Cerita pengeluaran": "cerita_biaya",
    # Header asli Google Forms
    "Kalau boleh tahu, saat ini kamu ngekos di daerah/nama kos mana?": "daerah",
    "Di lantai berapa kamar kos kamu berada?": "lantai",
    "Apakah anda lebih memilih menggunakan kartu SIM atau WIFI": "preferensi",
    "Provider seluler (kartu SIM) utama apa yang kamu pakai di kos?": "provider",
    "Seberapa sering kamu menggunakan WiFi kosan sehari-hari?": "frekuensi_wifi",
    "Seberapa lancar sinyal seluler (4G/5G tanpa WiFi) di dalam kamar kos kamu?": "skor_lancar",
    "Seberapa sering sinyal kartu SIM di kos terasa lambat/gangguan pada waktu-waktu berikut?": "waktu_gangguan",
    "Seberapa sering sinyal WiFi atau internet di kos terasa lambat/gangguan pada waktu-waktu tersebut?": "skor_stabil",
    'Kalau kamu menjawab "Jarang" atau "Tidak Pernah" menggunakan WiFi kos pada bagian sebelumnya, apa alasannya?': "alasan_wifi",
    "Berapa estimasi biaya tambahan per bulan (dalam Rupiah) akibat sinyal buruk? Tulis angka saja tanpa titik atau Rp. Contohnya misalnya: 150000 atau 0 jika tidak ada": "biaya_ekstra",
    "Ceritakan singkat alasan atau bentuk pengeluaran tambahannya": "cerita_biaya",
}


def bersihkan_biaya(kolom: pd.Series) -> pd.Series:
    teks = kolom.astype("string").str.strip().str.lower().fillna("")
    teks = teks.replace({"": "0", "-": "0", "tidak ada": "0"})
    pola = r"^(?:rp\.?\s*)?(\d{1,3}(?:\.\d{3})+|\d+)(?:\.0)?$"
    angka = teks.str.extract(pola)[0].str.replace(".", "", regex=False)
    return pd.to_numeric(angka, errors="coerce").astype("float64")


def load_and_clean_data(filepath) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df.columns = [" ".join(str(c).split()) for c in df.columns]
    df = df.rename(columns=COLUMN_MAP)

    missing_cols = [col for col in STANDARD_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Kolom standar tidak ditemukan: {', '.join(missing_cols)}")

    df = df[STANDARD_COLUMNS].copy()

    for col in ["alasan_wifi", "cerita_biaya", "waktu_gangguan"]:
        df[col] = df[col].fillna("").astype(str)

    df["biaya_ekstra"] = bersihkan_biaya(df["biaya_ekstra"])
    return df


def parse_likert_columns(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    for col in ["skor_lancar", "skor_stabil"]:
        extracted = result[col].astype(str).str.extract(r"^\s*(\d+)")[0]
        result[col] = pd.to_numeric(extracted, errors="coerce").astype("Int64")
    return result
