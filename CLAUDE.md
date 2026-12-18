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
Actualitzat 18/12/2026.
- Capes 0 i 1 fetes: `packet.py` (checksum inclou `seq`) i `link.py` (pèrdua, corrupció, retard, llavor).
- Capa 2 (parada i espera) funcionant a `sender.py`, `receiver.py`, `simulator.py` amb rellotge simulat simple (sense heapq). Transferència completa verificada amb pèrdua i corrupció.
- Proves `unittest` a `tests/` (34 OK): packet, link, simulator.
- Pendent per a la final: finestra lliscant, Reno, JSON/CSV, excepcions d'entrada, `main.py`, `metrics.py`.
- L'usuari ha d'omplir les línies "Jo:" pendents de `docs/AI_LOG.md` i poder explicar tot el codi.
