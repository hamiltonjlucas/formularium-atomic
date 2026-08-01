import math

from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import RydbergConstantInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['rydberg_constant']


def rydberg_constant(ax: AxiomContext, input: RydbergConstantInput) -> FormulaResult:
    """Rydberg constant — established. Computes R_inf = alpha**2*c*m_e/(4*pi*hbar) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (1/4)*input.alpha**2*input.c*input.m_e/(math.pi*input.hbar)
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
