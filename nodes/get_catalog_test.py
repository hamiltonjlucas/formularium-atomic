from gen.hamiltonjlucas_formularium_constants_messages_pb2 import Empty
from nodes.get_catalog import get_catalog


def test_get_catalog():
    m = get_catalog(None, Empty())
    assert m.domain == 'atomic'
    assert len(m.formulas) == 15
    assert len(m.quantities) == 0
    ids = {f.id for f in m.formulas}
    assert len(ids) == 15
    assert all(f.expression.startswith('Eq(') for f in m.formulas)
