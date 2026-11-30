import os
import sys

import pandas as pd
import streamlit as st

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from modules.ui_components import (render_sidebar_filters, render_status_cards,
                                   render_provider_ranking, render_peak_hours_and_notes)

# SEMUA DATA DI BAWAH INI DUMMY
OPSI = {"daerah": ["Ciseke", "Sayang"],
        "lantai": ["Lantai 1 Dekat Jendela",
                   "Lantai 1 Lorong Dalam / Terhalang Bangunan Lain", "Lantai Atas"]}

SKENARIO = {
    "Merah": (2.0, {"status": "Merah", "label": "Blind-Spot", "warna": "red"}),
    "Kuning": (3.0, {"status": "Kuning", "label": "Cukup", "warna": "yellow"}),
    "Hijau": (4.25, {"status": "Hijau", "label": "Lancar", "warna": "green"}),
    "Kosong": (float("nan"), {"status": "Tidak Ada Data", "label": "-", "warna": "gray"}),
}

st.set_page_config(page_title="Demo UI SinyalKos", layout="wide")

daerah, lantai, durasi, selisih = render_sidebar_filters(OPSI)
st.write("Nilai kembalian sidebar:", (daerah, lantai, durasi, selisih))

pilih = st.radio("Skenario uji", list(SKENARIO), horizontal=True)
skor, zona = SKENARIO[pilih]
kosong = pilih == "Kosong"

rata = 0.0 if kosong else 150000.0
total_kuota = rata * durasi
total_sewa = float(selisih * durasi)
biaya = {"rata_biaya_bulanan": rata, "total_kerugian_kuota": total_kuota,
         "total_selisih_sewa": total_sewa, "selisih": total_kuota - total_sewa,
         "rekomendasi": "pindah_atas" if total_kuota > total_sewa else "tetap"}

ranking = pd.DataFrame({"provider": ["Telkomsel / by.U", "Indosat"], "rata_skor": [2.25, 1.5],
                        "rata_biaya": [125000, 200000], "jumlah_responden": [2, 1]})
jam = pd.Series({"Malam (18.00 – 24.00)": 3, "Sore (15.00 – 18.00)": 1})
catatan = pd.DataFrame({
    "cerita_biaya": ["Beli paket tethering mingguan", "Sering ke kafe untuk kuliah daring", ""],
    "alasan_wifi": ["WiFi tidak tembus ke kamar", "WiFi sering putus", ""]})

if kosong:
    ranking, jam, catatan = ranking.iloc[0:0], jam.iloc[0:0], catatan.iloc[0:0]

render_status_cards(skor, zona, biaya, 0 if kosong else 3)
render_provider_ranking(ranking)
render_peak_hours_and_notes(jam, catatan)
