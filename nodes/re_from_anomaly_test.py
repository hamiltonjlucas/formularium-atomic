# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import ReFromAnomalyInput
from nodes.re_from_anomaly import re_from_anomaly


def test_re_from_anomaly_transcription():
    result = re_from_anomaly(None, ReFromAnomalyInput(a_e=0.00115965218059, lambda_C=12295.886907339538))
    assert result.formula_id == 're_from_anomaly'
    assert result.computes == 'r_e'
    assert result.tier == 'derived'
    expected = 14.258952064384326
    assert abs(result.value / expected - 1.0) < 1e-9
