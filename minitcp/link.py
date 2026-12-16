"""Enllaç simulat: probabilitat de pèrdua, retard i cua."""

import random 

class Enllac:
    def __init__ (self, prob_perdua, seed):
        if not 0 <= prob_perdua <= 1:
            raise ValueError("Error! Probabilitat de pèrdua fora de rang.")
        
        self.prob_perdua = prob_perdua
        self.rng = random.Random(seed)

    def transmet(self, octets):
        num = self.rng.random()
        if num < self.prob_perdua:
            return None 
        else:
            return octets 


        