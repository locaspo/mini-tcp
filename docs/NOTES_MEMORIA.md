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

## Idees per explicar a la memòria

- Per què el checksum guardat no s'ha de recalcular en reconstruir el paquet (veure `DECISIONS.md`, apartat 2): és el que dóna sentit a `es_valid()`.
- Per què el format porta un camp de longitud: no hi ha capa IP.
- Limitacions del checksum d'1 byte i possibles millores (CRC32 o 2 bytes).
- Comparació amb TCP real (taula a `DECISIONS.md`).
