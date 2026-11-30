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
