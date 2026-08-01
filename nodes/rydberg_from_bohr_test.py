# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import RydbergFromBohrInput
from nodes.rydberg_from_bohr import rydberg_from_bohr


def test_rydberg_from_bohr_transcription():
    result = rydberg_from_bohr(None, RydbergFromBohrInput(a_0=268172.7604290212, alpha=0.0072973525643))
    assert result.formula_id == 'rydberg_from_bohr'
    assert result.computes == 'R_inf'
    assert result.tier == 'derived'
    expected = 2.1654133146010924e-09
    assert abs(result.value / expected - 1.0) < 1e-9
