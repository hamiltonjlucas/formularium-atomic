# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import A0FromComptonInput
from nodes.a0_from_compton import a0_from_compton


def test_a0_from_compton_transcription():
    result = a0_from_compton(None, A0FromComptonInput(alpha=0.0072973525643, lambda_C=12295.886907339538))
    assert result.formula_id == 'a0_from_compton'
    assert result.computes == 'a_0'
    assert result.tier == 'established'
    expected = 268172.7604303748
    assert abs(result.value / expected - 1.0) < 1e-9


def test_a0_from_compton_physics_sanity():
    result = a0_from_compton(None, A0FromComptonInput(alpha=0.0072973525643, lambda_C=12295.886907339538))
    catalog_value = 268172.7604290212  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
