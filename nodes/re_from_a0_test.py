# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import REFromA0Input
from nodes.re_from_a0 import re_from_a0


def test_re_from_a0_transcription():
    result = re_from_a0(None, REFromA0Input(a_0=268172.7604290212, alpha=0.0072973525643))
    assert result.formula_id == 'r_e_from_a0'
    assert result.computes == 'r_e'
    assert result.tier == 'established'
    expected = 14.280562718822814
    assert abs(result.value / expected - 1.0) < 1e-9


def test_re_from_a0_physics_sanity():
    result = re_from_a0(None, REFromA0Input(a_0=268172.7604290212, alpha=0.0072973525643))
    catalog_value = 14.280562719166669  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
