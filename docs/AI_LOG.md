# Registre d'ús de la IA

Una entrada per peça. Serveix per declarar l'ús de la IA a la memòria i per preparar la defensa.

Plantilla (copia i enganxa a sota per cada peça nova):

```
## DD/MM/AA · nom de la peça (fitxer)
- IA: què m'ha proposat o explicat
- Jo: què he entès, què he escrit jo, què he canviat
- Prova: com ho he comprovat i què ha sortit
```

---

## 27/11/26 

## calcular_checksum (packet.py)
- IA: va escriure la funció i va explicar la diferència entre `bytes` i `str`.
- Jo: calcular_checksum(dades) rep un paràmetre de tipus bytes; amb un simple bucle for podem calcular el valor numèric del missatge. Li fem mod 256 perquè càpiga en un byte i el resultat serà el checksum.
- Prova: `b"Hola"` → 132, `b"Hula"` → 138.

## classe Paquet (packet.py)
- IA: va explicar què és una classe, `self` i la diferència entre `dades` i `self.dades`.
- Jo: He fet la classe Paquet que conté: seq, dades. Calcula el checksum de les dades, els guarda a self i es comprova si coincideix amb el mètode es_valid. El self.checksum es calcula només quan creem el paquet ( p = Paquet(0, b"...") ), així si després modifiquem les dades ( p.dades(b("...")) ) es comproven els difierents checksums, convé que self.checksum no canvii.
- Prova: `Paquet(0, b"Hola").es_valid()` → True; després de fer `p.dades = b"Hula"` → False.

## a_bytes (packet.py)
- IA: va explicar què fa `struct.pack`, el format `">IBH"` (7 bytes de capçalera) i per què el paquet s'ha de convertir en bytes per passar per l'enllaç.
- Jo: he escrit `a_bytes(paquet)` a mà amb `struct.pack(">IBH", seq, checksum, len(dades))`. Al principi no hi vaig afegir les dades darrere de la capçalera (només sortien 7 bytes) i la IA m'ho va corregir: calia fer `+ paquet.dades`. `len(dades)` dóna 4 perquè compta els elements d'un `bytes`, que són nombres, un per byte. `paquet` és un objecte `Paquet` ja creat, per això puc llegir `paquet.seq`, etc.
- Prova: `a_bytes(Paquet(7, b"Hola"))` → 11 bytes (7 de capçalera + 4 de dades).

## des_de_bytes (packet.py)
- IA: va explicar `struct.unpack`, els talls de `bytes` (`octets[7:7+longitud]`) i el motiu de sobreescriure el checksum. Va escriure els passos 5 i 6 (crear el `Paquet`, posar-li el checksum rebut i retornar-lo) a petició meva.
- Jo: he escrit jo els passos 1 a 4: comprovar que hi ha 7 bytes, separar la capçalera amb `unpack`, tallar les dades i comprovar `len(dades) < longitud`. Entenc que la variable `checksum` és el del paquet original (el de la capçalera) i que `Paquet(seq, dades)` en calcula un de nou amb les dades rebudes, que poden estar malmeses. Per això faig `p.checksum = checksum`: si no, `es_valid()` donaria sempre True.
- Prova: ida i volta de `Paquet(7, b"Hola")` → `7 b'Hola' True`; amb l'últim byte canviat per `?` → `b'Hol?' 132 False`; amb 2 bytes i amb 2 bytes de dades que falten → `ValueError` als dos casos.

## validació de init (Paquet)
- IA: va explicar `isinstance`, la diferència entre `TypeError` (tipus equivocat) i `ValueError` (tipus correcte però valor no vàlid) i va proposar els límits segons el format `">IBH"`: `seq` ≤ 2**32 - 1 i `len(dades)` ≤ 2**16 - 1. Després de revisar el meu codi va suggerir `isinstance` en lloc de `type(...) ==` i que els `elif`/`else` es podrien substituir per `if`; són detalls d'estil i vaig deixar el meu codi.
- Jo: he escrit  les comprovacions al principi de `__init__`, abans de guardar res: `dades` no és `bytes` (TypeError), `seq` no és `int` (TypeError), `seq` negatiu (ValueError), `seq` massa gran (ValueError) i `dades` massa grans (ValueError). L'ordre importa: la comprovació de tipus de `seq` va abans de `seq < 0`, perquè comparar un text amb un nombre donaria un altre error. Els límits venen del format: `seq` ocupa 4 bytes i la longitud 2; si se superen, `struct.pack` donaria un `struct.error` poc clar i lluny d'on és el problema.
- Prova: 7 casos amb `try/except`: dades en text → TypeError; seq `"a"` → TypeError; seq -5, seq 2**32 i 70000 bytes de dades → ValueError; `Paquet(0, b"Hola")` i `Paquet(2**32 - 1, b"")` (just al límit) → OK.

---

## 18/12/26 · Tancament de L3 amb ajuda de la IA (link, sender, receiver, simulator, proves)

Nota d'honestedat: les entrades de dalt estan escrites en el moment de cada peça. Aquestes de sota es redacten el dia 18/12/26, amb pressa abans del lliurament L3, i descriuen només el que consta al repositori. No hi ha dates inventades per a peces anteriors. Les explicacions "Jo:" d'aquestes entrades són esborranys redactats per la IA a petició meva (no vaig tenir temps de redactar-les a mà); abans de la defensa les reviso i les reescric amb les meves paraules.

## link.py (Enllac: pèrdua, corrupció, retard)
- IA: revisió del codi existent; no l'ha reescrit.
- Jo (esborrany redactat per la IA, a revisar): `rng` és un generador de nombres aleatoris propi de l'enllaç, creat amb `random.Random(seed)`. Com que té llavor, la mateixa llavor dona sempre la mateixa seqüència de pèrdues i corrupcions, i els experiments es poden repetir; a més, no depèn del `random` global. `transmet(octets)` fa tres sorteigs en ordre: el retard (`retard_base` + un tros aleatori fins a `variacio`), si es perd (si el nombre és menor que `prob_perdua` retorna `(None, None)`) i si es corromp (si és menor que `prob_corrupcio`, copia els bytes, tria una posició i li suma 1 mòdul 256). Sinó, lliura els octets tal qual amb el seu retard. El retard es calcula abans de decidir la pèrdua perquè així cada crida gasta sempre el mateix nombre de sorteigs de retard i la seqüència aleatòria és predictible.
- Prova: `tests/test_link.py` (5 proves: lliurament net, pèrdua total, corrupció total canvia exactament 1 byte, mateixa llavor = mateix resultat, paràmetres invàlids).

## sender.py, receiver.py, simulator.py (parada i espera amb temps simulat)
- IA: revisió del codi existent; no l'ha reescrit. El simulador és un bucle seqüencial amb rellotge acumulat, no una cua d'esdeveniments amb `heapq`; això és suficient per a parada i espera i es canviarà amb la finestra lliscant.
- Jo (esborrany redactat per la IA, a revisar): `Emissor` talla el fitxer en trossos (`trocejar`) i guarda a `self.seq` el número del tros que està esperant que li confirmin. `paquet_a_enviar` construeix el `Paquet` d'aquell tros i el passa a bytes. `rep_ack` ignora l'ACK si és `None` (s'ha perdut), si està trencat (`ValueError` en desfer-lo o `es_valid()` fals) o si el seu `seq` no és l'esperat; només si és vàlid i coincideix avança `self.seq`. Si no avança, el simulador torna a enviar el mateix tros: aquesta és la retransmissió. `Receptor` guarda `esperat`, el següent `seq` que necessita. Si el paquet és trencat, o `seq > esperat` (no pot ser, però s'ignora), no respon. Si `seq == esperat`, guarda les dades i avança. Si `seq < esperat` és un duplicat (l'ACK s'havia perdut): no guarda res però torna a enviar l'ACK, perquè l'emissor pugui avançar. L'ACK és un `Paquet` amb el mateix `seq` i dades buides.
- Jo (esborrany redactat per la IA, a revisar): `simula` crea emissor, receptor i dos enllaços (anada i tornada, amb llavors `seed` i `seed+1` perquè no repeteixin el mateix patró). En cada volta envia el tros actual per l'anada; si arriba, el receptor respon un ACK i aquest passa per la tornada; l'emissor el processa. Compta `enviaments` i un `temps` simulat: si l'ACK torna, suma el retard d'anada més el de tornada; si no, suma el `temporizador` (el temps que l'emissor espera abans de reenviar). Acaba quan l'emissor ha confirmat tots els trossos, i retorna les dades reconstruïdes, els enviaments i el temps.
- Prova: `prova.py` i `tests/test_simulator.py` (6 proves). Amb 370 bytes en trossos de 10: sense pèrdues 37 enviaments; amb pèrdua 0,3 → 63; amb pèrdua 0,2 i corrupció 0,2 → 91; el fitxer rebut és idèntic en tots.

## BUG trobat per les proves: el checksum no cobria `seq` (packet.py)
- IA: `test_diverses_llavors` va fallar: el fitxer rebut tenia un tros equivocat. Causa: la corrupció d'un byte del `seq` no es detectava (el checksum només sumava les dades), així un reenviament del tros n-1 corromput a `seq = n` s'acceptava com si fos el tros n. La IA ha canviat `calcular_checksum(dades, seq=0)` perquè sumi també els 4 bytes del `seq`, i `Paquet`/`es_valid` el criden amb `seq`. Amb `seq=0` el comportament antic no canvia.
- Jo (esborrany redactat per la IA, a revisar): el cas concret és aquest. L'emissor envia el tros 4, el receptor el rep i l'ACK es perd. L'emissor reenvia el tros 4 (el receptor ja espera el 5), però l'enllaç corromp el byte baix del `seq` i el 4 es converteix en 5. Com que el checksum només sumava les dades, el paquet semblava vàlid, i el receptor acceptava el contingut del tros 4 com si fos el 5: el fitxer quedava amb un tros repetit i un altre perdut. Ara el checksum suma també el `seq`, així aquesta alteració es detecta i el paquet es descarta.
- Prova: `tests/test_packet.py` ajustat (checksum de `Paquet(7, b"Hola")` ara és 139) i nova prova `test_seq_modificat_no_es_valid`. Les 34 proves passen, també amb 10 llavors.

## Resum de proves
- `python -m unittest discover -s tests` → 34 proves OK (packet 23, link 5, simulator 6).
