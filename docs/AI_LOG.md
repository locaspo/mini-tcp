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
