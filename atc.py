"""Controlador central (ATC) com lógica simples de resolução."""

from typing import Tuple
from agent import AircraftAgent, euclid_dist

class ATCController:
    def __init__(self, airspace):
        self.airspace = airspace
        self.log = []

    def resolve(self, a1: AircraftAgent, a2: AircraftAgent):
        def eta(agent: AircraftAgent):
            wp = agent.current_waypoint()
            if wp is None:
                return 0.0
            return euclid_dist(agent.pos, wp)

        eta1 = eta(a1)
        eta2 = eta(a2)
        if eta1 <= eta2:
            self.log.append(f"ATC: {a1.id} mantém; {a2.id} ajusta")
            res1 = {"type": "maintain"}
            dz = 1 if a2.pos[2] + 1 <= 10 else -1
            res2 = {"type": "altitude", "dz": dz}
        else:
            self.log.append(f"ATC: {a2.id} mantém; {a1.id} ajusta")
            res2 = {"type": "maintain"}
            dz = 1 if a1.pos[2] + 1 <= 10 else -1
            res1 = {"type": "altitude", "dz": dz}
        return res1, res2
