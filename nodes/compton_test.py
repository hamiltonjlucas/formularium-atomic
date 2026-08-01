# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import ComptonInput
from nodes.compton import compton


def test_compton_transcription():
    result = compton(None, ComptonInput(c=0.9999999999698017, hbar=1.000000000016944, m_e=0.0005109989506591374))
    assert result.formula_id == 'compton'
    assert result.computes == 'lambda_C'
    assert result.tier == 'established'
    expected = 12295.886908125958
    assert abs(result.value / expected - 1.0) < 1e-9


def test_compton_physics_sanity():
    result = compton(None, ComptonInput(c=0.9999999999698017, hbar=1.000000000016944, m_e=0.0005109989506591374))
    catalog_value = 12295.886907339538  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
