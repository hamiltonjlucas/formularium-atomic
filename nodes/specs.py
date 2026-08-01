"""Formularium atomic — the source of truth for this package's formulas.

Edit entries here directly (tier, provenance, notes, or the expression itself).
After changing an `expression`, run `formularium regen-node <pkg-dir> <formula-id>`
to re-derive the node's arithmetic; `formularium check-specs` (pre-commit) verifies
node bodies stay consistent with these specs.
"""

from dataclasses import dataclass

DOMAIN = 'atomic'


@dataclass(frozen=True)
class FormulaSpec:
    id: str
    name: str
    expression: str          # sympy-parseable "Eq(lhs, rhs)" — THE formula
    symbols: list[str]       # every catalog symbol the expression touches
    input_symbols: list[str] # RHS free symbols, sorted — the node's input fields
    computes: str            # str(lhs): what the node's FormulaResult.value is
    tier: str                # established | derived | conjecture
    provenance: str
    refs: list[str]
    notes: str
    dimensional_check: str
    domain: str = DOMAIN


@dataclass(frozen=True)
class QuantitySpec:
    symbol: str
    name: str
    mass_dim: float
    kind: str                # parameter | coupling | observable | derived
    notes: str


FORMULAS: dict[str, FormulaSpec] = {
    'a0_from_compton': FormulaSpec(
        id='a0_from_compton',
        name='Bohr radius from the Compton wavelength',
        expression='Eq(a_0, lambda_C/(2*pi*alpha))',
        symbols=['a_0', 'alpha', 'lambda_C'],
        input_symbols=['alpha', 'lambda_C'],
        computes='a_0',
        tier='established',
        provenance='atomic physics',
        refs=[],
        notes='a_0 = lambda_C / (2 pi alpha).',
        dimensional_check='consistent (mass_dim -1)',
    ),
    'bohr_magneton': FormulaSpec(
        id='bohr_magneton',
        name='Bohr magneton',
        expression='Eq(mu_B, e_C*hbar/(2*m_e))',
        symbols=['e_C', 'hbar', 'm_e', 'mu_B'],
        input_symbols=['e_C', 'hbar', 'm_e'],
        computes='mu_B',
        tier='established',
        provenance='QED',
        refs=[],
        notes='',
        dimensional_check='consistent (mass_dim -1)',
    ),
    'bohr_radius': FormulaSpec(
        id='bohr_radius',
        name='Bohr radius',
        expression='Eq(a_0, hbar/(m_e*c*alpha))',
        symbols=['a_0', 'alpha', 'c', 'hbar', 'm_e'],
        input_symbols=['alpha', 'c', 'hbar', 'm_e'],
        computes='a_0',
        tier='established',
        provenance='atomic physics',
        refs=[],
        notes='Atomic size set by m_e and alpha.',
        dimensional_check='consistent (mass_dim -1)',
    ),
    'classical_e_radius': FormulaSpec(
        id='classical_e_radius',
        name='Classical electron radius',
        expression='Eq(r_e, alpha*hbar/(m_e*c))',
        symbols=['alpha', 'c', 'hbar', 'm_e', 'r_e'],
        input_symbols=['alpha', 'c', 'hbar', 'm_e'],
        computes='r_e',
        tier='established',
        provenance='classical EM',
        refs=[],
        notes='r_e = alpha^2 a_0.',
        dimensional_check='consistent (mass_dim -1)',
    ),
    'compton': FormulaSpec(
        id='compton',
        name='Electron Compton wavelength',
        expression='Eq(lambda_C, 2*pi*hbar/(m_e*c))',
        symbols=['c', 'hbar', 'lambda_C', 'm_e'],
        input_symbols=['c', 'hbar', 'm_e'],
        computes='lambda_C',
        tier='established',
        provenance='QED',
        refs=[],
        notes='',
        dimensional_check='consistent (mass_dim -1)',
    ),
    'r_e_from_a0': FormulaSpec(
        id='r_e_from_a0',
        name='Classical radius from the Bohr radius',
        expression='Eq(r_e, alpha**2*a_0)',
        symbols=['a_0', 'alpha', 'r_e'],
        input_symbols=['a_0', 'alpha'],
        computes='r_e',
        tier='established',
        provenance='atomic physics',
        refs=[],
        notes='r_e : a_0 = alpha^2.',
        dimensional_check='consistent (mass_dim -1)',
    ),
    're_from_anomaly': FormulaSpec(
        id='re_from_anomaly',
        name='Classical electron radius as anomaly times Compton wavelength',
        expression='Eq(r_e, a_e*lambda_C)',
        symbols=['a_e', 'lambda_C', 'r_e'],
        input_symbols=['a_e', 'lambda_C'],
        computes='r_e',
        tier='derived',
        provenance='Synthesized by engine/synthesize.py from a0_from_compton + r_e_from_a0 + schwinger (eliminating alpha, depth 2); holds to 0.15%. NOT a deep relation: both sides equal alpha/(2*pi) at leading order (r_e = alpha*lambda_C/2pi and Schwinger a_e = alpha/2pi), so the identity is exact only at O(alpha); the 0.15% residual is the higher-order QED content of a_e.',
        refs=['synthesis_report.md (2026-07-22)'],
        notes='A curiosity bridge — kept because it makes the shared alpha/2pi origin of two seemingly unrelated electron observables explicit. Leading-order only.',
        dimensional_check='consistent (mass_dim -1)',
    ),
    're_from_compton': FormulaSpec(
        id='re_from_compton',
        name='Classical electron radius from Compton wavelength',
        expression='Eq(r_e, alpha*lambda_C/(2*pi))',
        symbols=['alpha', 'lambda_C', 'r_e'],
        input_symbols=['alpha', 'lambda_C'],
        computes='r_e',
        tier='derived',
        provenance='Synthesized by engine/synthesize.py from a0_from_compton + r_e_from_a0 (eliminating a_0); verified exact against catalog values. Textbook-standard: the three electron length scales r_e, lambda_C/2pi, a_0 form a geometric ladder with ratio alpha.',
        refs=['synthesis_report.md (2026-07-22)'],
        notes='One rung of the alpha ladder r_e = alpha * (lambda_C/2pi) = alpha^2 * a_0.',
        dimensional_check='consistent (mass_dim -1)',
    ),
    'rydberg_constant': FormulaSpec(
        id='rydberg_constant',
        name='Rydberg constant',
        expression='Eq(R_inf, alpha**2*m_e*c/(4*pi*hbar))',
        symbols=['R_inf', 'alpha', 'c', 'hbar', 'm_e'],
        input_symbols=['alpha', 'c', 'hbar', 'm_e'],
        computes='R_inf',
        tier='established',
        provenance='atomic physics',
        refs=[],
        notes='',
        dimensional_check='consistent (mass_dim 1)',
    ),
    'rydberg_energy': FormulaSpec(
        id='rydberg_energy',
        name='Rydberg energy',
        expression='Eq(Ry, alpha**2*m_e*c**2/2)',
        symbols=['Ry', 'alpha', 'c', 'm_e'],
        input_symbols=['alpha', 'c', 'm_e'],
        computes='Ry',
        tier='established',
        provenance='atomic physics',
        refs=[],
        notes='Hydrogen binding scale = alpha^2 m_e c^2 / 2.',
        dimensional_check='consistent (mass_dim 1)',
    ),
    'rydberg_from_bohr': FormulaSpec(
        id='rydberg_from_bohr',
        name='Rydberg constant from Bohr radius',
        expression='Eq(R_inf, alpha/(4*pi*a_0))',
        symbols=['R_inf', 'a_0', 'alpha'],
        input_symbols=['a_0', 'alpha'],
        computes='R_inf',
        tier='derived',
        provenance='Synthesized by engine/synthesize.py from bohr_radius + rydberg_constant (eliminating m_e); verified exact against catalog values. Textbook-standard.',
        refs=['synthesis_report.md (2026-07-22)'],
        notes='Direct bridge between the two atomic-scale anchors with m_e eliminated.',
        dimensional_check='consistent (mass_dim 1)',
    ),
    'rydberg_from_compton': FormulaSpec(
        id='rydberg_from_compton',
        name='Rydberg constant from Compton wavelength',
        expression='Eq(R_inf, alpha**2/(2*lambda_C))',
        symbols=['R_inf', 'alpha', 'lambda_C'],
        input_symbols=['alpha', 'lambda_C'],
        computes='R_inf',
        tier='derived',
        provenance='Synthesized by engine/synthesize.py from compton + rydberg_constant (eliminating m_e); verified exact against catalog values. Textbook-standard.',
        refs=['synthesis_report.md (2026-07-22)'],
        notes='R_inf, lambda_C, a_0, r_e are one alpha-ladder; any two fix the rest.',
        dimensional_check='consistent (mass_dim 1)',
    ),
    'schwinger': FormulaSpec(
        id='schwinger',
        name='Schwinger anomalous magnetic moment',
        expression='Eq(a_e, alpha/(2*pi))',
        symbols=['a_e', 'alpha'],
        input_symbols=['alpha'],
        computes='a_e',
        tier='established',
        provenance='QED (Schwinger 1948)',
        refs=[],
        notes='Leading QED prediction a_e = alpha/2pi; the first triumph of QED.',
        dimensional_check='consistent (mass_dim 0)',
    ),
    'thomson': FormulaSpec(
        id='thomson',
        name='Thomson cross section',
        expression='Eq(sigma_T, 8*pi/3*r_e**2)',
        symbols=['r_e', 'sigma_T'],
        input_symbols=['r_e'],
        computes='sigma_T',
        tier='established',
        provenance='classical EM',
        refs=[],
        notes='',
        dimensional_check='consistent (mass_dim -2)',
    ),
    'thomson_from_bohr': FormulaSpec(
        id='thomson_from_bohr',
        name='Thomson cross-section from Bohr radius',
        expression='Eq(sigma_T, 8*pi*a_0**2*alpha**4/3)',
        symbols=['a_0', 'alpha', 'sigma_T'],
        input_symbols=['a_0', 'alpha'],
        computes='sigma_T',
        tier='derived',
        provenance='Synthesized by engine/synthesize.py from r_e_from_a0 + thomson (eliminating r_e); verified exact against catalog values.',
        refs=['synthesis_report.md (2026-07-22)'],
        notes='The alpha^4 is the ladder squared — sigma_T = (8pi/3) r_e^2 with r_e = alpha^2 a_0.',
        dimensional_check='consistent (mass_dim -2)',
    ),
}


QUANTITIES: dict[str, QuantitySpec] = {
}
