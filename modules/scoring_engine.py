# Pemilik: Alogo. Instruksi lengkap ada di folder docs/
import pandas as pd


def compute_individual_scores(df):

    hasil = df.copy()
    hasil["skor_mahasiswa"] = (hasil["skor_lancar"] + hasil["skor_stabil"]) / 2
    return hasil


def classify_zone_status(mean_score):

    if pd.isna(mean_score):
        return {"status": "Tidak Ada Data", "label": "-", "warna": "gray"}

    skor = round(float(mean_score), 2)

    if skor <= 2.33:
        return {"status": "Merah", "label": "Blind-Spot", "warna": "red"}
    elif skor <= 3.67:
        return {"status": "Kuning", "label": "Cukup", "warna": "yellow"}
    else:
        return {"status": "Hijau", "label": "Lancar", "warna": "green"}


def rank_providers(subset_df):

    kolom = ["provider", "rata_skor", "rata_biaya", "jumlah_responden"]
    if subset_df.empty:
        return pd.DataFrame(columns=kolom)

    hasil = subset_df.groupby("provider", as_index=False).agg(
        rata_skor=("skor_mahasiswa", "mean"),
        rata_biaya=("biaya_ekstra", "mean"),
        jumlah_responden=("skor_mahasiswa", "size"),
    )
    hasil["rata_skor"] = hasil["rata_skor"].round(2)
    hasil["rata_biaya"] = hasil["rata_biaya"].round(2)

    hasil = hasil.sort_values(
        ["rata_skor", "rata_biaya", "provider"],
        ascending=[False, True, True],
    ).reset_index(drop=True)
    return hasil


def analyze_peak_hours(subset_df):

    if subset_df.empty:
        return pd.Series(dtype="int64")

    kolom = subset_df["waktu_gangguan"].fillna("")
    jam = kolom.str.split(",").explode()
    jam = jam.str.strip()
    jam = jam[jam != ""]

    if jam.empty:
        return pd.Series(dtype="int64")

    freq = jam.value_counts()
    freq = freq.sort_index().sort_values(ascending=False, kind="stable")
    return freq


def calculate_hidden_cost(subset_df, durasi_bulan, selisih_sewa_atas):
    if subset_df.empty:
        rata_biaya = 0.0
    else:
        rata_biaya = float(subset_df["biaya_ekstra"].mean())

    total_kuota = rata_biaya * durasi_bulan
    total_sewa = float(selisih_sewa_atas * durasi_bulan)
    selisih = total_kuota - total_sewa

    if total_kuota > total_sewa:
        rekomendasi = "pindah_atas"
    else:
        rekomendasi = "tetap"

    return {
        "rata_biaya_bulanan": rata_biaya,
        "total_kerugian_kuota": float(total_kuota),
        "total_selisih_sewa": total_sewa,
        "selisih": float(selisih),
        "rekomendasi": rekomendasi,
    }
