# mini-TCP

Laboratori de transport fiable i control de congestió en Python (projecte final de FES, UAB).

Transfereix fitxers sobre un enllaç simulat amb pèrdues i retard, amb finestra lliscant i control de congestió (Reno; CUBIC com a ampliació).

## Estat

- [ ] Capa 0: paquet + checksum
- [ ] Capa 1: enllaç simulat (pèrdua, retard, llavor aleatòria)
- [ ] Capa 2: parada i espera (stop-and-wait)
- [ ] Capa 3: finestra lliscant
- [ ] Capa 4: Reno
- [ ] Capa 5: JSON d'entrada, CSV de sortida, validació
- [ ] Ampliacions: CUBIC, dos fluxos, SQLite, demo amb imatge

## Com executar

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m unittest discover tests
```

## Estructura

Veure `docs/WORKFLOW.md`.
