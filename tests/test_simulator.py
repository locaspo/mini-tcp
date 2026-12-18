import unittest

from minitcp.simulator import simula

DADES = b"Hola, aixo es una prova de mini-TCP! " * 10


class TestSimulador(unittest.TestCase):
    def test_sense_perdues_un_enviament_per_tros(self):
        resultat, enviaments, _ = simula(DADES, 10, 0.0, 0.0, 42)
        self.assertEqual(resultat, DADES)
        self.assertEqual(enviaments, 37)  # 370 bytes / 10

    def test_amb_perdues_arriba_igual(self):
        resultat, enviaments, _ = simula(DADES, 10, 0.3, 0.0, 42)
        self.assertEqual(resultat, DADES)
        self.assertGreater(enviaments, 37)

    def test_amb_perdues_i_corrupcio_arriba_igual(self):
        resultat, _, _ = simula(DADES, 10, 0.2, 0.2, 42)
        self.assertEqual(resultat, DADES)

    def test_diverses_llavors(self):
        for seed in range(10):
            resultat, _, _ = simula(DADES, 10, 0.25, 0.1, seed)
            self.assertEqual(resultat, DADES)

    def test_mateixa_llavor_es_reproduible(self):
        self.assertEqual(simula(DADES, 10, 0.3, 0.1, 5), simula(DADES, 10, 0.3, 0.1, 5))

    def test_mes_perdua_triga_mes(self):
        _, _, t_poca = simula(DADES, 10, 0.0, 0.0, 42)
        _, _, t_molta = simula(DADES, 10, 0.4, 0.0, 42)
        self.assertGreater(t_molta, t_poca)


if __name__ == "__main__":
    unittest.main()
