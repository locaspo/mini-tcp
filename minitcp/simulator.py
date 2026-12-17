"""Simulador per esdeveniments amb temps simulat (heapq)."""
from minitcp.sender import Emissor 
from minitcp.receiver import Receptor
from minitcp.link import Enllac


def simula(dades, mida, prob_perdua, prob_corrupcio, seed, temporizador=0.3):
    emissor = Emissor(dades, mida)
    receptor = Receptor()
    anada = Enllac(prob_perdua, prob_corrupcio, seed)
    tornada = Enllac(prob_perdua, prob_corrupcio, seed + 1) 

    enviaments = 0
    temps = 0

    while not emissor.ha_acabat():
        octets = emissor.paquet_a_enviar()
        enviaments = enviaments + 1
        arribat, retard_anada = anada.transmet(octets)
        ack = None

        if arribat is not None:
            ack_octets = receptor.rep(arribat)
            if ack_octets is not None:
                ack, retard_tornada = tornada.transmet(ack_octets)
        emissor.rep_ack(ack)

        if ack is not None:
            temps = temps + retard_anada + retard_tornada
        else:
            temps = temps + temporizador 
    return b"".join(receptor.dades_rebudes), enviaments, temps


    
 