"""Paquet amb número de seqüència, dades i checksum."""

import struct


def calcular_checksum(dades):
    """Suma tots els bytes de `dades` i es queda amb el resultat mòdul 256."""
    total = 0
    for byte in dades:
        total = total + byte
    return total % 256


class Paquet:
    def __init__(self, seq, dades):
        if not type(dades) == bytes:
            raise TypeError("Error! Dades en format incorrecte.")
        elif not type(seq) == int:
            raise TypeError("Error! Seq en format incorrecte.")
        elif seq < 0:
            raise ValueError("Error! Seq negatiu.")
        elif seq > 2 ** 32 - 1:
            raise ValueError("Error! Seq massa gran.")
        elif len(dades) > 2 ** 16 - 1:
            raise ValueError("Error! Dades massa gran.")
        else: 
            self.seq = seq
            self.dades = dades
            self.checksum = calcular_checksum(dades)

    def es_valid(self):
        return self.checksum == calcular_checksum(self.dades)


def a_bytes(paquet):
    return struct.pack(">IBH", paquet.seq, paquet.checksum, len(paquet.dades)) + paquet.dades


def des_de_bytes(octets):
    if len(octets) < struct.calcsize(">IBH"):
        raise ValueError("Error! Incompleta.")

    seq, checksum, longitud = struct.unpack(">IBH", octets[:7])
    dades = octets[7: 7 + longitud]

    if len(dades) < longitud:
        raise ValueError("Error! Longitud de les dades no coincideix.")

    p = Paquet(seq, dades)
    p.checksum = checksum
    return p





