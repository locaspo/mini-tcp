"""Receptor: reordena, envia ACK i reconstrueix el fitxer."""

from minitcp.packet import Paquet, a_bytes, des_de_bytes


class Receptor:
    def __init__(self):
        self.esperat = 0 
        self.dades_rebudes = []


    def rep(self, octets):
        try:
            p = des_de_bytes(octets)
       
        except ValueError:
            return None
        
        if not p.es_valid():
            return None

        if p.seq > self.esperat:
            return None
        
        if p.seq == self.esperat:
            self.esperat = self.esperat + 1
            self.dades_rebudes.append(p.dades)

        return a_bytes(Paquet(p.seq, b""))

