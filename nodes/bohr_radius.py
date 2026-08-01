from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import BohrRadiusInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['bohr_radius']


def bohr_radius(ax: AxiomContext, input: BohrRadiusInput) -> FormulaResult:
    """Bohr radius — established. Computes a_0 = hbar/(alpha*c*m_e) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = input.hbar/(input.alpha*input.c*input.m_e)
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
