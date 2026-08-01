import math

from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import A0FromComptonInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['a0_from_compton']


def a0_from_compton(ax: AxiomContext, input: A0FromComptonInput) -> FormulaResult:
    """Bohr radius from the Compton wavelength — established. Computes a_0 = lambda_C/(2*pi*alpha) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (1/2)*input.lambda_C/(math.pi*input.alpha)
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
