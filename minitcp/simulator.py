"""Simulador per esdeveniments amb temps simulat (heapq)."""
from minitcp.sender import Emissor 
from minitcp.receiver import Receptor
from minitcp.link import Enllac


def simula(dades, mida, prob_perdua, seed):
    emissor = Emissor(dades, mida)
    receptor = Receptor()
    anada = Enllac(prob_perdua, seed)
    tornada = Enllac(prob_perdua, seed + 1)

    enviaments = 0
    while not emissor.ha_acabat():
        octets = emissor.paquet_a_enviar()
        enviaments = enviaments + 1
        arribat = anada.transmet(octets)
        ack = None
        if arribat is not None:
            ack_octets = receptor.rep(arribat)
            if ack_octets is not None:
                ack = tornada.transmet(ack_octets)
        emissor.rep_ack(ack)

    return b"".join(receptor.dades_rebudes), enviaments 


    
 