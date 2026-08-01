# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import BohrMagnetonInput
from nodes.bohr_magneton import bohr_magneton


def test_bohr_magneton_transcription():
    result = bohr_magneton(None, BohrMagnetonInput(e_C=0.3028221209644054, hbar=1.000000000016944, m_e=0.0005109989506591374))
    assert result.formula_id == 'bohr_magneton'
    assert result.computes == 'mu_B'
    assert result.tier == 'established'
    expected = 296.30405363741573
    assert abs(result.value / expected - 1.0) < 1e-9


def test_bohr_magneton_physics_sanity():
    result = bohr_magneton(None, BohrMagnetonInput(e_C=0.3028221209644054, hbar=1.000000000016944, m_e=0.0005109989506591374))
    catalog_value = 296.30405361728714  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
