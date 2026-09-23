# C001 Generation-Level Prompt

## 0\. Role

You are a structural engineer performing a Eurocode-based structural design verification.

## 1\. Problem Definition

### 1.1 Problem Description

This example considers the design buckling resistance moment of a beam with end restraint to the bottom flange only and the effect of destabilizing load. The beam is subject to a central point load and is supported at either end on masonry walls spaced 7 m apart.

Two loading cases are considered:

Case 1: the load is suspended from the bottom flange of the beam.

Case 2: the load is applied at the level of the top flange of the beam.

Positive connection is made between the beam and the walls by bolting the bottom flange of the beam to a plate fixed on the top of the wall.

The beam is a 305 × 165 × 46 UKB in S275 steel, and the design value of the applied load is 55 kN. An allowance for the self-weight of the beam is included in this value.

### 1.2 Extracted Information from Figure

**1\. The beam is supported at its end on the top of a masonry wall.**

**2\. The restraint is provided at the bottom-flange level only; no corresponding top-flange restraint is indicated.**

**3\. Vertical fixing elements are present at the bottom-flange/support interface, consistent with the positive end-restraint arrangement described in the problem statement.**

**4\. The support and restraint configuration is therefore defined for the lateral-torsional buckling assessment.**

**5\. No additional numerical dimensions, fixing properties, restraint stiffness, or connection resistance are specified and these should not be inferred.**

### 1.3 Additional Information

No additional case-specific information is specified.

### 1.4 Input Clarifications

No input clarifications are required for this case.

## 2\. Required Checks and Scope

Complete the following checks within the stated scope:

**A. Beam Properties**

Determine the beam section properties and material properties required for the verification, including any necessary code-based material-property selection.

**B. Design Value of Bending Moment**

Determine the design bending moment for the applied loading.

**C. Case 1 - Load suspended from bottom flange**

Determine the design buckling resistance moment for this loading condition and assess the beam adequacy.

**D. Case 2 - Load applied to top flange**

Determine the design buckling resistance moment for this loading condition and assess the beam adequacy.

## 3\. Reporting Requirements

Distinguish supplied inputs from values obtained from cited property tables, code provisions, calculations, or explicit assumptions. Clearly report the source or derivation of values required to reproduce the solution.

A. Explicitly state the adopted verification route, design method, and all code-based selections. Where a code-based choice is required, identify the selected method, branch, coefficient/factor, parameter, curve, or equation. Carry the adopted route through all required intermediate checks and dependent calculations without omission.

B. Provide a specific and traceable reference for every code-based rule, equation, coefficient, factor, parameter, or tabulated value used. Identify the applicable standard or guidance together with the relevant clause, equation, table, National Annex provision, or section where available, and associate each reference with the calculation or selection to which it applies.

C. Show the complete numerical development of every calculation required by the adopted verification route. Provide the governing equation, numerical substitution, intermediate numerical results where they feed subsequent steps, units, and final result. Do not omit numerical information required to reproduce or independently compare the calculation.

D. Explicitly state any engineering interpretation or physical judgement that materially affects the verification. This includes interpretation of loading, restraint or boundary conditions, structural behaviour, or governing failure mechanism.

E. Present the solution in a concise structural-engineering worked-example format and provide a clear engineering conclusion for each required check.

## 4\. Reporting Constraints

A. Use the first-generation Eurocodes together with the relevant British National Annex and applicable supporting British/SCI guidance where required.

B. Use only the supplied problem information, derived values, and values obtained from cited standards or property tables. Preserve all specified dimensions, loads, materials and restraints. Where the task requires a choice or the information is insufficient or conflicting, state and justify the necessary selection, assumption or interpretation explicitly; do not present it as a supplied fact.

C. Do not use, search for, reproduce, or rely on the worked-example solution, any case-specific reference answer, gold answer, assessment-item list, or any source that directly reveals the solution to this benchmark case.

Calculation integrity: retain adequate internal precision and round reported results only at the end of a calculation chain. Preserve signs, units and the meaning of each variable. Do not copy a source inconsistency or force a result to match an expected answer.

Input precedence: an explicit case-specific adopted/canonical input statement overrides a conflicting historical source description. An input override does not license copying an incorrect formula, unit conversion or arithmetic result. Do not invent essential geometry, actions or product data.

Resources and uncertainty: authoritative standards, section-property tables and relevant product/SCI data may be consulted, but the worked-example answer and assessment list must not be consulted. Identify any unavailable essential datum and the affected calculation rather than fabricate it. State alternative valid design or analysis choices so their results can be compared on the same basis.

## 5\. Task and Output

Complete all required checks within the scope above in accordance with the Reporting Requirements and Reporting Constraints.
