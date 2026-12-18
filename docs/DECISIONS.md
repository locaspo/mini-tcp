# Decisions de disseny

Registre de les decisions preses durant el desenvolupament, amb el motiu i les limitacions conegudes. Serveix per a la memòria (apartat de disseny) i per preparar la defensa.

Última actualització: 17/12/2026 (apartat 5: error de checksum trobat a la transferència).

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
- **El checksum no cobreix `seq` ni la longitud:** si l'enllaç corromp un byte de la capçalera, `es_valid()` no ho nota. TCP real sí inclou la capçalera al checksum. **Això va causar un error real a la transferència; veure l'apartat 5.**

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

## 5. El checksum ha de cobrir `seq` (error trobat el 17/12/2026)

**Estat: decidit, pendent d'implementar a `packet.py`.** Quan es faci, actualitzar aquest apartat amb el resultat de les proves.

### Què va passar

Amb pèrdua i corrupció actives (`simula(dades, 4, 0.3, 0.2, seed=5)`), el fitxer rebut **no era idèntic a l'original**, tot i que el protocol de parada i espera semblava correcte. Un espia afegit al receptor va mostrar que el tros 61 es guardava com si fos el 62, amb `es_valid() = True`.

### Causa

El checksum només es calculava sobre `dades` (apartat 2), així que `seq` quedava sense protecció. Seqüència de l'error:

1. L'emissor envia el tros 61. El receptor el guarda (`esperat` passa a 62) i respon amb ACK 61.
2. L'ACK es perd. L'emissor reenvia el tros 61.
3. L'enllaç corromp el byte baix de `seq`: de 61 a 62. Les dades no canvien, així que el checksum encara quadra.
4. El receptor veu `seq == esperat` i guarda les dades del tros 61 com si fossin el 62.

Cal que es donin tres coses a la vegada: un ACK perdut, una retransmissió i una corrupció que deixi `seq` just igual al que el receptor espera. Per això només apareix amb probabilitats altes.

### Decisió

El checksum es calcula sobre `seq` (4 bytes, `struct.pack(">I", seq)`) **més** les dades. Es fa amb una funció auxiliar que es fa servir tant a `Paquet.__init__` com a `es_valid()`, perquè els dos càlculs siguin sempre idèntics. `calcular_checksum(dades)` no canvia.

### Per què no una altra solució

- **Només comprovar `seq` al receptor:** no n'hi ha prou, el receptor no té manera de saber que aquell `seq` és fals.
- **CRC32 (4 bytes):** detectaria més errors, però canvia el format de la capçalera i no s'ha vist al curs. Queda com a ampliació (veure més avall).
- **Cobrir també la longitud:** de moment no cal. Si la longitud puja, `des_de_bytes` llança `ValueError` perquè falten bytes. Si baixa, les dades queden tallades, la suma canvia i `es_valid()` ho detecta (llevat del cas molt rar que els bytes que sobren sumin 0 mòdul 256).

### Límit que es manté

Una suma mòdul 256 detecta sempre un canvi d'un sol byte de +1 (el nostre enllaç només fa això), però un error aleatori qualsevol té 1 possibilitat entre 256 de passar. Veure apartat 2.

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

## Checksum inclou el número de seqüència (18/12/26)
Una prova de simulació va mostrar que, si el checksum només cobreix les dades, un `seq` corromput passa la verificació i es pot acceptar un tros al lloc equivocat (o un ACK que no toca). Ara el checksum suma també els 4 bytes de `seq`. Segueix sent una suma mòdul 256, simple i amb limitacions (no detecta tots els errors de múltiples bytes); és una limitació coneguda a esmentar a la memòria.
