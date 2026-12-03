# Pemilik: Rizali. Instruksi lengkap ada di folder docs/
import pandas as pd


REQUIRED_COLUMNS = ["daerah", "lantai", "preferensi", "priovider", "frekuensi_wifi",
                    "skor_lancar", "waktu_gangguan", "skor_stabil", "alasan_wifi", 
                    "biaya_ekstra", "cerita_biaya"]
MIN_SAMPLE = 3


def validate_dataset(df):
    pesan_error = []
    for kol in REQUIRED_COLUMNS:
        if kol not in df.columns:
            pesan_error.append (f"Kolom wajib '{kol}' tidak ditemukan.")

    if pesan_error:
        return False, pesan_error

    for idx, row in df.interrow():
        baris_csv = idx + 2
        try:
            skor_lancar = int(row["skor_lancar"])
            if not (1 <= skor_lancar <= 5):
                pesan_error.append(f"Baris {baris_csv}: skor_lancar harus lantai 1 sampai 5.")
        except (ValueError, TypeError):
            pesan_error.append(f"Baris {baris_csv}: skor_lancar tidak valid.")

        try:
            skor_stabil = row["skor_stabil"]
            if pd.isna(skor_stabil):
                pesan_error.append(f"Baris {baris_csv}: skor_stabil tidak boleh kosong.")
            else:
                int(skor_stabil)
        except (ValueError, TypeError):
            pesan_error.append(f"Baris {baris_csv}: skor_stabil tidak valid.")

        try:
            biaya = row["biaya_ekstra"]
            if pd.isna(biaya):
                pesan_error.append(f"Baris {baris_csv}: biaya_ekstra tidak boleh kosong.")
            elif int(biaya) < 0:
                pesan_error.append(f"Baris {baris_csv}: biaya_ekstra tidak boleh negatif.")
        except (ValueError, TypeError):
            pesan_error.append(f"Baris {baris_csv}: biaya_ekstra tidak valid.")

    if pesan_error:
        return False, pesan_error
    return True, []


    

def get_filter_options(df):
    daerah = sorted(df["daerah"].dropna().unique().tolist()) if "daerah" in df.columns else []
    lantai = sorted(df["lantai"].dropna().unique().tolist()) if "lantai" in df.columns else []

    return {"daerah": daerah,
            "lantai": lantai}


def filter_kamar(df, daerah, lantai):
    if "daerah" not in df.columns or "lantai" not in df.columns:
        return pd.DataFrame(columns=REQUIRED_COLUMNS), True 
    filtered = df[(df["daerah"] == daerah) & (df["lantai"] == lantai)]
    sedikit = len(filtered) < MIN_SAMPLE
    return filtered, sedikit
