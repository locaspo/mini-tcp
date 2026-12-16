# Decisions de disseny

Registre de les decisions preses durant el desenvolupament, amb el motiu i les limitacions conegudes. Serveix per a la memòria (apartat de disseny) i per preparar la defensa.

Última actualització: 27/11/2026 (capa 0, `minitcp/packet.py`).

---

## 1. Format del paquet (capa 0)

El paquet es converteix a bytes abans de passar per l'enllaç (`a_bytes`) i es reconstrueix a l'altre costat (`des_de_bytes`). L'enllaç no veu objectes `Paquet`, només bytes.

Format: `struct` amb `">IBH"`, capçalera de **7 bytes** seguida de les dades.

| Camp | Bytes | Lletra | Valors | Per què |
| --- | --- | --- | --- | --- |
| `seq` | 4 | `I` | 0 a 4.294.967.295 | Creix amb cada paquet, necessita marge. Amb 1 byte només hi hauria 256 números i es repetirien en fitxers grans |
| `checksum` | 1 | `B` | 0 a 255 | Resum de mida fixa, no creix |
| longitud de dades | 2 | `H` | 0 a 65.535 | Quants bytes de dades porta un paquet |
| dades | variable | | | Bytes del fitxer |

`>` vol dir big-endian (ordre de xarxa, com `htonl`/`htons` en C).

Mida de la capçalera: `struct.calcsize(">IBH")` (= 7), no s'escriu el 7 a mà.

### Comparació amb TCP real

| | mini-TCP | TCP real |
| --- | --- | --- |
| `seq` | 4 bytes, numera **paquets** | 4 bytes (32 bits), numera **bytes** del flux |
| checksum | 1 byte, suma mòdul 256, només dades | 2 bytes (16 bits), complement a 1, cobreix capçalera i dades |
| longitud | 2 bytes dins la capçalera | No existeix: es calcula a partir de la longitud del paquet IP |

**Per què hi ha camp de longitud:** TCP no el necessita perquè la capa IP ja diu quant mesura el paquet. Nosaltres no tenim capa IP, només una fila de bytes, així que el receptor necessita saber on acaben les dades. Per això l'afegim a la capçalera.

---

## 2. Checksum

- Càlcul: suma de tots els bytes de `dades`, mòdul 256 (`calcular_checksum`).
- Es fa mòdul 256 perquè la suma pot ser enorme (1000 bytes de 255 sumen 255.000) i el camp és d'1 byte. El receptor fa el mateix càlcul, així que els dos valors són comparables.
- El checksum es calcula **una sola vegada**, a `__init__`, i es guarda a `self.checksum`. No s'actualitza si després es canvien les dades.
- **Per què no s'actualitza:** el valor guardat és el que l'emissor va calcular amb les dades bones. `es_valid()` el compara amb el recalculat sobre les dades actuals. Si s'actualitzés sol, coincidirien sempre i la corrupció passaria sense detectar-se.

### Reconstrucció a `des_de_bytes`

El constructor `Paquet(seq, dades)` calcula un checksum nou. Per això, en reconstruir cal **sobreescriure `paquet.checksum`** amb el que venia dins els bytes. Si no es fes, el checksum coincidiria sempre amb unes dades ja malmeses i la corrupció no es detectaria mai.

### Limitacions conegudes

- **Intercanvi de lletres no es detecta:** la suma no depèn de l'ordre (`b"Hola"` i `b"Hoal"` donen 132).
- **Només 256 valors possibles:** un error aleatori té 1 possibilitat entre 256 de passar sense detectar-se.
- **El checksum no cobreix `seq` ni la longitud:** si l'enllaç corromp un byte de la capçalera, `es_valid()` no ho nota. TCP real sí inclou la capçalera al checksum.

---

## 3. Lectura de bytes (`des_de_bytes`)

Errors que llança, tots `ValueError`:

1. Hi ha menys bytes que la capçalera (7): la capçalera és incompleta.
2. La capçalera és correcta però `len(dades) < longitud`: han faltat dades. Cal comprovar-ho explícitament perquè tallar amb `octets[7:7 + longitud]` no dóna error si no hi ha prou bytes, retorna el que hi hagi.

Decisions i limitacions:

- Si arriben **més** bytes dels esperats, els sobrants s'ignoren (no es considera error). Pendent de decidir si això ha de ser un error.
- El codi suposa que els 7 primers bytes són la capçalera. No pot detectar a qualsevol cost un paquet "tallat pel mig" (p. ex. 5 de capçalera + 3 de dades = 8 bytes, que passaria la primera comprovació). Ho assumim perquè l'enllaç simulat (`link.py`) només farà dues coses: **perdre el paquet sencer** o **canviar el valor d'algun byte** (mai canvia la mida).

---

## 4. Tipus de dades

- `dades` és sempre `bytes`, no `str`. El que enviarem és un fitxer (BMP, PDF...) i són bytes en brut.
- La longitud es calcula sempre sobre `bytes` (`len(dades)`), no sobre text, perquè un caràcter amb accent ocupa més d'un byte en UTF-8.

---

## Ampliacions possibles (si hi ha temps)

- Checksum de 2 bytes amb `% 65536` (format `">IHH"`, capçalera de 8 bytes), o bé CRC32. Detectaria molts més errors. Caldria tocar `calcular_checksum`, `a_bytes` i `des_de_bytes`.
- Fer que el checksum cobreixi també `seq` i la longitud.
- Tractar com a error els bytes sobrants a `des_de_bytes`.

## Pendent

- Validació d'entrades a `Paquet.__init__`: `TypeError` si `dades` no és `bytes` o `seq` no és `int`; `ValueError` si `seq` és negatiu. Afegir també els límits del format (`seq` ≤ 4.294.967.295, `len(dades)` ≤ 65.535), perquè `struct.pack` fallaria amb `struct.error` si se superen.
- Escriure `des_de_bytes` (en curs) i les proves de la capa 0.

## Canvis de decisió

- **Serialització a bytes:** primer es va valorar passar objectes `Paquet` directament per l'enllaç (més simple). Es va descartar i es manté el pla original: tot passa com a bytes pel cable.
