# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import ThomsonFromBohrInput
from nodes.thomson_from_bohr import thomson_from_bohr


def test_thomson_from_bohr_transcription():
    result = thomson_from_bohr(None, ThomsonFromBohrInput(a_0=268172.7604290212, alpha=0.0072973525643))
    assert result.formula_id == 'thomson_from_bohr'
    assert result.computes == 'sigma_T'
    assert result.tier == 'derived'
    expected = 1708.477433829843
    assert abs(result.value / expected - 1.0) < 1e-9
