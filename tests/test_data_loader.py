import io
import pandas as pd
from modules.data_loader import COLUMN_MAP, load_and_clean_data, parse_likert_columns

KOLOM = ["daerah", "lantai", "preferensi", "provider", "frekuensi_wifi", "skor_lancar",
         "waktu_gangguan", "skor_stabil", "alasan_wifi", "biaya_ekstra", "cerita_biaya"]

# Header di bawah ini DUMMY (meniru pertanyaan Google Forms)
CSV_MENTAH = '''Timestamp,Di daerah mana kos kamu?,Lantai & posisi kamar,Kamu lebih sering pakai apa?,Provider utama,Seberapa sering pakai WiFi kos?,Kelancaran 4G/5G di kamar,Jam sering lag,Ketahanan sinyal jam sibuk,Alasan jarang pakai WiFi,Biaya ekstra per bulan (Rp),Cerita pengeluaran
2026/11/01 10:00,Ciseke,Lantai 1 Lorong Dalam / Terhalang Bangunan Lain,Menggunakan SIM,Telkomsel / by.U,Jarang,2 ( Cuma Kuat Chat ),"Sore (15.00 – 18.00), Malam (18.00 – 24.00)",2 ( Sering Jelek ),WiFi tidak tembus ke kamar,150000,Beli paket tethering mingguan
2026/11/01 11:00,Ciseke,Lantai Atas,WiFi,Indosat,Sering,5 ( Sangat Ngebut ),Malam (18.00 – 24.00),4 ( Stabil ),,,
2026/11/02 09:00,Sayang,Lantai 1 Dekat Jendela,Menggunakan SIM,XL,Jarang,1 ( Mati Total ),,3 ( Biasa ),,50000,
'''


def main():
    assert set(COLUMN_MAP.values()) == set(KOLOM), "COLUMN_MAP harus menuju 11 nama standar"

    df = load_and_clean_data(io.StringIO(CSV_MENTAH))
    assert list(df.columns) == KOLOM, f"Kolom/urutan salah: {list(df.columns)}"
    assert len(df) == 3
    assert df.loc[1, "alasan_wifi"] == ""
    assert df.loc[1, "cerita_biaya"] == ""
    assert df.loc[2, "waktu_gangguan"] == ""
    assert df.loc[1, "biaya_ekstra"] == 0
    assert df.loc[0, "biaya_ekstra"] == 150000

    hasil = parse_likert_columns(df)
    assert hasil["skor_lancar"].tolist() == [2, 5, 1]
    assert hasil["skor_stabil"].tolist() == [2, 4, 3]
    assert pd.api.types.is_integer_dtype(hasil["skor_lancar"])
    assert df.loc[0, "skor_lancar"] == "2 ( Cuma Kuat Chat )", "Jangan ubah df asli, pakai .copy()"

    # File yang sudah bersih (header standar, skor angka) harus tetap bisa dibaca
    ulang = parse_likert_columns(load_and_clean_data(io.StringIO(hasil.to_csv(index=False))))
    assert list(ulang.columns) == KOLOM
    assert ulang["skor_lancar"].tolist() == [2, 5, 1]

    # Isian rusak tidak boleh diam-diam menjadi 0
    rusak = CSV_MENTAH.replace(",50000,", ",lima puluh ribu,").replace("1 ( Mati Total )", "Tidak tahu")
    r = parse_likert_columns(load_and_clean_data(io.StringIO(rusak)))
    assert pd.isna(r.loc[2, "biaya_ekstra"])
    assert pd.isna(r.loc[2, "skor_lancar"])

    print("SEMUA TES data_loader LULUS")


if __name__ == "__main__":
    main()
