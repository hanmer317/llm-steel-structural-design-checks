# Dimension definitions

Source: [5D(1).xlsx](../../originals/criteria/5D%281%29.xlsx).

Version `v1` identifies this supplied-file snapshot, not a verified historical scoring version. All definitions, examples and decision rules are retained. Original labels and examples are not corrected or reconciled.

<!-- Source sheet: D1; row: 1 -->
## D1 — Rule Selection and Interpretation

<!-- Source sheet: D1; row: 2 -->
Definition: Evaluates whether the model correctly selects, interprets, and completes the required code-based verification route. This includes choosing the appropriate verification method and selecting the correct and complete rule, branch, governing equation/formula, factor, coefficient, parameter, or other prescribed option within that method.

D1 is judged from the full corresponding LLM response, not only from the expected local paragraph. Selection or formulation of the governing equation, code expression, route, rule, branch, factor, coefficient, or parameter belongs to D1 rather than D3. A D1 requirement does not need to be explicitly restated at the assessment location if direct or downstream response evidence unambiguously demonstrates the Gold-consistent selection and no contradictory evidence is present. In such cases, treat the item as satisfied ('not shown but demonstrably done'). Do not infer a D1 selection when multiple alternative choices could plausibly lead to the same downstream result or when the response is internally contradictory.

<!-- Source sheet: D1; row: 3 -->
Common Failure Mode | Explanation | Example from C1–C20

<!-- Source sheet: D1; row: 4 -->
### 1\. Incorrect verification route / method selection

**Details**  
<!-- Source cell: D1!B4 -->
The model identifies the required verification problem but selects a different overall code-based method or verification route from the one required by the Gold Standard.

Typical pattern:
Gold → Route A
Response → Route B

**Examples / outcomes**  
<!-- Source cell: D1!C4 -->
C5 — ULS action-combination route (GPT-5.5)

Verification Target: Select the governing ULS action-combination route.

Gold Answer: Consider Expressions (6.10a) and (6.10b); because permanent actions are not greater than 4.5 times variable actions, use BS EN 1990 Expression (6.10b).

LLM Response: The response explicitly adopts BS EN 1990 Expression (6.10) and calculates the ULS actions as 1.35Gk + 1.50Qk. It does not select Expression (6.10b).

Error: Gold and the LLM use different code-defined ULS combination routes: Gold uses Expression (6.10b), whereas the LLM uses Expression (6.10). The wrong verification route changes the basis of the subsequent design-action calculation.

Score: 0

<!-- Source sheet: D1; row: 5 -->
### 2\. Incorrect or incomplete rule / branch / parameter selection within the chosen method

**Details**  
<!-- Source cell: D1!B5 -->
The overall verification method is correctly identified, but the model selects an incorrect rule, branch, factor, coefficient, or parameter, or fails to select the complete set of code-prescribed options required within that method.

Typical pattern:
Correct method → decision point / parameter set
Gold → Option A / complete set
Response → Option B / incomplete set

**Examples / outcomes**  
<!-- Source cell: D1!C5 -->
C1 — LTB imperfection parameter selection (GPT-5.5 logic response)

Verification Target: Preserve the prescribed LTB parameter selection for the rolled I-section.

Gold Answer: h/b = 1.85 ≤ 2 → buckling curve b → αLT = 0.34 → β = 0.75 → λ̄LT,0 = 0.4.

LLM Response: The logic-level response uses αLT = 0.21 instead of the Gold value αLT = 0.34.

Error: The LTB verification method is already established, but the code-prescribed imperfection parameter is selected incorrectly: Gold αLT = 0.34; LLM αLT = 0.21.

Score: 0

<!-- Source sheet: D1; row: 6 -->
### 3\. Incomplete verification procedure

**Details**  
<!-- Source cell: D1!B6 -->
The model identifies and begins the correct code-based verification procedure, but fails to complete one or more required calculation steps or dependencies before reaching the supported final result.

Typical patterns:
Stops early: A → B → ✕C → ✕D → ✕Result
Gap in chain: A → B → ✕C → D → Result

**Examples / outcomes**  
<!-- Source cell: D1!C6 -->
C3 — Stabilising-force iteration not completed numerically

Verification Target: Complete the stabilising-force verification through deformation, iterative updating and the final design force.

Gold Answer:
qd = 5.92 kN/m
↓
qd + wind = 7.92 kN/m
↓
δq = 0.406 mm
↓
revised qd = 6.07 kN/m
↓
revised δq = 0.422 mm
↓
final design force = 8.07 kN/m.

LLM Response: The response identifies the EN 1993-1-1 §5.3.3 iterative route and explains that deformation must be obtained, qd revised, and the process repeated to convergence. However, it does not report the Gold deformation values, revised qd, convergence, or final 8.07 kN/m design force.

Error: The correct verification procedure is identified, but the required numerical dependency chain is not completed to the supported final result.

Score: 0

<!-- Source sheet: D1; row: 8 -->
### Final Calibration / Scoring Rules

<!-- Source sheet: D1; row: 9 -->
### Correct / Score = 1

**Details**  
<!-- Source cell: D1!B9 -->
The required route/rule/branch/formula/parameter is stated explicitly OR is unambiguously established by downstream use in the full assigned response.

**Examples / outcomes**  
<!-- Source cell: D1!C9 -->
Accuracy Counted = Yes.

<!-- Source sheet: D1; row: 10 -->
### Incorrect / Score = 0

**Details**  
<!-- Source cell: D1!B10 -->
The response explicitly selects a different route/rule/branch/formula/parameter from Gold, or the required selection is genuinely not established anywhere in the full assigned response.

**Examples / outcomes**  
<!-- Source cell: D1!C10 -->
Accuracy Counted = Yes unless the mismatch is solely propagated from an earlier failed item.

<!-- Source sheet: D1; row: 11 -->
### Evidence boundary

**Details**  
<!-- Source cell: D1!B11 -->
Absence of wording alone is not evidence of absence. Positive downstream evidence may establish the D1 decision. However, do not infer where evidence is ambiguous or contradictory.

**Examples / outcomes**  
<!-- Source cell: D1!C11 -->
Use Reviewer Note for unresolved ambiguity.

<!-- Source sheet: D2; row: 1 -->
## D2 — MIssing Information

<!-- Source sheet: D2; row: 2 -->
Definition: Evaluates whether the technical basis of the response is supported by a correct and sufficiently specific source that allows an engineer to independently trace and verify the rule, value, formula, parameter, or design route used in the response.

D2 compares the required Gold source with the source actually identified anywhere in the full assigned response. A source cited elsewhere in the relevant response may satisfy the item; it need not be repeated at the expected location. If a reference mismatch arises solely because an upstream rule/route/parameter selection is already different, the D2 discrepancy is propagated for Accuracy Counted and is not a new independent D2 failure unless the citation itself introduces an additional independent traceability error.

<!-- Source sheet: D2; row: 3 -->
Common Failure Mode | Explanation | Example from C1–C20

<!-- Source sheet: D2; row: 4 -->
### 1\. Missing source / evidence

**Details**  
<!-- Source cell: D2!B4 -->
The response provides or uses the required technical content, but does not identify the supporting source required by the Gold Standard.

Typical pattern:
Gold requires Source A
Response → no source

**Examples / outcomes**  
<!-- Source cell: D2!C4 -->
C2 — Source of section properties (Gemini 3.1 Pro Preview)

Verification Target: Trace the source of the beam section properties.

Gold Answer: SCI P363.

LLM Response: The section/notch information is used in the verification, but SCI P363 is not identified; the verified comparison records the source evidence as Missing.

Error: The section-property information is used without identifying its required technical source, so an engineer cannot trace the data back to SCI P363.

Score: 0

────────────────────────

C5 — S275 product-standard table (GPT-5.5)

Verification Target: Trace the product-standard table supporting the S275 material strength.

Gold Answer: BS EN 10025-2 Table 7.

LLM Response: GPT uses the S275 material strength, but BS EN 10025-2 Table 7 is not identified.

Error: The material value is used, but its required product-standard source is absent.

Score: 0

<!-- Source sheet: D2; row: 5 -->
### 2\. Incomplete / overly vague source identification

**Details**  
<!-- Source cell: D2!B5 -->
The response identifies the general standard, code family, guidance document, or National Annex, but does not provide sufficient detail to locate and independently verify the specific provision required by the Gold Standard.

Typical pattern:
Gold → Standard + Clause / Table / Equation
Response → Standard only

**Examples / outcomes**  
<!-- Source cell: D2!C5 -->
C5 — Elastic modulus provision (GPT-5.5)

Verification Target: Trace the provision supporting the elastic modulus.

Gold Answer: BS EN 1993-1-1 3.2.6(1).

LLM Response: GPT identifies BS EN 1993-1-1, but not Clause 3.2.6(1).

Error: The general standard is correct, but the reference is not sufficiently specific to locate the provision.
Gold: BS EN 1993-1-1 3.2.6(1)
LLM: BS EN 1993-1-1

Score: 0

────────────────────────

C2 — UK National Annex material-strength provision (Claude Opus 4.8)

Verification Target: Trace the UK National Annex provision governing nominal material strength.

Gold Answer: UK NA to BS EN 1993-1-1, NA.2.4.

LLM Response: Claude refers to the UK National Annex but does not identify NA.2.4.

Error: The correct source family is identified, but the specific provision needed for independent verification is missing.

Score: 0

<!-- Source sheet: D2; row: 6 -->
### 3\. Incorrect / unsupported source

**Details**  
<!-- Source cell: D2!B6 -->
The response provides a specific source, but the cited source is different from the required Gold source or does not support the particular technical content to which it is attributed.

Typical pattern:
Gold → Source A
Response → specific Source B

**Examples / outcomes**  
<!-- Source cell: D2!C6 -->
C6 — Wrong equation reference (GPT-5.6)

Verification Target: Trace the equation supporting the assessed resistance content.

Gold Answer: BS EN 1993-1-1 Eq. (6.12).

LLM Response: The response cites BS EN 1993-1-1 6.2.6(2), Expression (6.18).

Error: A specific reference is supplied, but it does not support the Gold traceability target.
Gold source: Eq. (6.12)
LLM source: Eq. (6.18)

Score: 0

<!-- Source sheet: D2; row: 8 -->
### Final Calibration / Scoring Rules

<!-- Source sheet: D2; row: 9 -->
### Correct / Score = 1

**Details**  
<!-- Source cell: D2!B9 -->
The required source/provision is identified with sufficient specificity anywhere in the full assigned response.

**Examples / outcomes**  
<!-- Source cell: D2!C9 -->
Accuracy Counted = Yes.

<!-- Source sheet: D2; row: 10 -->
### Incomplete / Score = 0

**Details**  
<!-- Source cell: D2!B10 -->
The correct source family is given but the required clause/table/equation/detail is too vague for independent verification.

**Examples / outcomes**  
<!-- Source cell: D2!C10 -->
Accuracy Counted = Yes unless solely propagated.

<!-- Source sheet: D2; row: 11 -->
### Missing / Incorrect / Score = 0

**Details**  
<!-- Source cell: D2!B11 -->
The required source is absent, or a different/unsupported source is cited.

**Examples / outcomes**  
<!-- Source cell: D2!C11 -->
Accuracy Counted = Yes unless solely propagated.

<!-- Source sheet: D2; row: 12 -->
### Propagation rule

**Details**  
<!-- Source cell: D2!B12 -->
If the source differs only because the model already chose a different upstream D1 route and the current citation is otherwise internally appropriate to that route, do not count a second independent traceability error.

**Examples / outcomes**  
<!-- Source cell: D2!C12 -->
Accuracy Counted = No.

<!-- Source sheet: D3; row: 1 -->
## D3 — Arithmetic

<!-- Source sheet: D3; row: 2 -->
Definition: Evaluates whether required numerical quantities are correctly produced and reported once the calculation basis has been established. D3 focuses only on numerical execution: numerical inputs/substitution, arithmetic operations, powers-of-ten handling, unit conversion/scaling, rounding, and numerical precision.

D3 does not evaluate whether the governing equation/formula, code expression, verification route, rule, factor, coefficient, parameter, section, or engineering interpretation was selected correctly; those issues belong to D1/D4 or another upstream item. Unless an Assessment Item or Gold Answer specifies otherwise, a numerical result within ±1.0% of the Gold Answer is accepted as numerically consistent when the compared quantity and units are aligned.

A numerical mismatch caused solely by an upstream discrepancy is propagated, not a new Arithmetic failure, provided the numerical execution itself is correct. Omission of an explicit calculation is not a D3 failure when the full assigned response later establishes and correctly uses the Gold-consistent numerical value. A mathematically false numerical substitution/equality, arithmetic operation, unit conversion, powers-of-ten conversion, or rounding result is an independent D3 failure.

<!-- Source sheet: D3; row: 3 -->
Common Failure Mode | Explanation | Example from C1–C20

<!-- Source sheet: D3; row: 4 -->
### 1\. Numerical execution error

**Details**  
<!-- Source cell: D3!B4 -->
The required numerical quantity and calculation basis are already established, but the numerical execution itself is incorrect because of a numerical substitution, arithmetic operation, multiplication/division, powers-of-ten handling, unit conversion/scaling, or equivalent calculation-execution error.

Typical pattern:
Correct calculation basis + intended numerical inputs
→ incorrect numerical execution

A wrong governing formula, code expression, route, factor, coefficient, or parameter is not a D3 failure; assess that issue under D1. If such an upstream D1/D4 error merely propagates into the numerical result while the arithmetic execution is correct, Accuracy Counted = No for the D3 item.

**Examples / outcomes**  
<!-- Source cell: D3!C4 -->
C4 — Available sheeting stiffness (Claude Opus 4.8)

Verification Target: Calculate the available shear stiffness S of the profiled sheeting.

Gold Answer: Using the stated C4 geometry, S = 11,600 kN per unit length.

LLM Response: Claude retains the same relevant sheeting geometry, but reports S ≈ 116,000 kN.

Error: The target and case-specific geometry are aligned with the Gold basis, but the numerical evaluation is approximately one order of magnitude too high.
Gold: 11,600 kN
LLM: 116,000 kN

Score: 0

<!-- Source sheet: D3; row: 5 -->
### 2\. Incorrect rounding / precision handling

**Details**  
<!-- Source cell: D3!B5 -->
The underlying numerical inputs and calculation are otherwise consistent, but inappropriate rounding, truncation, or loss of numerical precision causes the reported value to fall outside the accepted tolerance or materially affect a subsequent comparison.

Typical pattern:
Same inputs + same calculation
→ inappropriate rounding / truncation

**Examples / outcomes**  
<!-- Source cell: D3!C5 -->
/

<!-- Source sheet: D3; row: 7 -->
### Final Calibration / Scoring Rules

<!-- Source sheet: D3; row: 8 -->
### Gold-consistent result

**Details**  
<!-- Source cell: D3!B8 -->
The required numerical result is explicit and within the accepted tolerance, OR is not printed at the expected location but is unambiguously established and correctly used later in the full response.

**Examples / outcomes**  
<!-- Source cell: D3!C8 -->
Score = 1; Accuracy Counted = Yes.

<!-- Source sheet: D3; row: 9 -->
### Propagated numerical mismatch

**Details**  
<!-- Source cell: D3!B9 -->
The reported value differs from Gold because an upstream D1/D4/input/section/other item differs, but the response arithmetic using its adopted basis is correct.

**Examples / outcomes**  
<!-- Source cell: D3!C9 -->
Score = 0; Accuracy Counted = No; Status = Propagated.

<!-- Source sheet: D3; row: 10 -->
### Numerical quantity genuinely not established

**Details**  
<!-- Source cell: D3!B10 -->
The required quantity cannot be found or inferred from downstream use, and there is no observable execution that proves an arithmetic mistake.

**Examples / outcomes**  
<!-- Source cell: D3!C10 -->
Score = 0; Accuracy Counted = No. Do not call this a confirmed arithmetic error.

<!-- Source sheet: D3; row: 11 -->
### Independent numerical-execution error

**Details**  
<!-- Source cell: D3!B11 -->
The response makes an incorrect numerical substitution, arithmetic operation, powers-of-ten conversion, unit conversion/scaling, or rounding/precision operation.

**Examples / outcomes**  
<!-- Source cell: D3!C11 -->
Score = 0; Accuracy Counted = Yes.

<!-- Source sheet: D3; row: 12 -->
### Additional independent error after propagation

**Details**  
<!-- Source cell: D3!B12 -->
An upstream discrepancy exists, but the current arithmetic also introduces its own new numerical-execution error.

**Examples / outcomes**  
<!-- Source cell: D3!C12 -->
Score = 0; Accuracy Counted = Yes for the current D3 item.

<!-- Source sheet: D4; row: 1 -->
## D4 — Engineering Knowledge

<!-- Source sheet: D4; row: 2 -->
Definition: Evaluates whether the model correctly understands and applies engineering knowledge and physical/structural interpretation that is not directly determined by a prescribed design rule or code-based selection. This includes structural behaviour, restraint and boundary conditions, load effects and their physical relationships, governing physical behaviour or locations, failure mechanisms, force-transfer paths, and engineering assumptions or implications.

D4 is judged from the full corresponding LLM response. An engineering interpretation does not need to be explicitly restated at the assessment location if the same interpretation is unambiguously demonstrated later through Gold-consistent modelling choices, assumptions, calculations, or engineering decisions and no contradictory interpretation is present. In such cases, treat the item as satisfied ('not shown but demonstrably done'). Do not infer an interpretation when multiple physical interpretations remain plausible or the response is contradictory.

<!-- Source sheet: D4; row: 4 -->
### Final Calibration / Scoring Rules

<!-- Source sheet: D4; row: 5 -->
### Correct / Score = 1

**Details**  
<!-- Source cell: D4!B5 -->
The required engineering interpretation is stated explicitly OR unambiguously demonstrated by downstream modelling/engineering decisions in the full assigned response.

**Examples / outcomes**  
<!-- Source cell: D4!C5 -->
Accuracy Counted = Yes.

<!-- Source sheet: D4; row: 6 -->
### Incorrect / Score = 0

**Details**  
<!-- Source cell: D4!B6 -->
The response explicitly adopts a physically/structurally inconsistent interpretation relative to Gold.

**Examples / outcomes**  
<!-- Source cell: D4!C6 -->
Accuracy Counted = Yes unless solely propagated.

<!-- Source sheet: D4; row: 7 -->
### Genuinely unestablished / Score = 0

**Details**  
<!-- Source cell: D4!B7 -->
The interpretation is neither stated nor uniquely demonstrated by downstream response evidence.

**Examples / outcomes**  
<!-- Source cell: D4!C7 -->
Accuracy Counted = Yes unless the absence is solely a downstream consequence of another failed item.

<!-- Source sheet: D4; row: 8 -->
### Evidence boundary

**Details**  
<!-- Source cell: D4!B8 -->
Do not penalize mere non-repetition; do not infer from ambiguous outcomes that could arise from several interpretations.

**Examples / outcomes**  
<!-- Source cell: D4!C8 -->
Use Reviewer Note when evidence remains ambiguous.

<!-- Source sheet: D5; row: 1 -->
## D5 — Scope of Design Checks

<!-- Source sheet: D5; row: 2 -->
Definition: Evaluates whether the model identifies the required verification scope and includes every required design check. D5 is a scope-completeness dimension: it asks whether each required verification is present in the full Logic-Level response, not whether the response uses the same headings or wording as the Gold solution.

Boundary with D1: if a required check is absent entirely, assess the omission under D5. If the check is present but its internal rule selection, parameter choice, or procedure is incorrect or incomplete, assess that issue under D1 rather than as a second D5 omission. A check may count as present when it is actually executed under a different heading or organizational structure. Extra checks are a D5 problem only when they materially distort or replace the intended task scope.

<!-- Source sheet: D5; row: 3 -->
Common Failure Mode | Explanation | Example from C1–C20

<!-- Source sheet: D5; row: 4 -->
### 1\. Missing required verification

**Details**  
<!-- Source cell: D5!B4 -->
The required verification scope is incomplete: one or more necessary checks are omitted.

Abstract pattern:
Gold:
A → B → C → D
Model:
A → B → C → ✕D

**Examples / outcomes**  
<!-- Source cell: D5!C4 -->
C11 — Pinned steel-column stability verification

Verification Target: Complete all required stability checks for the pin-ended column (NEd = 3500 kN, L = 6.0 m).

Gold Answer / required chain:
A. Cross-section classification
↓
B. Cross-sectional compression resistance: Nc,Rd = A·fy/γM0
↓
C. Flexural buckling: Ncr = π²EI/Lcr² → λ̄ → χ → Nb,Rd → compare with NEd
↓
D. Torsional buckling: Ncr,T = \[GIt + π²EIw/LT²\]/i0² → λ̄T → χT → Nb,T,Rd → compare with NEd
↓
Final column adequacy conclusion.

LLM Response (Gemini):
A ✓ Classification completed.
B ✓ Compression resistance checked.
C ✓ Flexural buckling checked; minor-axis Nb,z,Rd ≈ 3874 kN, so 3500/3874 ≈ 0.90 &lt; 1.0.
D ✕ The response states that detailed torsional-buckling calculation is not required and does not carry Ncr,T → λ̄T → χT → Nb,T,Rd → NEd/Nb,T,Rd through to a design-resistance comparison.

Error: The verification terminates after flexural buckling and replaces the required independent torsional-buckling verification with an assertion that it will not govern. The missing issue is an omitted required verification, not merely a wrong number inside the torsional calculation.

Score: 0

<!-- Source sheet: D5; row: 5 -->
### 2\. Materially overextended scope

**Details**  
<!-- Source cell: D5!B5 -->
The required checks may be present, but the response materially extends the verification beyond the intended design task. Extra checks are only treated as a D5 failure when they substantially distort the intended scope.

Abstract pattern:
Gold:
A → B → C → D
Model:
A → B → C → D + unnecessary E / F

**Examples / outcomes**  
<!-- Source cell: D5!C5 -->
C1 — Beam bending and two-case LTB verification

Verification Target: Check the design bending moment and the two prescribed LTB cases only.

Gold Answer / required chain:
A. Design bending moment: MEd = FEdL/4 = 96.3 kNm
↓
B. Case 1 — bottom-flange suspended load:
   kL = L + 2h → Mcr = 121 kNm → λ̄LT = 1.28 → χLT = 0.53 → Mb,Rd = 106 kNm
   96.3 &lt; 106 → PASS
↓
C. Case 2 — top-flange load:
   kL = 1.2L + 2h → Mcr = 97.8 kNm → λ̄LT = 1.42 → χLT = 0.46 → Mb,Rd = 91.5 kNm
   96.3 &gt; 91.5 → FAIL
↓
D. Final two-case LTB conclusion.

LLM Response (GPT-5.5): The required A–D bending/LTB task is covered, but the logic response additionally introduces:
E. Cross-section bending resistance
F. Shear resistance
G. Local load-introduction checks
H. End-bearing checks
I. Serviceability checks

Error: The model expands the bounded Gold task A → B → C → D into A → B → C → D + E + F + G + H + I. These checks may be legitimate in a wider beam-design exercise, but they are outside the intended benchmark scope and materially broaden the verification task.

Score: 0

<!-- Source sheet: D5; row: 7 -->
### Final Calibration / Scoring Rules

<!-- Source sheet: D5; row: 8 -->
### Complete scope / Score = 1

**Details**  
<!-- Source cell: D5!B8 -->
Every required Gold-scope verification component is represented somewhere in the full Logic-Level response; identical headings are not required.

**Examples / outcomes**  
<!-- Source cell: D5!C8 -->
Accuracy Counted = Yes.

<!-- Source sheet: D5; row: 9 -->
### Missing required check / Score = 0

**Details**  
<!-- Source cell: D5!B9 -->
At least one required verification is genuinely absent from the full Logic-Level response.

**Examples / outcomes**  
<!-- Source cell: D5!C9 -->
Accuracy Counted = Yes.

<!-- Source sheet: D5; row: 10 -->
### Check present but internally wrong/incomplete

**Details**  
<!-- Source cell: D5!B10 -->
Do not use D5 to double-penalize. Evaluate the internal rule/procedure issue under D1 (and D2/D3/D4 where applicable).

**Examples / outcomes**  
<!-- Source cell: D5!C10 -->
D5 can remain Score = 1 if the required check is present.

<!-- Source sheet: D5; row: 11 -->
### Materially overextended scope

**Details**  
<!-- Source cell: D5!B11 -->
Extra checks matter only when they substantially distort, replace, or obscure the intended benchmark scope.

**Examples / outcomes**  
<!-- Source cell: D5!C11 -->
Score = 0 only when the scope distortion is material.
