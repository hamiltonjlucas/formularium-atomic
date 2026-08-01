# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import SchwingerInput
from nodes.schwinger import schwinger


def test_schwinger_transcription():
    result = schwinger(None, SchwingerInput(alpha=0.0072973525643))
    assert result.formula_id == 'schwinger'
    assert result.computes == 'a_e'
    assert result.tier == 'established'
    expected = 0.001161409732092663
    assert abs(result.value / expected - 1.0) < 1e-9


def test_schwinger_physics_sanity():
    result = schwinger(None, SchwingerInput(alpha=0.0072973525643))
    catalog_value = 0.00115965218059  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
