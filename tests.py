"""testes básicos unitários usando asserts."""

from run_demo_viz import build_scenario_A, build_scenario_B, build_scenario_C
from conflict_detector import ConflictDetector
from simulation import Simulation

LOOKAHEAD = 5


def test_conflict_detection_scenario_A():
    air = build_scenario_A()
    detector = ConflictDetector(air)
    confs = detector.detect_all()
    assert isinstance(confs, list), "detect_all must return a list"
    assert len(confs) >= 1, "Expected at least one predicted conflict in Scenario A"


def test_simulation_runs():
    for builder in (build_scenario_A, build_scenario_B, build_scenario_C):
        air = builder()
        sim = Simulation(air)
        metrics = sim.run(max_ticks=200)
        assert isinstance(metrics, dict)
        for key in ("conflicts_detected", "conflicts_resolved", "atc_interventions"):
            assert key in metrics and isinstance(metrics[key], int)


def no_two_agents_same_cell(air):
    positions = list(air.get_positions().values())
    seen = set()
    for p in positions:
        if p in seen:
            return False
        seen.add(p)
    return True


def test_no_same_cell_during_steps():
    air = build_scenario_C()
    sim = Simulation(air)
    for _ in range(20):
        sim.step()
        assert no_two_agents_same_cell(sim.airspace), "Two agents occupied the same cell"


def test_predict_pos_within_bounds():
    air = build_scenario_B()
    for ag in air.agents.values():
        p = ag.predict_pos(LOOKAHEAD)
        assert isinstance(p, tuple) and len(p) == 3
        assert 1 <= p[2] <= 10


if __name__ == '__main__':
    tests = [
        test_conflict_detection_scenario_A,
        test_simulation_runs,
        test_no_same_cell_during_steps,
        test_predict_pos_within_bounds,
    ]
    passed = 0
    for t in tests:
        try:
            t()
            print(f"[PASS] {t.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"[FAIL] {t.__name__}: {e}")
        except Exception as e:
            print(f"[ERROR] {t.__name__}: {e}")
    print(f"{passed}/{len(tests)} tests passed")
