import contextlib
import io
import unittest
from unittest.mock import patch

from kalkulator import main
from operasi import bagi, kali, kurang, tambah


class MenuTests(unittest.TestCase):
    def jalankan(self, masukan):
        output = io.StringIO()
        with patch("builtins.input", side_effect=masukan), contextlib.redirect_stdout(output):
            main()
        return output.getvalue()

    def test_keluar(self):
        self.assertIn("Sampai jumpa.", self.jalankan(["0"]))

    def test_pilihan_tidak_dikenal(self):
        output = self.jalankan(["x", "0"])
        self.assertIn("Pilihan tidak tersedia.", output)
        self.assertIn("Sampai jumpa.", output)

    def test_eof_menutup_dengan_pesan(self):
        self.assertIn("Input dihentikan.", self.jalankan([EOFError]))

    def test_tambah_kurang_interaktif(self):
        output = self.jalankan(["1", "2.5", "-1", "2", "7", "4", "0"])
        self.assertIn("Hasil Tambah: 1.5", output)
        self.assertIn("Hasil Kurang: 3.0", output)

    def test_pembagi_nol_tidak_menutup_menu(self):
        output = self.jalankan(["4", "5", "0", "3", "-2", "3", "0"])
        self.assertIn("Error: Pembagi tidak boleh nol.", output)
        self.assertIn("Hasil Kali: -6.0", output)
        self.assertIn("Sampai jumpa.", output)

    def test_validasi_mengulang_input(self):
        output = self.jalankan(["1", "abc", "nan", "inf", "1e999", "2", "", "3", "0"])
        self.assertIn("Input harus berupa angka.", output)
        self.assertIn("Angka harus bernilai terbatas", output)
        self.assertIn("Hasil Tambah: 5.0", output)

    def test_overflow_dilaporkan(self):
        output = self.jalankan(["3", "1e308", "1e308", "0"])
        self.assertIn("Error: Hasil di luar rentang", output)
        self.assertNotIn("Hasil Kali:", output)

    def test_interupsi_saat_operand(self):
        self.assertIn("Input dihentikan.", self.jalankan(["1", KeyboardInterrupt]))


class OperasiTests(unittest.TestCase):
    def test_tambah_kurang_negatif_desimal(self):
        self.assertEqual(tambah(-2, 0.5), -1.5)
        self.assertEqual(kurang(-2, -5), 3)

    def test_kali_bagi_dan_nol(self):
        self.assertEqual(kali(-2, 0.5), -1)
        self.assertEqual(bagi(7, 2), 3.5)
        with self.assertRaisesRegex(ValueError, "Pembagi tidak boleh nol"):
            bagi(1, 0)


if __name__ == "__main__":
    unittest.main()
