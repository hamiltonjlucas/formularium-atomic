import math

from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import ThomsonFromBohrInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['thomson_from_bohr']


def thomson_from_bohr(ax: AxiomContext, input: ThomsonFromBohrInput) -> FormulaResult:
    """Thomson cross-section from Bohr radius — derived. Computes sigma_T = 8*pi*a_0**2*alpha**4/3 in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (8/3)*math.pi*input.a_0**2*input.alpha**4
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
