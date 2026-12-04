# Pemilik: Rizali. Instruksi lengkap ada di folder docs/
import pandas as pd

REQUIRED_COLUMNS = [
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
MIN_SAMPLE = 3


def validate_dataset(df):
    pesan_error = []
    for kol in REQUIRED_COLUMNS:
        if kol not in df.columns:
            pesan_error.append(f"Kolom wajib '{kol}' tidak ditemukan.")
    if pesan_error:
        return False, pesan_error

    for kolom in ["skor_lancar", "skor_stabil"]:
        angka = pd.to_numeric(df[kolom], errors="coerce")
        salah = angka.isna() | (angka < 1) | (angka > 5)
        for idx in df.index[salah]:
            pesan_error.append(
                f"Baris {idx + 2}: {kolom} tidak valid (harus angka 1 sampai 5)."
            )

    biaya = pd.to_numeric(df["biaya_ekstra"], errors="coerce")
    salah = biaya.isna() | (biaya < 0)
    for idx in df.index[salah]:
        pesan_error.append(
            f"Baris {idx + 2}: biaya_ekstra tidak valid (harus angka >= 0)."
        )

    return (len(pesan_error) == 0), pesan_error


def get_filter_options(df):
    def unik(kolom):
        if kolom not in df.columns:
            return []
        nilai = df[kolom].dropna().unique().tolist()
        return sorted(n for n in nilai if str(n).strip() != "")

    return {"daerah": unik("daerah"), "lantai": unik("lantai")}


def filter_kamar(df, daerah, lantai):
    if "daerah" not in df.columns or "lantai" not in df.columns:
        return pd.DataFrame(columns=REQUIRED_COLUMNS), True
    hasil = df[(df["daerah"] == daerah) & (df["lantai"] == lantai)].copy()
    return hasil, len(hasil) < MIN_SAMPLE
