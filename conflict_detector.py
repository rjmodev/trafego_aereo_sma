"""Detecta conflitos com lookahead discreto."""

import math
from typing import List, Tuple

class ConflictDetector:
    def __init__(self, airspace, lookahead: int = 5, d_hmin: float = 2.0, d_vmin: float = 1.0):
        self.airspace = airspace
        self.lookahead = lookahead
        self.d_hmin = d_hmin
        self.d_vmin = d_vmin

    def detect_all(self) -> List[Tuple[str, str, int]]:
        ids = list(self.airspace.agents.keys())
        conflicts = []
        for i in range(len(ids)):
            for j in range(i+1, len(ids)):
                a = self.airspace.agents[ids[i]]
                b = self.airspace.agents[ids[j]]
                for k in range(1, self.lookahead+1):
                    pi = a.predict_pos(k)
                    pj = b.predict_pos(k)
                    horiz = math.hypot(pi[0]-pj[0], pi[1]-pj[1])
                    vert = abs(pi[2]-pj[2])
                    if horiz < self.d_hmin and vert < self.d_vmin:
                        conflicts.append((a.id, b.id, k))
                        break
        return conflicts
