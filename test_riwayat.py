import contextlib
import io
import unittest
from unittest.mock import patch

from kalkulator import main


class RiwayatTests(unittest.TestCase):
    def jalankan(self, masukan):
        output = io.StringIO()
        with patch("builtins.input", side_effect=masukan), contextlib.redirect_stdout(output):
            main()
        return output.getvalue()

    def test_kosong_dan_urutan_hasil(self):
        output = self.jalankan(["5", "1", "2", "3", "2", "8", "1", "5", "0"])
        self.assertIn("Riwayat masih kosong.", output)
        self.assertIn("1. Tambah(2.0, 3.0) = 5.0", output)
        self.assertIn("2. Kurang(8.0, 1.0) = 7.0", output)

    def test_error_tidak_dicatat(self):
        output = self.jalankan(["4", "1", "0", "5", "0"])
        self.assertIn("Riwayat masih kosong.", output)

    def test_overflow_tidak_dicatat_setelah_integrasi(self):
        output = self.jalankan(["3", "1e308", "1e308", "5", "0"])
        self.assertIn("Error: Hasil di luar rentang", output)
        self.assertIn("Riwayat masih kosong.", output)

    def test_riwayat_tidak_bocor_antar_sesi(self):
        self.jalankan(["1", "1", "1", "0"])
        self.assertIn("Riwayat masih kosong.", self.jalankan(["5", "0"]))


if __name__ == "__main__":
    unittest.main()
