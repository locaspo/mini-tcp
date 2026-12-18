import unittest

from minitcp.packet import Paquet, calcular_checksum, a_bytes, des_de_bytes


class TestChecksum(unittest.TestCase):
    def test_hola(self):
        self.assertEqual(calcular_checksum(b"Hola"), 132)

    def test_dades_canviades(self):
        self.assertEqual(calcular_checksum(b"Hula"), 138)

    def test_buit(self):
        self.assertEqual(calcular_checksum(b""), 0)

    def test_modul_256(self):
        # 255 + 255 = 510, i 510 % 256 = 254
        self.assertEqual(calcular_checksum(b"\xff\xff"), 254)

    def test_limitacio_intercanvi_no_es_detecta(self):
        # Limitació coneguda (docs/DECISIONS.md): la suma no depèn de l'ordre.
        self.assertEqual(calcular_checksum(b"Hola"), calcular_checksum(b"Hoal"))


class TestPaquet(unittest.TestCase):
    def test_paquet_correcte_es_valid(self):
        p = Paquet(0, b"Hola")
        self.assertTrue(p.es_valid())

    def test_guarda_seq_dades_i_checksum(self):
        p = Paquet(7, b"Hola")
        self.assertEqual(p.seq, 7)
        self.assertEqual(p.dades, b"Hola")
        self.assertEqual(p.checksum, 132 + 7)  # dades (132) + bytes del seq (7)

    def test_dades_modificades_no_es_valid(self):
        p = Paquet(0, b"Hola")
        p.dades = b"Hula"
        self.assertFalse(p.es_valid())

    def test_checksum_no_canvia_si_canvien_les_dades(self):
        p = Paquet(0, b"Hola")
        p.dades = b"Hula"
        self.assertEqual(p.checksum, 132)

    def test_seq_modificat_no_es_valid(self):
        p = Paquet(7, b"Hola")
        p.seq = 8
        self.assertFalse(p.es_valid())

    def test_dades_text_dona_typeerror(self):
        with self.assertRaises(TypeError):
            Paquet(0, "Hola")

    def test_seq_text_dona_typeerror(self):
        with self.assertRaises(TypeError):
            Paquet("a", b"x")

    def test_seq_negatiu_dona_valueerror(self):
        with self.assertRaises(ValueError):
            Paquet(-5, b"x")

    def test_seq_massa_gran_dona_valueerror(self):
        with self.assertRaises(ValueError):
            Paquet(2 ** 32, b"x")

    def test_dades_massa_grans_dona_valueerror(self):
        with self.assertRaises(ValueError):
            Paquet(0, b"x" * 70000)

    def test_limits_acceptats(self):
        Paquet(2 ** 32 - 1, b"")
        Paquet(0, b"x" * (2 ** 16 - 1))


class TestBytes(unittest.TestCase):
    def test_mida_capcalera_mes_dades(self):
        octets = a_bytes(Paquet(7, b"Hola"))
        self.assertEqual(len(octets), 11)

    def test_ida_i_volta(self):
        q = des_de_bytes(a_bytes(Paquet(7, b"Hola")))
        self.assertEqual(q.seq, 7)
        self.assertEqual(q.dades, b"Hola")
        self.assertTrue(q.es_valid())

    def test_ida_i_volta_dades_buides(self):
        q = des_de_bytes(a_bytes(Paquet(0, b"")))
        self.assertEqual(q.dades, b"")
        self.assertTrue(q.es_valid())

    def test_corrupcio_es_detecta(self):
        octets = a_bytes(Paquet(7, b"Hola"))
        dolent = octets[:-1] + b"?"
        q = des_de_bytes(dolent)
        self.assertEqual(q.dades, b"Hol?")
        self.assertEqual(q.checksum, 132 + 7)  # el de l'emissor, no el recalculat
        self.assertFalse(q.es_valid())

    def test_massa_curt_dona_valueerror(self):
        with self.assertRaises(ValueError):
            des_de_bytes(b"\x00\x01")

    def test_falten_dades_dona_valueerror(self):
        octets = a_bytes(Paquet(7, b"Hola"))
        with self.assertRaises(ValueError):
            des_de_bytes(octets[:-2])

    def test_bytes_sobrants_s_ignoren(self):
        # Decisió provisional (docs/DECISIONS.md): els sobrants no són error.
        octets = a_bytes(Paquet(7, b"Hola")) + b"basura"
        q = des_de_bytes(octets)
        self.assertEqual(q.dades, b"Hola")


if __name__ == "__main__":
    unittest.main()
