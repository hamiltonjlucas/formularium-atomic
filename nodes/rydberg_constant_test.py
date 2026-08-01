# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import RydbergConstantInput
from nodes.rydberg_constant import rydberg_constant


def test_rydberg_constant_transcription():
    result = rydberg_constant(None, RydbergConstantInput(alpha=0.0072973525643, c=0.9999999999698017, hbar=1.000000000016944, m_e=0.0005109989506591374))
    assert result.formula_id == 'rydberg_constant'
    assert result.computes == 'R_inf'
    assert result.tier == 'established'
    expected = 2.1654133144516668e-09
    assert abs(result.value / expected - 1.0) < 1e-9


def test_rydberg_constant_physics_sanity():
    result = rydberg_constant(None, RydbergConstantInput(alpha=0.0072973525643, c=0.9999999999698017, hbar=1.000000000016944, m_e=0.0005109989506591374))
    catalog_value = 2.165413314613264e-09  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
