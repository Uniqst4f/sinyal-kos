import pandas as pd
from modules.filter_validator import validate_dataset, get_filter_options, filter_kamar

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


def main():
    df = pd.DataFrame(DATA, columns=KOLOM)

    ok, pesan = validate_dataset(df)
    assert ok is True and pesan == [], pesan

    ok, pesan = validate_dataset(df.drop(columns=["biaya_ekstra"]))
    assert ok is False and any("biaya_ekstra" in p for p in pesan), pesan

    for kolom, nilai in [("skor_lancar", 0), ("skor_lancar", 6), ("skor_stabil", None),
                         ("biaya_ekstra", -5000), ("biaya_ekstra", None),
                         ("biaya_ekstra", "banyak")]:
        rusak = df.astype(object)
        rusak.loc[0, kolom] = nilai
        ok, pesan = validate_dataset(rusak)
        assert ok is False, f"{kolom}={nilai} harus ditolak"
        assert any(kolom in p and "2" in p for p in pesan), f"Pesan harus sebut kolom & baris CSV 2: {pesan}"

    opsi = get_filter_options(df)
    assert opsi["daerah"] == ["Ciseke", "Sayang"]
    assert opsi["lantai"] == sorted(["Lantai 1 Dekat Jendela", D1, "Lantai Atas"])

    sub, sedikit = filter_kamar(df, "Ciseke", D1)
    assert len(sub) == 3 and sedikit is False
    sub, sedikit = filter_kamar(df, "Ciseke", "Lantai Atas")
    assert len(sub) == 2 and sedikit is True
    sub, sedikit = filter_kamar(df, "Sayang", "Lantai Atas")
    assert sub.empty and sedikit is True and list(sub.columns) == KOLOM

    print("SEMUA TES filter_validator LULUS")


if __name__ == "__main__":
    main()
