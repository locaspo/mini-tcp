# Notes per a la memòria (PDF)

Material en brut per quan s'escrigui la memòria. No és text final.

## Proves de la capa 0 (`packet.py`), fetes a mà el 27/11/2026

Executades des de la terminal amb `python -c`. Hi ha una versió automatitzada a `tests/test_packet.py` (22 proves `unittest`, no incorporada al repo de moment).

| Prova | Entrada | Resultat esperat | Resultat |
| --- | --- | --- | --- |
| Checksum correcte | `b"Hola"` | 132 | OK |
| Checksum amb dada canviada | `b"Hula"` | 138 | OK |
| Checksum de bytes buit | `b""` | 0 | OK |
| Mòdul 256 | `b"\xff\xff"` | 254 (510 % 256) | OK |
| Limitació: intercanvi de lletres | `b"Hola"` vs `b"Hoal"` | mateix checksum (no es detecta) | OK, limitació coneguda |
| Paquet nou és vàlid | `Paquet(0, b"Hola").es_valid()` | True | OK |
| Dades modificades | `p.dades = b"Hula"` | `es_valid()` False | OK |
| Checksum no canvia amb les dades | `p.checksum` després de modificar | 132 | OK |
| `a_bytes` | `Paquet(7, b"Hola")` | 11 bytes (7 + 4) | OK |
| Anada i tornada | `des_de_bytes(a_bytes(p))` | mateix seq i dades, vàlid | OK |
| Corrupció detectada | últim byte canviat per `?` | dades `b"Hol?"`, checksum 132, `es_valid()` False | OK |
| Massa curt | `b"\x00\x01"` | `ValueError` | OK |
| Falten dades | paquet tallat 2 bytes | `ValueError` | OK |
| Dades en text | `Paquet(0, "Hola")` | `TypeError` | OK |
| Seq no enter | `Paquet("a", b"x")` | `TypeError` | OK |
| Seq negatiu | `Paquet(-5, b"x")` | `ValueError` | OK |
| Seq massa gran | `Paquet(2**32, b"x")` | `ValueError` | OK |
| Dades massa grans | `Paquet(0, b"x" * 70000)` | `ValueError` | OK |
| Límits acceptats | `seq = 2**32 - 1`, 65.535 bytes de dades | cap error | OK |
| Bytes sobrants | paquet + `b"basura"` | s'ignoren (decisió provisional) | OK |

## Error trobat a la transferència (17/12/2026): bon exemple per a la memòria i el vídeo

Històries com aquesta són les que més val la pena explicar: mostren que les proves serveixen i que s'ha entès el protocol.

**Símptoma.** Amb `simula(b"hola mundo" * 50, 4, p, c, seed=5)`:

| Pèrdua | Corrupció | Fitxer idèntic? | Enviaments |
| --- | --- | --- | --- |
| 0.0 | 0.0 | Sí | 125 |
| 0.1 | 0.1 | Sí | 189 |
| 0.3 | 0.2 | **No** | 491 |
| 0.5 | 0.3 | **No** | 1038 |

Amb poca pèrdua tot anava bé, per això el fallo no es veia amb proves simples.

**Com es va trobar.** Es va fer un espia temporal sobre `Receptor.rep` (substituint el mètode des de fora, sense tocar el codi): cada cop que el receptor guardava un tros nou, comparava les dades amb el tros original que tocava. Va saltar al tros 62: guardat `b' mun'`, esperat `b'doho'`, amb `seq = 62` i `es_valid() = True`. `b' mun'` és en realitat el tros 61. Això va portar a mirar què passa amb `seq`.

**Causa i decisió.** Veure `DECISIONS.md`, apartat 5. Resum: el checksum no cobria `seq`; una retransmissió amb `seq` corromput (de 61 a 62) va ser acceptada pel receptor com a tros nou.

**Què explicar a la defensa:**
- Per què no es veia amb poca pèrdua (calen tres coses alhora: ACK perdut, retransmissió i corrupció que deixi el `seq` just com l'esperat).
- Per què TCP real cobreix la capçalera amb el checksum.
- Que la solució és una peça petita, però necessitava una prova amb pèrdua i corrupció altes i comparar el fitxer sencer.

**Pendent:** després d'arreglar-ho, repetir la taula de dalt i posar-hi els resultats nous. Convertir-ho en una prova `unittest` de transferència amb pèrdua 0.3 i corrupció 0.2 (capa 6).

## Idees per explicar a la memòria

- Per què el checksum guardat no s'ha de recalcular en reconstruir el paquet (veure `DECISIONS.md`, apartat 2): és el que dóna sentit a `es_valid()`.
- Per què el format porta un camp de longitud: no hi ha capa IP.
- Limitacions del checksum d'1 byte i possibles millores (CRC32 o 2 bytes).
- Comparació amb TCP real (taula a `DECISIONS.md`).
