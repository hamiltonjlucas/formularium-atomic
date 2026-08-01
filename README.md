# formularium-atomic

**Formularium** atomic formulas as [Axiom](https://dev.axiomide.com) compute nodes —
part of an axiom-native physics catalog where the packages themselves are the source
of truth (15 formulas in this domain).

Each node takes the formula's right-hand-side symbols as `double` inputs in **natural
units** (ħ = c = 1, GeV powers) and returns the shared
`formularium-types.FormulaResult {value, formula_id, computes, tier}`. The `GetCatalog`
node returns this package's full `DomainCatalog` (formula specs + referenced quantities)
for catalog assembly.

| Node | Formula | Tier | Computes |
|---|---|---|---|
| `A0FromCompton` | Bohr radius from the Compton wavelength | established | `a_0 = lambda_C/(2*pi*alpha)` |
| `BohrMagneton` | Bohr magneton | established | `mu_B = e_C*hbar/(2*m_e)` |
| `BohrRadius` | Bohr radius | established | `a_0 = hbar/(alpha*c*m_e)` |
| `ClassicalERadius` | Classical electron radius | established | `r_e = alpha*hbar/(c*m_e)` |
| `Compton` | Electron Compton wavelength | established | `lambda_C = 2*pi*hbar/(c*m_e)` |
| `REFromA0` | Classical radius from the Bohr radius | established | `r_e = a_0*alpha**2` |
| `ReFromAnomaly` | Classical electron radius as anomaly times Compton wavelength | derived | `r_e = a_e*lambda_C` |
| `ReFromCompton` | Classical electron radius from Compton wavelength | derived | `r_e = alpha*lambda_C/(2*pi)` |
| `RydbergConstant` | Rydberg constant | established | `R_inf = alpha**2*c*m_e/(4*pi*hbar)` |
| `RydbergEnergy` | Rydberg energy | established | `Ry = alpha**2*c**2*m_e/2` |
| `RydbergFromBohr` | Rydberg constant from Bohr radius | derived | `R_inf = alpha/(4*pi*a_0)` |
| `RydbergFromCompton` | Rydberg constant from Compton wavelength | derived | `R_inf = alpha**2/(2*lambda_C)` |
| `Schwinger` | Schwinger anomalous magnetic moment | established | `a_e = alpha/(2*pi)` |
| `Thomson` | Thomson cross section | established | `sigma_T = 8*pi*r_e**2/3` |
| `ThomsonFromBohr` | Thomson cross-section from Bohr radius | derived | `sigma_T = 8*pi*a_0**2*alpha**4/3` |

Input field names preserve catalog symbol spelling (`M_W`, not `m_w`) — fidelity over
proto naming convention, by design.

The machine-readable source of truth is [`nodes/specs.py`](nodes/specs.py); node
arithmetic is generated from it and kept consistent by `formularium check-specs`.
Part of the [Formularium](https://github.com/hamiltonjlucas/formularium) project,
migrated from the file-based *unified-theory* catalog.

License: Apache-2.0.
