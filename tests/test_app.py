#a
import os
import tempfile

import pandas as pd
from dev_geosefin.stubs import pasang_stub, tulis_csv_dummy, compute_individual_scores, KOLOM

pasang_stub()
from app import save_new_report, build_recap_table  # noqa: E402


def main():
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "data.csv")
        tulis_csv_dummy(path)

        baru = {"daerah": "Sayang", "lantai": "Lantai Atas", "preferensi": "WiFi",
                "provider": "XL", "frekuensi_wifi": "Sering", "skor_lancar": 4,
                "waktu_gangguan": "Sore (15.00 – 18.00), Malam (18.00 – 24.00)",
                "skor_stabil": 5, "alasan_wifi": "", "biaya_ekstra": 0,
                "cerita_biaya": 'Ada koma, dan "tanda kutip"'}
        save_new_report(baru, path)
        df = pd.read_csv(path)
        assert len(df) == 9 and list(df.columns) == KOLOM
        assert df.iloc[-1]["cerita_biaya"] == baru["cerita_biaya"]
        assert df.iloc[-1]["waktu_gangguan"] == baru["waktu_gangguan"]

        # File belum ada: harus dibuat beserta header
        path_baru = os.path.join(folder, "baru.csv")
        save_new_report(baru, path_baru)
        assert list(pd.read_csv(path_baru).columns) == KOLOM

        # File tanpa baris kosong di akhir: baris baru tidak boleh menempel
        with open(path, encoding="utf-8") as f:
            isi = f.read().rstrip("\r\n")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(isi)
        save_new_report(baru, path)
        assert len(pd.read_csv(path)) == 10

    tulis = pd.DataFrame({"daerah": ["Ciseke", "Ciseke", "Sayang"],
                          "skor_lancar": [2, 4, 3], "skor_stabil": [2, 4, 3]})
    rekap = build_recap_table(compute_individual_scores(tulis))
    assert list(rekap.columns) == ["daerah", "jumlah_responden", "mean_skor",
                                   "std_dev", "tcr_persen"]
    assert rekap["daerah"].tolist() == ["Ciseke", "Sayang"]
    assert rekap["jumlah_responden"].tolist() == [2, 1]
    assert rekap["mean_skor"].tolist() == [3.0, 3.0]
    assert rekap["std_dev"].tolist() == [1.41, 0.0]
    assert rekap["tcr_persen"].tolist() == [60.0, 60.0]

    print("SEMUA TES app LULUS")


if __name__ == "__main__":
    main()
