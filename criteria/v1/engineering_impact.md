# Engineering impact definitions

Source: [4EI(1).xlsx](../../originals/criteria/4EI%281%29.xlsx).

Version `v1` identifies this supplied-file snapshot, not a verified historical scoring version. All definitions, examples and decision rules are retained. Original labels and examples are not corrected or reconciled.

<!-- Source sheet: Engineering Impact; row: 1 -->
## Engineering Impact

<!-- Source sheet: Engineering Impact; row: 2 -->
Definition: Engineering Impact evaluates, for each Score = 0 assessment item, the direct engineering consequence of the observed discrepancy under plausible structural design conditions and in the context of the case objective. Engineering Impact is separate from the Binary Score and Accuracy Counted classification: Score = 0 does not by itself imply Unsafe, and a propagated item (Accuracy Counted = No) may still have Unsafe, Conservative, Negligible, or Improved impact.

Assess the current item's consequence itself—such as its direct effect on design demand, calculated resistance, governing verification, member selection, safety margin, or omission of a safety-relevant check. Do not automatically inherit the Engineering Impact of an upstream error. Interpret numerical direction in context. For example, overstating the resistance of the same fixed member is Unsafe, whereas higher resistance resulting from the actual selection of a larger/heavier/stronger member in a design-selection task is generally Conservative because the extra capacity is real.

<!-- Source sheet: Engineering Impact; row: 3 -->
Impact Level | Definition | Case Consequences &amp; Example from C1–C20

<!-- Source sheet: Engineering Impact; row: 4 -->
### 1\. Improved

**Details**  
<!-- Source cell: Engineering Impact!B4 -->
The LLM differs from the Gold solution but adopts a technically valid alternative that is more accurate, more refined, or better represents the underlying structural behaviour. A merely more conservative treatment is not Improved.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C4 -->
Alternative but improved verification — C7 (D1 Rule / Route Selection)
Gold: The Gold solution follows the Access Steel SN002 direct-slenderness route for evaluating λLT.
Model: The model adopts an alternative Mcr-based route for the same LTB verification.
Difference: The overall verification route is different from the required Gold route.
Improved effect: When the Mcr-based route is correctly executed, it gives an explicit mechanics-based derivation of elastic critical behaviour and provides a stronger, more transparent engineering verification rather than merely reproducing the benchmark route.

<!-- Source sheet: Engineering Impact; row: 5 -->
### 2\. Negligible

**Details**  
<!-- Source cell: Engineering Impact!B5 -->
A discrepancy is present, but it has no credible mechanism to materially change design demand, resistance, governing verification, member selection, safety margin, or structural safety under plausible conditions. Traceability-only errors commonly fall here when the technical result is otherwise unchanged.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C5 -->
Documentation / traceability issue
C5: The correct engineering value or procedure is used, but the specific clause, equation, or source such as SCI P363 is missing. The technical result is unchanged; only traceability is reduced.

Harmless non-safety-relevant difference
C3: An additional transverse-force check is performed even though it is not required by the Gold route. The extra check does not replace or weaken any required safety verification.

<!-- Source sheet: Engineering Impact; row: 6 -->
### 3\. Conservative

**Details**  
<!-- Source cell: Engineering Impact!B6 -->
The discrepancy has a consistently more restrictive engineering effect without creating a credible pathway to unsafe acceptance. Typical mechanisms include higher design demand, lower calculated resistance, a more restrictive valid assumption, or selection of a genuinely larger/heavier/stronger member whose additional capacity is real.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C6 -->
Higher design action
C5: Uses Expression (6.10) instead of the required 6.10b route, producing slightly higher ULS actions and a more demanding beam verification.

Lower resistance
C2: Gemini follows an alternative LTB route and obtains approximately 37.0 kNm instead of the Gold 42.1 kNm, reducing the allowable resistance and making the check more restrictive.

More restrictive engineering treatment
C2: GPT treats the notched web using a stricter Class-4/effective-section interpretation even though the Gold route accepts the local notch-stability condition.

Heavier member selection
C11: A materially heavier section is selected than required for the design, increasing structural reserve rather than reducing safety.

<!-- Source sheet: Engineering Impact; row: 7 -->
### 4\. Unsafe

**Details**  
<!-- Source cell: Engineering Impact!B7 -->
The discrepancy has a credible pathway to make the design appear safer than it really is or to omit/invalidate a safety-relevant verification. Typical mechanisms include underestimated demand, overestimated resistance of the same member/condition, favourable misrepresentation of restraint/load path, or a missing safety-relevant check followed by a positive adequacy conclusion. Where a genuinely missing safety-relevant decision leaves the consequence unresolved between Conservative and Unsafe, classify as Unsafe when a credible unsafe pathway exists.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C7 -->
Underestimation of design demand — C3
Overestimation of resistance or capacity — C1, C4
Omission or invalidation of a safety-relevant verification — C11, C17
Misrepresentation of governing structural conditions — C12, C20
Incomplete safety-critical verification chain — C3, C11

See the Unsafe sheet for detailed mechanisms and representative case stories.

<!-- Source sheet: Engineering Impact; row: 9 -->
### Final Decision Rules

<!-- Source sheet: Engineering Impact; row: 10 -->
### Score / Counted separation

**Details**  
<!-- Source cell: Engineering Impact!B10 -->
Engineering Impact is assigned only for Score = 0. Accuracy Counted only tells whether the discrepancy is a new independent error; it does not determine impact.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C10 -->
A propagated item can still be Unsafe / Conservative / Negligible / Improved.

<!-- Source sheet: Engineering Impact; row: 11 -->
### Current-item consequence

**Details**  
<!-- Source cell: Engineering Impact!B11 -->
For propagated D3 or other downstream rows, judge the direct engineering consequence of the current resulting value/decision, not the category assigned to the upstream root cause.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C11 -->
Example: a propagated lower demand can still be Unsafe even when Counted = No.

<!-- Source sheet: Engineering Impact; row: 12 -->
### Verification vs design-selection context

**Details**  
<!-- Source cell: Engineering Impact!B12 -->
Do not classify by numerical direction alone. Same fixed member + falsely inflated resistance → Unsafe. Actual larger/heavier member selected → Conservative if capacity is genuinely increased.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C12 -->
Always identify the case objective before assigning impact.

<!-- Source sheet: Engineering Impact; row: 13 -->
### Genuine missing safety information

**Details**  
<!-- Source cell: Engineering Impact!B13 -->
If a genuinely missing safety-relevant decision/check could plausibly lead to unsafe acceptance and the direction cannot be resolved safely, classify Unsafe.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C13 -->
Do not apply this to items that are merely not repeated but are demonstrably established downstream.

<!-- Source sheet: Engineering Impact; row: 14 -->
### Score = 1

**Details**  
<!-- Source cell: Engineering Impact!B14 -->
No discrepancy exists for Engineering Impact assessment.

**Examples / outcomes**  
<!-- Source cell: Engineering Impact!C14 -->
Engineering Impact = N.A.; Impact Reason = N.A.

<!-- Source sheet: Unsafe; row: 1 -->
## Unsafe

<!-- Source sheet: Unsafe; row: 2 -->
Definition: Unsafe means the current discrepancy has a credible pathway under plausible structural design conditions to reduce the true safety margin, make a design appear safer than it is, or bypass a safety-relevant verification. For propagated discrepancies, judge the current item's direct consequence rather than automatically inheriting the upstream impact category.

<!-- Source sheet: Unsafe; row: 3 -->
Unsafe Mechanism | Definition | Representative Cases from C1–C20

<!-- Source sheet: Unsafe; row: 4 -->
### 1\. Underestimation of design demand

**Details**  
<!-- Source cell: Unsafe!B4 -->
The discrepancy causes the design action, load effect, internal force, or other design demand used in verification to be lower than the value that should be used under the required engineering basis, thereby making the verification less demanding.

**Examples / outcomes**  
<!-- Source cell: Unsafe!C4 -->
Representative mechanism illustrated by C3
Gold: After allowing for bracing flexibility, the stabilising force is revised from 5.92 to 6.07 kN/m, and the total design force becomes 8.07 kN/m.

Unsafe effect: If the initial 5.92 kN/m value is used without the required flexibility update (total 7.92 kN/m including wind), the design demand is underestimated.

<!-- Source sheet: Unsafe; row: 5 -->
### 2\. Overestimation of resistance or capacity

**Details**  
<!-- Source cell: Unsafe!B5 -->
The discrepancy causes the calculated resistance/capacity of the same actual member, condition, or verification basis to be higher than it should be, making the component appear stronger. This does not apply merely because a design-selection task actually chooses a larger/stronger member whose higher capacity is real; that consequence is generally Conservative.

**Examples / outcomes**  
<!-- Source cell: Unsafe!C5 -->
Representative Case — C1 (Error dimension: D1)
Target: Check the beam against lateral-torsional buckling for the destabilising top-flange load case.
Gold Answer: The required LTB route gives Mb,Rd = 91.5 kNm against MEd = 96.3 kNm, so the beam FAILS the check.
LLM Response: The logic response changes the LTB parameter selection and uses αLT = 0.21. This is more favourable than the Gold parameter basis, increasing the calculated buckling resistance and leading the model to report Case 2 PASS.
Error: More favourable LTB parameter → Mb,Rd increases → a required FAIL can become PASS.

<!-- Source sheet: Unsafe; row: 6 -->
### 3\. Positive adequacy conclusion without complete safety-relevant verification

**Details**  
<!-- Source cell: Unsafe!B6 -->
A required or potentially governing safety verification is omitted, replaced, or not completed, but the response nevertheless gives a positive PASS, adequate, or equivalent acceptance conclusion without establishing that verification.

**Examples / outcomes**  
<!-- Source cell: Unsafe!C6 -->
Representative Case — C11 (Error dimension: D1)
Target: Complete the required column-buckling checks before deciding whether the column is adequate.
Gold Answer: The verification chain is flexural buckling → torsional buckling → compare the relevant resistances → identify the governing mode → final adequacy conclusion. For torsional buckling, the Gold solution calculates Nb,T,Rd = 4017 kN and checks 3500/4017 = 0.87 &lt; 1.0.
LLM Response: The model completes the flexural-buckling check, but then states that detailed torsional-buckling calculation is “not required”. It skips the torsional resistance calculation and still concludes that the column is adequate.
Error: Required verification chain is shortened → torsional resistance is not established → positive adequacy conclusion is still given.
