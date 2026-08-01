from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import RydbergFromComptonInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['rydberg_from_compton']


def rydberg_from_compton(ax: AxiomContext, input: RydbergFromComptonInput) -> FormulaResult:
    """Rydberg constant from Compton wavelength — derived. Computes R_inf = alpha**2/(2*lambda_C) in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = (1/2)*input.alpha**2/input.lambda_C
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
