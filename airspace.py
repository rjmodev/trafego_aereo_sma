"""Gerencia o espaço aéreo e registro de agentes."""

from typing import Dict, Tuple

Pos3D = Tuple[int, int, int]

class Airspace:
    def __init__(self, x_size: int, y_size: int, z_size: int):
        self.x = x_size
        self.y = y_size
        self.z = z_size
        self.agents: Dict[str, 'AircraftAgent'] = {}

    def register(self, agent: 'AircraftAgent'):
        self.agents[agent.id] = agent

    def unregister(self, agent_id: str):
        if agent_id in self.agents:
            del self.agents[agent_id]

    def get_positions(self):
        return {aid: ag.pos for aid, ag in self.agents.items()}
