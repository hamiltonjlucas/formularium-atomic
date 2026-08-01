from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import BohrMagnetonInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['bohr_magneton']


def bohr_magneton(ax: AxiomContext, input: BohrMagnetonInput) -> FormulaResult:
    """Bohr magneton — established. Computes mu_B = e_C*hbar/(2*m_e) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (1/2)*input.e_C*input.hbar/input.m_e
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
