# Contexto del proyecto (leer siempre)

Proyecto final de FES (UAB, Telecos 2n curs): **mini-TCP**, transferència fiable de fitxers sobre un enllaç simulat amb pèrdues, amb finestra lliscant i control de congestió Reno (CUBIC com a ampliació). Projecte individual. Idioma amb l'usuari: castellà, explicacions simples.

## Regla d'or
L'usuari pot fer servir IA lliurement, però ha d'entendre i poder explicar TOT el codi. Mai escriguis un mòdul sencer d'una vegada: peces petites, explicades abans amb un exemple, i que l'usuari expliqui amb les seves paraules abans de continuar. Cada peça: una línia a `docs/AI_LOG.md` i un commit petit.

## Nivell de l'usuari
Ha vist el repo del professor fins a "excepcions": bàsics, control de flux, llistes, bucles, funcions, diccionaris, tuples, mòduls, excepcions. Sap una mica de POO d'anys anteriors. Encara NO ha vist: fitxers, classes (a fons), disseny POO, proves d'integració/unittest, sqlite. Evita usar el que encara no ha vist sense explicar-ho primer.

## Ordre de construcció (per capes, cada una deixa el programa funcionant)
0. `minitcp/packet.py`: paquet (seq, dades, checksum) i verificació
1. `minitcp/link.py`: enllaç amb pèrdua i retard, llavor aleatòria fixa
2. Parada i espera (stop-and-wait): emissor, receptor, ACK, temporitzador
3. Finestra lliscant
4. Reno (`minitcp/congestion/`): arrencada lenta, increment additiu, divisió per 2 en pèrdua
5. JSON d'entrada, CSV de sortida, excepcions per validar
6. Proves `unittest`
7. Ampliacions només si el MVP funciona: CUBIC, dos fluxos (índex de Jain), SQLite, demo amb imatge BMP

Si una capa s'endarrereix, es retalla la següent, mai el MVP.

## Requisits FES
Python; programació estructurada; mòduls; classes/objectes; estructures de dades; algorisme que simula; control d'entrades incorrectes; proves; lectura/escriptura de dades (CSV/JSON/SQLite); tema de telecomunicacions; MVP.

## Dates
L2 4/12/2026 (disseny) · L3 18/12/2026 (transferència completa en simulació + primeres proves) · Final 7/1/2027 12:00 (repo + PDF 6-10 pàgs + vídeo 5-7 min).

## Estat
Actualitzat 27/11/2026.
- Capa 0 (`packet.py`) feta: `calcular_checksum`, `Paquet` amb validació, `es_valid`, `a_bytes`, `des_de_bytes`. Decisions a `docs/DECISIONS.md`, apunts de proves a `docs/NOTES_MEMORIA.md`.
- Capa 1 (`link.py`) en curs: `Enllac` amb pèrdua (`prob_perdua`, generador propi `rng` amb llavor) i `transmet`. L'usuari encara ha d'explicar què és `rng` i com funciona `transmet`. Falten: corrupció de bytes i retard.
- `tests/test_packet.py` existeix (22 proves) però l'usuari ha decidit no incorporar-lo de moment: no fer-ne commit sense preguntar. Les proves `unittest` són requisit FES (capa 6).
- Sense commit des de l'esquelet: l'usuari el farà quan vulgui. Falta entrada d'`AI_LOG.md` per a `link.py` i per als tests.
