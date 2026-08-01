# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import BohrRadiusInput
from nodes.bohr_radius import bohr_radius


def test_bohr_radius_transcription():
    result = bohr_radius(None, BohrRadiusInput(alpha=0.0072973525643, c=0.9999999999698017, hbar=1.000000000016944, m_e=0.0005109989506591374))
    assert result.formula_id == 'bohr_radius'
    assert result.computes == 'a_0'
    assert result.tier == 'established'
    expected = 268172.76044752664
    assert abs(result.value / expected - 1.0) < 1e-9


def test_bohr_radius_physics_sanity():
    result = bohr_radius(None, BohrRadiusInput(alpha=0.0072973525643, c=0.9999999999698017, hbar=1.000000000016944, m_e=0.0005109989506591374))
    catalog_value = 268172.7604290212  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
