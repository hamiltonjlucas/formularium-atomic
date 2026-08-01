from gen.axiom_context import AxiomContext
from gen.hamiltonjlucas_formularium_constants_messages_pb2 import FormulaResult
from gen.messages_pb2 import ReFromAnomalyInput
from nodes.specs import FORMULAS

SPEC = FORMULAS['re_from_anomaly']


def re_from_anomaly(ax: AxiomContext, input: ReFromAnomalyInput) -> FormulaResult:
    """Classical electron radius as anomaly times Compton wavelength — derived. Computes r_e = a_e*lambda_C in natural units (GeV powers)."""
    # BEGIN GENERATED — do not hand-edit; run `formularium regen-node` after changing specs.py
    value = input.a_e*input.lambda_C
    # END GENERATED
    return FormulaResult(value=value, formula_id=SPEC.id,
                         computes=SPEC.computes, tier=SPEC.tier)
