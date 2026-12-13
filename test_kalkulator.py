import contextlib
import io
import unittest
from unittest.mock import patch

from kalkulator import main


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


if __name__ == "__main__":
    unittest.main()
