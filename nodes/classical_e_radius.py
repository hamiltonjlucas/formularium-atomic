from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import ClassicalERadiusInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['classical_e_radius']


def classical_e_radius(ax: AxiomContext, input: ClassicalERadiusInput) -> FormulaResult:
    """Classical electron radius — established. Computes r_e = alpha*hbar/(c*m_e) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = input.alpha*input.hbar/(input.c*input.m_e)
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
