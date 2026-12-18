"""Quadern de proves personal. Executar amb: python prova.py"""

from minitcp.simulator import simula

dades = b"Hola, aixo es una prova de mini-TCP! " * 10

for perdua, corrupcio in [(0.0, 0.0), (0.3, 0.0), (0.2, 0.2)]:
    resultat, enviaments, temps = simula(dades, 10, perdua, corrupcio, 42)
    print(perdua, corrupcio, resultat == dades, enviaments, round(temps, 2))
