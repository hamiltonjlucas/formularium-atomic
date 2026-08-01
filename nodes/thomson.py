import math

from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import ThomsonInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['thomson']


def thomson(ax: AxiomContext, input: ThomsonInput) -> FormulaResult:
    """Thomson cross section — established. Computes sigma_T = 8*pi*r_e**2/3 in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (8/3)*math.pi*input.r_e**2
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
