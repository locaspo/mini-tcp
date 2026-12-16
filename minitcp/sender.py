"""Emissor: finestra, temporitzador i retransmissió."""
from minitcp.packet import Paquet, a_bytes, des_de_bytes


def trocejar(dades, mida):
    trossos = []
    for i in range(0, len(dades), mida):
        trossos.append(dades[i: i + mida])

    return trossos


class Emissor:
    def __init__(self, dades, mida):
        self.trossos = trocejar(dades, mida)
        self.seq = 0 

    def ha_acabat(self):
        return self.seq >= len(self.trossos)
            
    def paquet_a_enviar(self):
        return a_bytes(Paquet(self.seq, self.trossos[self.seq]))

    def rep_ack(self, octets):
        if octets is None:
            return 
       
        try:
            p = des_de_bytes(octets)
        except ValueError:
            return

        if p.es_valid() and p.seq == self.seq:
            self.seq = self.seq + 1
        