"""Loop principal de simulação e métricas."""

from typing import Dict
from conflict_detector import ConflictDetector
from atc import ATCController

class Simulation:
    def __init__(self, airspace):
        self.airspace = airspace
        self.detector = ConflictDetector(airspace)
        self.atc = ATCController(airspace)
        self.tick = 0
        self.metrics: Dict[str, int] = {"conflicts_detected": 0, "conflicts_resolved": 0, "atc_interventions": 0}

    def step(self):
        self.tick += 1
        conflicts = self.detector.detect_all()
        if conflicts:
            self.metrics["conflicts_detected"] += len(conflicts)
            for (id1, id2, k) in conflicts:
                a1 = self.airspace.agents.get(id1)
                a2 = self.airspace.agents.get(id2)
                if a1 is None or a2 is None:
                    continue
                prop1 = a1.propose_resolution(a2)
                prop2 = a2.propose_resolution(a1)
                if prop1.get("type") == "request_atc" or prop2.get("type") == "request_atc":
                    self.metrics["atc_interventions"] += 1
                    res1, res2 = self.atc.resolve(a1, a2)
                    a1.apply_resolution(res1)
                    a2.apply_resolution(res2)
                    self.metrics["conflicts_resolved"] += 1
                else:
                    if prop1.get("type") == "altitude" and prop2.get("type") == "altitude":
                        a1.apply_resolution(prop1)
                        a2.apply_resolution(prop2)
                        self.metrics["conflicts_resolved"] += 1
                    else:
                        self.metrics["atc_interventions"] += 1
                        res1, res2 = self.atc.resolve(a1, a2)
                        a1.apply_resolution(res1)
                        a2.apply_resolution(res2)
                        self.metrics["conflicts_resolved"] += 1

        for ag in list(self.airspace.agents.values()):
            ag.tick()

        for aid, ag in list(self.airspace.agents.items()):
            if ag.reached:
                self.airspace.unregister(aid)

    def run(self, max_ticks: int = 500):
        while self.tick < max_ticks and len(self.airspace.agents) > 0:
            self.step()
        return self.metrics
