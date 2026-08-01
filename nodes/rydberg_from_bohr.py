import math

from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import RydbergFromBohrInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['rydberg_from_bohr']


def rydberg_from_bohr(ax: AxiomContext, input: RydbergFromBohrInput) -> FormulaResult:
    """Rydberg constant from Bohr radius — derived. Computes R_inf = alpha/(4*pi*a_0) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (1/4)*input.alpha/(math.pi*input.a_0)
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
