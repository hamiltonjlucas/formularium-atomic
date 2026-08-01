# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import RydbergFromComptonInput
from nodes.rydberg_from_compton import rydberg_from_compton


def test_rydberg_from_compton_transcription():
    result = rydberg_from_compton(None, RydbergFromComptonInput(alpha=0.0072973525643, lambda_C=12295.886907339538))
    assert result.formula_id == 'rydberg_from_compton'
    assert result.computes == 'R_inf'
    assert result.tier == 'derived'
    expected = 2.1654133145901625e-09
    assert abs(result.value / expected - 1.0) < 1e-9
