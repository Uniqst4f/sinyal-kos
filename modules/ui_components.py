import pandas as pd
import streamlit as st

KOSONG = {"", "-", "tidak ada"}


def format_rupiah(nilai) -> str:
    return f"Rp{nilai:,.0f}".replace(",", ".")


def render_sidebar_filters(options):
    daerah = st.sidebar.selectbox("Daerah Kos", options["daerah"])
    lantai = st.sidebar.selectbox("Lantai & Posisi Kamar", options["lantai"])
    durasi_bulan = st.sidebar.slider("Durasi Sewa (bulan)", 1, 12, 6)
    selisih_sewa_atas = st.sidebar.number_input(
        "Selisih Harga Sewa Lantai Atas vs Bawah per bulan (Rp)",
        min_value=0,
        value=100000,
        step=50000,
    )
    return daerah, lantai, durasi_bulan, selisih_sewa_atas


def render_status_cards(mean_score, zone_info, cost_info, sample_count):
    if sample_count == 0:
        st.info("Belum ada data untuk kombinasi ini.")
        return

    col1, col2, col3 = st.columns(3)

    status = zone_info["status"]
    label = zone_info["label"]
    teks_status = f"{status} ({label}) — Rata-rata skor: {mean_score:.2f} ({sample_count} responden)"

    with col1:
        if status == "Merah":
            st.error(teks_status)
        elif status == "Kuning":
            st.warning(teks_status)
        elif status == "Hijau":
            st.success(teks_status)

    with col2:
        st.metric(
            "Biaya Ekstra per Bulan", format_rupiah(cost_info["rata_biaya_bulanan"])
        )

    with col3:
        st.metric(
            "Total Kerugian Selama Sewa",
            format_rupiah(cost_info["total_kerugian_kuota"]),
        )
        saran = (
            "Kamar lantai atas lebih hemat"
            if cost_info["rekomendasi"] == "pindah_atas"
            else "Pindah ke atas belum lebih hemat"
        )
        st.caption(
            f"Total selisih sewa: {format_rupiah(cost_info['total_selisih_sewa'])} — {saran}"
        )


def render_provider_ranking(ranking_df):
    if ranking_df.empty:
        st.info("Belum ada data peringkat operator untuk kombinasi ini.")
        return

    tabel_df = ranking_df.copy()
    tabel_df["rata_skor"] = tabel_df["rata_skor"].map(lambda x: f"{x:.2f}")
    tabel_df["rata_biaya"] = tabel_df["rata_biaya"].map(format_rupiah)
    tabel_df = tabel_df.rename(
        columns={
            "provider": "Operator",
            "rata_skor": "Skor",
            "rata_biaya": "Biaya Ekstra",
            "jumlah_responden": "Responden",
        }
    )

    st.dataframe(tabel_df)
    st.bar_chart(ranking_df.set_index("provider")["rata_skor"])


def render_peak_hours_and_notes(peak_series, subset_df):
    if peak_series.empty:
        st.info("Belum ada data jam gangguan untuk kombinasi ini.")
    else:
        st.bar_chart(peak_series)
        st.write(f"Jam teratas: {peak_series.idxmax()}")

    catatan = []
    for _, row in subset_df.iterrows():
        cerita = row["cerita_biaya"]
        alasan = row["alasan_wifi"]

        if pd.notna(cerita) and str(cerita).strip().lower() not in KOSONG:
            catatan.append(f"- {str(cerita).strip()}")
        if pd.notna(alasan) and str(alasan).strip().lower() not in KOSONG:
            catatan.append(f"- {str(alasan).strip()}")

    if not catatan:
        st.info("Belum ada catatan penghuni untuk kombinasi ini.")
    else:
        st.text("\n".join(catatan))
