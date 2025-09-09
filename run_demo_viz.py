"""Roda cenários e tenta visualizar com matplotlib. Se não disponível, salva CSVs."""

from airspace import Airspace
from agent import AircraftAgent
from simulation import Simulation
import viz
import os


def build_scenario_A():
    air = Airspace(20, 20, 12)
    a1 = AircraftAgent('A1', (2, 10, 5), [(18, 10, 5)])
    a2 = AircraftAgent('A2', (18, 10, 5), [(2, 10, 5)])
    air.register(a1)
    air.register(a2)
    return air


def build_scenario_B():
    air = Airspace(30, 30, 12)
    ag1 = AircraftAgent('A1', (2, 10, 4), [(25, 10, 4)])
    ag2 = AircraftAgent('A2', (25, 10, 6), [(2, 10, 6)])
    ag3 = AircraftAgent('A3', (10, 2, 5), [(10, 25, 5)])
    air.register(ag1)
    air.register(ag2)
    air.register(ag3)
    return air


def build_scenario_C():
    air = Airspace(40, 40, 12)
    agents = []
    agents.append(AircraftAgent('A1', (2, 2, 4), [(20, 20, 4)]))
    agents.append(AircraftAgent('A2', (2, 20, 5), [(20, 2, 5)]))
    agents.append(AircraftAgent('A3', (20, 2, 6), [(2, 20, 6)]))
    agents.append(AircraftAgent('A4', (20, 20, 7), [(2, 2, 7)]))
    agents.append(AircraftAgent('A5', (10, 2, 5), [(10, 25, 5)]))
    agents.append(AircraftAgent('A6', (25, 10, 4), [(2, 10, 4)]))
    for ag in agents:
        air.register(ag)
    return air


def collect_histories_from_airspace(air):
    histories = {}
    for aid, ag in air.agents.items():
        histories[aid] = ag.history
    return histories


def run_and_viz(builder, name, outdir='outputs'):
    os.makedirs(outdir, exist_ok=True)
    print('\n-- Rodando', name)
    air = builder()
    sim = Simulation(air)
    metrics = sim.run(max_ticks=200)
    histories = collect_histories_from_airspace(air)
    plotted = viz.try_plot_trajectories(histories, out_path=os.path.join(outdir, f'{name}_trajectories.png'))
    viz.save_histories_csv(histories, csv_path=os.path.join(outdir, f'{name}_histories.csv'))
    viz.save_metrics_csv(metrics, csv_path=os.path.join(outdir, f'{name}_metrics.csv'))
    if not plotted:
        print('matplotlib not available — CSVs were saved for offline plotting.')
    print('Metrics:', metrics)


if __name__ == '__main__':
    run_and_viz(build_scenario_A, 'Cenario_A')
    run_and_viz(build_scenario_B, 'Cenario_B')
    run_and_viz(build_scenario_C, 'Cenario_C')
