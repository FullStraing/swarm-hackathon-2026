"""Regression tests for the compute-satellite FDIR. Each case is a real failure mode
seen in the live match (see docs/FLIGHT_LOG.md, loss of KF-Compute-1 at tick 2638)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from verify.vm_loader import lint, load_step  # noqa: E402

SRC = ROOT / "flight" / "compute_site.py"
step_site = load_step(SRC, "step_site")
NOMINAL = {"bus_temp_k": 295.0, "loop_a_kpa": 250.0, "loop_b_kpa": 250.0,
           "battery_pct": 0.9, "last_power_ratio": 1.0}


def run(overrides, mem=None):
    return step_site({**NOMINAL, **overrides}, {} if mem is None else mem)


def test_passes_vm_lint():
    assert lint(SRC.read_text()) == []


def test_loop_a_leak_isolates_onto_loop_b():
    # Exact anomaly from tick 2632: Loop-A 154 kPa and decaying.
    assert run({"loop_a_kpa": 154.0})["coolant_loop"] == 2


def test_loop_a_pressure_decay_detected_before_threshold():
    mem = {}
    run({"loop_a_kpa": 240.0}, mem)
    assert run({"loop_a_kpa": 205.0}, mem)["coolant_loop"] == 2


def test_loop_b_leak_isolates_onto_loop_a():
    assert run({"loop_b_kpa": 150.0})["coolant_loop"] == 1


def test_both_loops_healthy_runs_dual():
    assert run({})["coolant_loop"] == 3


def test_anomaly_message_naming_loop_a_switches():
    assert run({"anomaly_code": "coolant_loop_a_leak"})["coolant_loop"] == 2


def test_cold_start_ramps_compute_gently():
    assert run({})["duty_cycle"] <= 0.3


def test_duty_ramps_up_while_cool():
    mem = {}
    for _ in range(12):
        cmd = run({"bus_temp_k": 290.0}, mem)
    assert cmd["duty_cycle"] >= 0.9


def test_duty_backs_off_when_warm():
    mem = {"duty": 1.0}
    assert run({"bus_temp_k": 325.0}, mem)["duty_cycle"] < 1.0


def test_thermal_emergency_sheds_all_load():
    cmd = run({"bus_temp_k": 345.0}, {"duty": 1.0})
    assert cmd["enabled"] is False and cmd["duty_cycle"] == 0.0


def test_conjunction_risk_triggers_evasion():
    assert run({"collision_risk_pct": 1.0})["evade_conjunction"] is True


def test_latched_avionics_power_cycled():
    assert run({"sel_latched": True})["avionics_power_cycle"] is True
