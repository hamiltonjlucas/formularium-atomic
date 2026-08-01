import math

from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import ReFromComptonInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['re_from_compton']


def re_from_compton(ax: AxiomContext, input: ReFromComptonInput) -> FormulaResult:
    """Classical electron radius from Compton wavelength — derived. Computes r_e = alpha*lambda_C/(2*pi) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (1/2)*input.alpha*input.lambda_C/math.pi
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
