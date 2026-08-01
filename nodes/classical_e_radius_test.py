# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import ClassicalERadiusInput
from nodes.classical_e_radius import classical_e_radius


def test_classical_e_radius_transcription():
    result = classical_e_radius(None, ClassicalERadiusInput(alpha=0.0072973525643, c=0.9999999999698017, hbar=1.000000000016944, m_e=0.0005109989506591374))
    assert result.formula_id == 'classical_e_radius'
    assert result.computes == 'r_e'
    assert result.tier == 'established'
    expected = 14.280562719808252
    assert abs(result.value / expected - 1.0) < 1e-9


def test_classical_e_radius_physics_sanity():
    result = classical_e_radius(None, ClassicalERadiusInput(alpha=0.0072973525643, c=0.9999999999698017, hbar=1.000000000016944, m_e=0.0005109989506591374))
    catalog_value = 14.280562719166669  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
