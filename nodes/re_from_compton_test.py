# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import ReFromComptonInput
from nodes.re_from_compton import re_from_compton


def test_re_from_compton_transcription():
    result = re_from_compton(None, ReFromComptonInput(alpha=0.0072973525643, lambda_C=12295.886907339538))
    assert result.formula_id == 're_from_compton'
    assert result.computes == 'r_e'
    assert result.tier == 'derived'
    expected = 14.280562718894895
    assert abs(result.value / expected - 1.0) < 1e-9
