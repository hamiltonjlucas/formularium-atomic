import math

from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import ComptonInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['compton']


def compton(ax: AxiomContext, input: ComptonInput) -> FormulaResult:
    """Electron Compton wavelength — established. Computes lambda_C = 2*pi*hbar/(c*m_e) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = 2*math.pi*input.hbar/(input.c*input.m_e)
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
