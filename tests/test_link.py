import unittest

from minitcp.link import Enllac


class TestEnllac(unittest.TestCase):
    def test_sense_perdua_ni_corrupcio_lliura_igual(self):
        e = Enllac(0.0, 0.0, 1)
        octets, retard = e.transmet(b"Hola")
        self.assertEqual(octets, b"Hola")
        self.assertGreaterEqual(retard, 0.05)

    def test_perdua_total_no_lliura_res(self):
        e = Enllac(1.0, 0.0, 1)
        self.assertEqual(e.transmet(b"Hola"), (None, None))

    def test_corrupcio_total_canvia_un_byte(self):
        e = Enllac(0.0, 1.0, 1)
        octets, _ = e.transmet(b"Hola")
        self.assertEqual(len(octets), 4)
        diferents = sum(1 for a, b in zip(octets, b"Hola") if a != b)
        self.assertEqual(diferents, 1)

    def test_mateixa_llavor_mateix_resultat(self):
        a = Enllac(0.5, 0.5, 7)
        b = Enllac(0.5, 0.5, 7)
        for _ in range(20):
            self.assertEqual(a.transmet(b"abcdef"), b.transmet(b"abcdef"))

    def test_parametres_incorrectes(self):
        with self.assertRaises(ValueError):
            Enllac(1.5, 0.0, 1)
        with self.assertRaises(ValueError):
            Enllac(0.0, -0.1, 1)
        with self.assertRaises(ValueError):
            Enllac(0.0, 0.0, 1, retard_base=-1)


if __name__ == "__main__":
    unittest.main()
