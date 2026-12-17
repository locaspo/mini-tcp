"""Enllaç simulat: probabilitat de pèrdua, retard i cua."""

import random 

class Enllac:
    def __init__ (self, prob_perdua, prob_corrupcio, seed, retard_base = 0.05, variacio = 0.02):
        if not 0 <= prob_perdua <= 1:
            raise ValueError("Error! Probabilitat de pèrdua fora de rang.")
        
        if not 0 <= prob_corrupcio <= 1:
            raise ValueError("Error! Probabilitat de corrupció fora de rang.")
       
        if retard_base < 0:
            raise ValueError("Error! Retard base negatiu.")

        if variacio < 0:
            raise ValueError("Error! Variació negativa.")
        
        self.prob_perdua = prob_perdua
        self.prob_corrupcio = prob_corrupcio 
        self.rng = random.Random(seed)
        self.retard_base = retard_base
        self.variacio = variacio 

    def transmet(self, octets):
        retard = self.retard_base + self.rng.random() * self.variacio
        num = self.rng.random()
        if num < self.prob_perdua:
            return None, None 

        num2 = self.rng.random()
        if num2 < self.prob_corrupcio:
            copia = bytearray(octets)
            pos = self.rng.randrange(len(copia))
            copia[pos] = (copia[pos] + 1) % 256

            return bytes(copia), retard 
        
        else:
            return octets, retard 

