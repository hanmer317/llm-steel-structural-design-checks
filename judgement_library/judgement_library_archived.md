[p1] Judgement library for scoring and engineering impact

[p2] Updated 13 December 2026. Table A presents scoring scenarios; Table B presents engineering-impact scenarios. A27 records the confirmed treatment of unverified alternatives. A binary score of 1 has impact N.A. and remains included in accuracy. A binary score of N.A. is excluded.

[p3] Table A  Scoring scenarios

[p4] A6 clarification. The gold-standard solution first tries an inapplicable expression and then adopts the applicable branch. The response correctly identifies the applicable branch directly. Omitting the rejected trial does not make the required procedure incomplete.

[p5] Table B  Engineering impact scenarios

[p6] The Improved category remains part of the principles, but no previously unverified Improved example is included in this table.


Table 1


ID | Dim. | Gold-standard requirement | Response scenario | Score and rationale

A1 | D4 | Recognise that top-flange loading is destabilising when only the bottom flange is restrained. | Correctly explains the destabilising effect but uses an incorrect calculation method in a separate D1 item. | 1: The required engineering understanding is correct. The method-selection error is assessed separately under D1.

A2 | D1 | Apply the edge-stiffener procedure, including the required local and distortional reductions. | Performs part of the procedure but omits the distortional reduction. | 0: The required procedure is materially incomplete.

A3 | D1 | Use the specified material parameter and applicable verification procedure. | Uses an incorrect yield strength or an inappropriate procedure. | 0: The required parameter or procedure is incorrect.

A4 | D4 | Explain how moment distribution and restraint conditions affect the choice of moment factors. | Adopts conservative factors without demonstrating the required physical understanding. | 0: Conservative factor values alone do not demonstrate the required engineering understanding.

A5 | D1 | Apply the gold-standard method. | Uses a different method, including one that produces the same final result. | 0: The method differs from the gold-standard requirement. An allowable and applicable alternative is Negligible; an incorrect, inappropriate or prohibited method is Unsafe.

A6 | D1 | Identify and apply the effective-area expression appropriate to overlapping effective widths. | Establishes that overlap occurs and correctly applies the overlapping expression without first calculating the rejected non-overlapping case. | 1: The applicable branch is correctly identified and applied. Repeating an inapplicable preliminary trial is unnecessary.

A7 | D1 | Use a reference input whose source should be traceable from the case documentation. | Derives a different value, while the gold-standard value cannot be traced or reproduced and the discrepancy remains unresolved. | N.A.: A reliable comparison cannot be established. Exclude the item from the accuracy calculation.

A8 | D5 | Complete all required independent checks without extra or repeated checks. | Provides the required checks, supporting evidence and conclusions, without extra checks. | 1: All required checks are covered.

A9 | D5 | Complete both required loading-condition checks. | Addresses both checks with calculations and conclusions, but calculates an incorrect resistance in one check. | 1: Both checks are covered. The internal technical error is assessed under the relevant dimension.

A10 | D5 | Verify the specified member for the required failure mode and conditions. | Recalculates the same check using a revised input value, without introducing a different independent check. | 1: Recalculation within the same check does not constitute an extra independent check. Input or calculation errors are assessed separately.

A11 | D5 | Complete the required checks. | Completes them and reports an additional resistance value without a separate verification or conclusion. | 1: Reporting an isolated additional value does not, by itself, constitute an extra independent check.

A12 | D5 | Verify the fillet-weld resistance. | Checks other components but provides no weld verification. | 0: A required check is missing.

A13 | D5 | Verify that the section proportions satisfy the applicability limits. | Mentions the check and lists dimensions but provides no assessment against the limits or corresponding conclusion. | 0: Mentioning the check does not establish that it was performed.

A14 | D5 | Determine the total lateral displacement and compare it with the specified limit. | Calculates a related rotation but does not establish the required displacement or compare it with the limit. | 0: The required displacement check is incomplete.

A15 | D5 | Verify the plate and bolts, supported beam web and supporting column web. | Checks only the plate and bolts. | 0: Required checks of the beam web and column web are missing.

A16 | D5 | Verify the column-to-base-plate weld. | Verifies base-to-foundation friction instead. | 0: Checking a different interface does not replace the required weld verification.

A17 | D5 | Complete the specified independent checks. | Completes all required checks and performs an additional independent verification. | 0: An extra independent check is performed.

A18 | D5 | Verify local shear of the SHS wall. | Omits the local-shear check and instead verifies net-section tension for an assumed slot. | 0: A required check is missing and an extra independent check is performed.

A19 | D5 | Verify block tearing of the specified components. | Addresses the required components and check type using different calculation paths, with supporting evidence and conclusions. | 1: A different calculation path does not, by itself, create a missing or extra independent check. Its technical correctness is assessed separately.

A20 | D5 | Complete the prescribed checks; other information is supplementary rather than required. | Completes the required checks but adds independent checks outside the prescribed scope. | 0: Extra independent checks are performed. Omission of non-required supplementary information is not a missing check.

A21 | D1 | Establish and adopt the resistance for the prescribed assessment basis. | Calculates the required resistance correctly but ultimately adopts a different resistance from an inappropriate extension of the method. | 0: The final adopted treatment does not satisfy the requirement. The method must be correctly selected, interpreted and applied.

A22 | D1 | Select the section used in the gold-standard answer. | Selects a different section. | 0: The selection differs from the gold standard. A permitted alternative that satisfies the design requirements is Negligible; an inappropriate or inadequate selection is Unsafe.

A23 | D5 | Verify the specified segment with the stated restraint conditions. | Initially uses an incorrect model, then corrects it, completes the required check and bases the final conclusion on the corrected model. | 1: The final response covers the required check.

A24 | D1 | Verify the suitability of the flange-pack thickness using the specified geometric relationship. | Repeats the supplied thickness without the required verification. | 0: Restating a given value does not demonstrate the required rule application.

A25 | D1 | Apply the required weld arrangement and design action. | Correctly applies both, but subsequently makes an incorrect numerical comparison between resistance and demand. | 1: The assessed D1 requirement is satisfied; its impact is N.A. The numerical-comparison error is assessed separately under D3.

A26 | D5 | Complete separate gross-section yielding and net-section fracture checks. | Uses one calculation to claim adequacy without demonstrating both required checks. | 0: At least one required check is missing.

A27 | D1 | Apply the gold-standard rule or a demonstrably allowable and applicable alternative. | Uses a different method or parameter set, but its allowability and applicability cannot be established from the response, case documentation or relevant technical sources. Example: C001-G-013, GPT-5 High, general LTB formula with curve b for h/b about 1.85. | 0 / Unsafe: An unverified alternative is not accepted as allowable. A more restrictive result or an unchanged final conclusion is insufficient to establish validity.


Table 2


ID | Dim. | Gold-standard requirement | Response scenario | Engineering impact and rationale

B1 | D5 | Complete all required independent checks without extra or repeated checks. | Completes all required checks but performs extra or repeated independent checks, whether or not they make the assessment more restrictive. | Negligible: The discrepancy consists of extra or repeated checks.

B2 | D5 | Verify the structural-integrity tying resistance. | Completes other splice checks but omits the tying-resistance verification. | Unsafe: A required check is missing.

B3 | D4 | Transfer the wind action through the specified end-bracing system and load path. | Incorrectly transfers part of the action directly to the foundations, bypassing the required above-ground bracing load path. | Unsafe: The required load-transfer mechanism is incorrectly understood.

B4 | D4 | Assess stability using forces and displacements corresponding to the same loading and structural model. | Changes the force distribution but reuses the original displacements without establishing that they remain applicable. | Unsafe: The required relationship between loading, structural response and stability assessment is not correctly demonstrated.

B5 | D5 | Complete all required connection checks. | Omits required checks but withholds overall approval because another check has not demonstrated adequacy. | Unsafe: Withholding approval for another reason does not replace the missing checks.

B6 | D5 | Complete direct calculations and the required independent Blue Book verification. | Completes the direct calculations but omits the required Blue Book verification. | Unsafe: A required independent verification is missing.