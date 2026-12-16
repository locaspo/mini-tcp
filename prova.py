"""Quadern de proves personal. Executar amb: python prova.py"""

from minitcp.simulator import simula

dades = b"Hola, aixo es una prova de mini-TCP! " * 10
resultat, enviaments = simula(dades, 10, 0.0, 42)
print(resultat == dades, enviaments)       # True 38 (sin pérdidas: un envío por trozo)

resultat, enviaments = simula(dades, 10, 0.3, 42)
print(resultat == dades, enviaments)       # True, y más de 38 envíos