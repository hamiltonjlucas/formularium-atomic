# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import RydbergEnergyInput
from nodes.rydberg_energy import rydberg_energy


def test_rydberg_energy_transcription():
    result = rydberg_energy(None, RydbergEnergyInput(alpha=0.0072973525643, c=0.9999999999698017, m_e=0.0005109989506591374))
    assert result.formula_id == 'rydberg_energy'
    assert result.computes == 'Ry'
    assert result.tier == 'established'
    expected = 1.360569312115343e-08
    assert abs(result.value / expected - 1.0) < 1e-9


def test_rydberg_energy_physics_sanity():
    result = rydberg_energy(None, RydbergEnergyInput(alpha=0.0072973525643, c=0.9999999999698017, m_e=0.0005109989506591374))
    catalog_value = 1.3605693122168261e-08  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
