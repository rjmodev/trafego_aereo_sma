"""Definição da classe AircraftAgent e utilitários."""

from typing import List, Tuple, Optional, Dict
import math

Pos3D = Tuple[int, int, int]

# parâmetros globais
Z_MIN = 1
Z_MAX = 10


def euclid_dist(a: Pos3D, b: Pos3D) -> float:
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2 + (a[2]-b[2])**2)


class AircraftAgent:
    def __init__(self, aid: str, pos: Pos3D, route: List[Pos3D], speed: float = 1.0):
        self.id = aid
        self.pos = pos
        self.route = route[:]  # lista de waypoints (x,y,z)
        self.speed = speed
        self.plan: List[Pos3D] = []
        self.reached = False
        self.log: List[str] = []
        self.ticks = 0
        self.history: List[Pos3D] = [pos]

    def current_waypoint(self) -> Optional[Pos3D]:
        return self.route[0] if self.route else None

    def step_towards(self, target: Pos3D):
        if self.pos == target:
            return
        x, y, z = self.pos
        tx, ty, tz = target
        dx = tx - x
        dy = ty - y
        dz = tz - z
        nx = x + (1 if dx > 0 else (-1 if dx < 0 else 0))
        ny = y + (1 if dy > 0 else (-1 if dy < 0 else 0))
        nz = z + (1 if dz > 0 else (-1 if dz < 0 else 0))
        nz = max(Z_MIN, min(Z_MAX, nz))
        self.pos = (nx, ny, nz)
        self.history.append(self.pos)

    def predict_pos(self, k: int):
        pred = self.pos
        wp = self.current_waypoint()
        if wp is None:
            return pred
        x, y, z = pred
        for _ in range(k):
            if (x, y, z) == wp:
                break
            dx = wp[0] - x
            dy = wp[1] - y
            dz = wp[2] - z
            x += (1 if dx > 0 else (-1 if dx < 0 else 0))
            y += (1 if dy > 0 else (-1 if dy < 0 else 0))
            z += (1 if dz > 0 else (-1 if dz < 0 else 0))
            z = max(Z_MIN, min(Z_MAX, z))
        return (x, y, z)

    def tick(self):
        self.ticks += 1
        if self.plan:
            nextp = self.plan.pop(0)
            self.pos = nextp
            self.history.append(self.pos)
            self.log.append(f"Applied plan -> {nextp}")
            return
        wp = self.current_waypoint()
        if wp is None:
            self.reached = True
            return
        if self.pos == wp:
            self.route.pop(0)
            self.log.append(f"Reached waypoint {wp}")
            return
        self.step_towards(wp)

    def propose_resolution(self, other: 'AircraftAgent') -> Dict:
        myz = self.pos[2]
        if myz + 1 <= Z_MAX:
            return {"type": "altitude", "dz": 1}
        elif myz - 1 >= Z_MIN:
            return {"type": "altitude", "dz": -1}
        else:
            return {"type": "request_atc"}

    def apply_resolution(self, resolution: Dict):
        if not isinstance(resolution, dict) or "type" not in resolution:
            return
        if resolution["type"] == "altitude":
            dz = resolution.get("dz", 0)
            x, y, z = self.pos
            z = max(Z_MIN, min(Z_MAX, z + dz))
            self.plan = [(x, y, z) for _ in range(2)]
            self.log.append(f"Will change altitude by {dz} for 2 ticks -> new z {z}")
        elif resolution["type"] == "maintain":
            self.log.append("ATC: maintain assigned")
        elif resolution["type"] == "speed":
            self.speed *= resolution.get("factor", 1.0)
            self.log.append(f"Speed adjusted to {self.speed}")
