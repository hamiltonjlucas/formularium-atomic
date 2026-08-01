from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import RydbergEnergyInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['rydberg_energy']


def rydberg_energy(ax: AxiomContext, input: RydbergEnergyInput) -> FormulaResult:
    """Rydberg energy — established. Computes Ry = alpha**2*c**2*m_e/2 in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (1/2)*input.alpha**2*input.c**2*input.m_e
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
