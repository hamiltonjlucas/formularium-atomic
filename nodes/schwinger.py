import math

from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import SchwingerInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['schwinger']


def schwinger(ax: AxiomContext, input: SchwingerInput) -> FormulaResult:
    """Schwinger anomalous magnetic moment — established. Computes a_e = alpha/(2*pi) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (1/2)*input.alpha/math.pi
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
