# Com treballem

Regla d'or: la IA es pot fer servir lliurement, però no entra al repositori cap línia que no sàpiga explicar.

## Cicle per a cada peça

1. **Entendre**: explico amb les meves paraules què ha de fer la peça i per què.
2. **Escriure**: la IA proposa codi petit (una funció o classe, no un mòdul sencer).
3. **Llegir**: miro el codi línia a línia; si no entenc una línia, la pregunto abans de continuar.
4. **Provar**: escric o executo una prova petita (`unittest`) que ho demostri.
5. **Explicar**: ho resumeixo en 2-3 línies a `docs/AI_LOG.md`.
6. **Commit**: un commit petit amb missatge clar.

## Ordre de construcció (per capes)

0. `packet.py`: paquet + checksum
1. `link.py`: enllaç amb pèrdua i retard (amb llavor fixa)
2. Stop-and-wait: un paquet, un ACK, temporitzador
3. Finestra lliscant
4. Reno (`congestion/`)
5. JSON d'entrada, CSV de sortida, excepcions
6. Ampliacions (només si el MVP funciona i està provat): CUBIC, dos fluxos, SQLite, imatge BMP

Si una capa s'endarrereix, es retalla la següent, mai el MVP.

## Dates

- L2: 4 des 2026
- L3: 18 des 2026
- Final: 7 gen 2027, 12:00 (codi + PDF de 6-10 pàgines + vídeo de 5-7 min)
