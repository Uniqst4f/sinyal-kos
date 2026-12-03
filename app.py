import os

import pandas as pd
import streamlit as st

from modules.data_loader import load_and_clean_data, parse_likert_columns
from modules.filter_validator import filter_kamar, get_filter_options, validate_dataset
from modules.scoring_engine import (
    analyze_peak_hours,
    calculate_hidden_cost,
    classify_zone_status,
    compute_individual_scores,
    rank_providers,
)
from modules.ui_components import (
    render_peak_hours_and_notes,
    render_provider_ranking,
    render_sidebar_filters,
    render_status_cards,
)

DATA_PATH = os.environ.get("SINYALKOS_DATA", "data/data_sinyalkos.csv")

KOLOM = [
    "daerah", "lantai", "preferensi", "provider",
    "frekuensi_wifi", "skor_lancar", "waktu_gangguan", "skor_stabil",
    "alasan_wifi", "biaya_ekstra", "cerita_biaya",
]

# Pilihan jawaban survei asli
LANTAI_OPSI = [
    "Lantai 1 Lorong Dalam / Terhalang Bangunan Lain",
    "Lantai 1 Dekat Jendela / Menghadap Area Terbuka",
    "Lantai 2",
    "Lantai 3",
    "Lantai-Lantai Selanjutnya",
]
PREFERENSI_OPSI = ["Menggunakan SIM", "Menggunakan WiFi"]
PROVIDER_OPSI = ["Telkomsel / by.U", "Indosat (IM3 / Tri)", "XL / Axis", "Smartfren"]

# TODO: salin persis dari Google Forms (tiga daftar di bawah ini belum pasti sama)
DAERAH_OPSI = ["Hegarmanah", "Cikuda dan Cisaladah", "Jl. Kolonel Ahmad Syam(Sayang)", "Carigin", "GKPN", "Puri Indah", "Cibeusi dan Kampung Geulis",   
               "ITB Jatinangor(Asrama)", "Jatinangor City Park"]


FREKUENSI_WIFI_OPSI = ["Tidak Pernah", "Jarang", "Sering"]
JAM_GANGGUAN_OPSI = [
    "Pagi (01.00 – 11.00)",
    "Siang (11.00 – 15.00)",
    "Sore (15.00 – 18.00)",
    "Malam (18.00 – 24.00)",
]


def save_new_report(row: dict, filepath: str) -> None:
    """Tambahkan satu laporan ke akhir CSV (header hanya jika file baru/kosong)."""
    baris = pd.DataFrame([[row.get(k, "") for k in KOLOM]], columns=KOLOM)
    sudah_ada = os.path.exists(filepath) and os.path.getsize(filepath) > 0

    if sudah_ada:
        with open(filepath, "rb") as f:
            f.seek(-1, os.SEEK_END)
            akhir = f.read(1)
        if akhir not in (b"\n", b"\r"):
            with open(filepath, "a", encoding="utf-8", newline="") as f:
                f.write("\n")

    with open(filepath, "a", encoding="utf-8", newline="") as f:
        baris.to_csv(f, index=False, header=not sudah_ada)


def build_recap_table(df: pd.DataFrame) -> pd.DataFrame:
    """Rekap per daerah: jumlah responden, mean, std dev, TCR."""
    grup = df.groupby("daerah")["skor_mahasiswa"]
    rekap = pd.DataFrame({
        "jumlah_responden": grup.size(),
        "mean_skor": grup.mean(),
        "std_dev": grup.std(ddof=1).fillna(0),
    }).sort_index().reset_index()
    rekap["tcr_persen"] = rekap["mean_skor"] / 5 * 100
    return rekap.round(2)


def form_tambah_laporan() -> None:
    with st.form("form_laporan_baru", clear_on_submit=True):
        daerah = st.selectbox("Daerah Kos", DAERAH_OPSI)
        lantai = st.selectbox("Lantai & Posisi Kamar", LANTAI_OPSI)
        preferensi = st.selectbox("Preferensi Internet", PREFERENSI_OPSI)
        provider = st.selectbox("Provider Seluler", PROVIDER_OPSI)
        frekuensi = st.selectbox("Frekuensi Memakai WiFi", FREKUENSI_WIFI_OPSI)
        skor_lancar = st.slider("Kelancaran sinyal (1–5)", 1, 5, 3)
        jam = st.multiselect("Jam sinyal sering terganggu", JAM_GANGGUAN_OPSI)
        skor_stabil = st.slider("Kestabilan sinyal jam sibuk (1–5)", 1, 5, 3)
        alasan_wifi = st.text_input("Alasan memakai WiFi (boleh kosong)")
        biaya = st.number_input("Biaya ekstra per bulan (Rp)", min_value=0, step=10000, value=0)
        cerita = st.text_area("Cerita biaya tambahan (boleh kosong)")
        kirim = st.form_submit_button("Simpan Laporan")

    if kirim:
        save_new_report(
            {
                "daerah": daerah,
                "lantai": lantai,
                "preferensi": preferensi,
                "provider": provider,
                "frekuensi_wifi": frekuensi,
                "skor_lancar": int(skor_lancar),
                "waktu_gangguan": ", ".join(jam),
                "skor_stabil": int(skor_stabil),
                "alasan_wifi": alasan_wifi,
                "biaya_ekstra": int(biaya),
                "cerita_biaya": cerita,
            },
            DATA_PATH,
        )
        st.session_state["pesan_sukses"] = "Laporan berhasil disimpan."
        st.rerun()


def main() -> None:
    st.set_page_config(page_title="SinyalKos", layout="wide")
    st.title("SinyalKos")

    pesan_sukses = st.session_state.pop("pesan_sukses", None)
    if pesan_sukses:
        st.success(pesan_sukses)

    if not os.path.exists(DATA_PATH):
        st.error(f"File data tidak ditemukan: {DATA_PATH}")
        st.stop()

    df = parse_likert_columns(load_and_clean_data(DATA_PATH))

    ok, pesan = validate_dataset(df)
    if not ok:
        with st.expander("Peringatan validasi data", expanded=True):
            for p in pesan:
                st.write(f"- {p}")
    kolom_hilang = [k for k in KOLOM if k not in df.columns]
    if kolom_hilang:
        st.error("Kolom wajib hilang: " + ", ".join(kolom_hilang))
        st.stop()

    # Buang baris anomali (file CSV tidak diubah)
    lancar = pd.to_numeric(df["skor_lancar"], errors="coerce")
    stabil = pd.to_numeric(df["skor_stabil"], errors="coerce")
    biaya = pd.to_numeric(df["biaya_ekstra"], errors="coerce")
    valid = (
        lancar.between(1, 5).fillna(False)
        & stabil.between(1, 5).fillna(False)
        & (biaya >= 0).fillna(False)
    )
    df = df[valid.astype(bool)].astype({"skor_lancar": int, "skor_stabil": int})

    ada_data = not df.empty
    if ada_data:
        df = compute_individual_scores(df)
        daerah, lantai, durasi, selisih = render_sidebar_filters(get_filter_options(df))
    else:
        st.info("Belum ada data valid. Tambahkan laporan lewat tab 'Tambah Laporan Kamar Baru'.")

    tab_analisis, tab_tambah, tab_rekap = st.tabs(
        ["Analisis Kamar", "Tambah Laporan Kamar Baru", "Rekap Statistik Keseluruhan"]
    )

    with tab_analisis:
        if ada_data:
            subset, is_low_sample = filter_kamar(df, daerah, lantai)
            mean_score = subset["skor_mahasiswa"].mean()
            zone = classify_zone_status(mean_score)
            cost = calculate_hidden_cost(subset, durasi, selisih)

            if is_low_sample:
                st.warning(
                    f"Responden kurang dari 3 (hanya {len(subset)}). "
                    "Hasil analisis kurang dapat diandalkan."
                )
            render_status_cards(mean_score, zone, cost, len(subset))
            render_provider_ranking(rank_providers(subset))
            render_peak_hours_and_notes(analyze_peak_hours(subset), subset)
        else:
            st.info("Tidak ada data untuk dianalisis.")

    with tab_tambah:
        form_tambah_laporan()

    with tab_rekap:
        if ada_data:
            st.dataframe(build_recap_table(df), use_container_width=True)
        else:
            st.info("Tidak ada data untuk direkap.")


if __name__ == "__main__":
    main()
