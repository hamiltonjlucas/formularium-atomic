from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import REFromA0Input
from nodes.specs import FORMULAS

SPEC = FORMULAS['r_e_from_a0']


def re_from_a0(ax: AxiomContext, input: REFromA0Input) -> FormulaResult:
    """Classical radius from the Bohr radius — established. Computes r_e = a_0*alpha**2 in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = input.a_0*input.alpha**2
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
