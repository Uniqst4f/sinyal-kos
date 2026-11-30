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
