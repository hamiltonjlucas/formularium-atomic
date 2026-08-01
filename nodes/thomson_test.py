# Generated numeric regression tests — the migration-fidelity gate.
# `transcription` pins the node body to the spec expression at generation-time
# reference values; `physics_sanity` (where present) checks the computed value
# against the measured catalog constant (loose: loop corrections are real).
from gen.messages_pb2 import ThomsonInput
from nodes.thomson import thomson


def test_thomson_transcription():
    result = thomson(None, ThomsonInput(r_e=14.280562719166669))
    assert result.formula_id == 'thomson'
    assert result.computes == 'sigma_T'
    assert result.tier == 'established'
    expected = 1708.4774339121184
    assert abs(result.value / expected - 1.0) < 1e-9


def test_thomson_physics_sanity():
    result = thomson(None, ThomsonInput(r_e=14.280562719166669))
    catalog_value = 1708.477433876761  # measured, natural units
    assert abs(result.value / catalog_value - 1.0) < 0.25
