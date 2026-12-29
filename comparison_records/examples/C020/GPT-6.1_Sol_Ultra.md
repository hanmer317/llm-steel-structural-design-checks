# C020 comparison records for GPT-6.1 Sol Ultra

The current score and impact appear above each archived evidence record. Historical values within the evidence are retained for traceability.

## C020-G-001 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the tabulated tying resistance.

**Original Gold / benchmark**

End plate: 150×10 mm. Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts. Weld: 6 mm fillet web weld; 6 mm fillet flange weld assumed – see Check 13. F_Rd=515 kN F_Ed=350 kN<515 kN The beam side of the connection is adequate.

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0125] Column: 305 × 305 × 137 UKC S275 (tw = 13.8, d = 246.7 mm).
[p0126] End plate: 150 × 10 mm S275, full depth.
[p0127] Bolts: 8 × M20 8.8 (4 rows at p1 = 70 mm, top row 90 mm below the top of the beam; gauge 90 mm).
[p0128] Welds: 6 mm fillets on the web and on both sides of each flange.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)

**Score**

0

**Counted**

Yes

**Scoring reason**

Does not establish the specified 515 kN table value; substitutes a calculated 511 kN supported-side resistance.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Does not establish the specified 515 kN table value; substitutes a calculated 511 kN supported-side resistance.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

668

## C020-G-002 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the tabulated tying resistance.

**Original Gold / benchmark**

SCI P358, Resistance Table G.11

**Response evidence**

[p0008] Where a P358 yellow-page table is referred to, the printed figure is not reproduced, because it can only be read from the publication. Instead, the same resistance is evaluated from the P358 component checks, and the table’s scope is stated.
[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0165] M_u=(f_ut_w,c^(2))/(4γ_Mu)=17746 Nmm/mm

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Resistance Table G.11

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

669

## C020-G-003 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-003

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Distinguish table coverage from flange weld and supporting web checks.

**Original Gold / benchmark**

(1) The tying resistance of the connection given in the tables in the yellow pages is the least of the values obtained from Checks 11 and 12. (2) The flange weld size must be determined by calculation, or a full strength weld provided. (3) The resistance of the column web must also be checked as shown in Check 14.

**Response evidence**

[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0122] The beam-web weld check belongs to another example and is not repeated, as instructed.
[p0123] Data:
[p0124] Beam: 406 × 178 × 74 UKB S275 (tw = 9.5, tf = 16.0, b = 179.5, r = 10.2 mm; A = 94.5 cm²; fu = 410 N/mm²).
[p0125] Column: 305 × 305 × 137 UKC S275 (tw = 13.8, d = 246.7 mm).
[p0126] End plate: 150 × 10 mm S275, full depth.
[p0127] Bolts: 8 × M20 8.8 (4 rows at p1 = 70 mm, top row 90 mm below the top of the beam; gauge 90 mm).
[p0128] Welds: 6 mm fillets on the web and on both sides of each flange.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0190] 0.79
[p0191] The full-depth end-plate connection resists the 350 kN tying force.
[p0192] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.
[p0193] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer establishes the assessed engineering interpretation for the Gold object and condition.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

670

## C020-G-004 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-004

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the three T stub tying resistance modes and governing minimum.

**Original Gold / benchmark**

Resistance of end plate. Basic requirement: F_Ed≤min(F_Rd,u,1;F_Rd,u,2;F_Rd,u,3) F_Rd,u,1=((8n−2e_w)M_pl,Rd,u)/(2mn−e_w(m+n)) F_Rd,u,2=(2M_pl,Rd,u+n∑F_t,Rd,u)/(m+n) F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN min(F_Rd,u,1;F_Rd,u,2;F_Rd,u,3)=min(517;699;1280)=517 kN F_Ed=350 kN<517 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

671

## C020-G-005 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-005

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret equal load sharing to the two beam flange welds.

**Original Gold / benchmark**

Force assumed in flange: 350/2=175 kN Length of weld around flange is approximately: 2×180=360 mm Load per unit length: 175/360=0.49 kN/mm For the flush end plate the flange welds are designed for the applied tying force, and the web welds are designed for the applied shear force. In this example, the end plate is welded on both sides of the beam flange. (F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0126] End plate: 150 × 10 mm S275, full depth.
[p0127] Bolts: 8 × M20 8.8 (4 rows at p1 = 70 mm, top row 90 mm below the top of the beam; gauge 90 mm).
[p0128] Welds: 6 mm fillets on the web and on both sides of each flange.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:
[p0154] F_Rd,u=(t_w,bh_wf_u,b)/(γ_Mu)=(9.5×380.8×410)/(1.1)=1348 kN ≥350 kN 0.26 ✓
[p0155] 2.4 Flange welds for the tying force
[p0156] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.
[p0157] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer establishes the assessed engineering interpretation for the Gold object and condition.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

672

## C020-G-006 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-006

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

350/2=175 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0189] 350 kN
[p0190] 0.79
[p0191] The full-depth end-plate connection resists the 350 kN tying force.
[p0192] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.
[p0193] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

673

## C020-G-007 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-007

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

2×180=360 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm
[p0173] Effect
[p0174] Ratio
[p0175] End plate + bolts (Mode 1)
[p0176] 511 kN
[p0177] 350 kN
[p0178] 0.69

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The flange-weld results follow the different available length and directional weld model in C020-G-034. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

674

## C020-G-008 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

175/360=0.49 kN/mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

675

## C020-G-009 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Check the assumed weld size used for plate effective lengths.

**Original Gold / benchmark**

A 6 mm fillet weld will be adequate (1.15 kN/mm). Therefore, assuming a 6 mm fillet weld to the flange: m_1,t=90−t_f,b1−0.8s=90−16−0.8×6=69.2 mm m=(p_3−t_w,b1−2×0.8asqrt(2))/(2) m=(90−9.5−2×0.8×4.2sqrt(2))/(2)=35.5 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0122] The beam-web weld check belongs to another example and is not repeated, as instructed.
[p0123] Data:
[p0124] Beam: 406 × 178 × 74 UKB S275 (tw = 9.5, tf = 16.0, b = 179.5, r = 10.2 mm; A = 94.5 cm²; fu = 410 N/mm²).
[p0125] Column: 305 × 305 × 137 UKC S275 (tw = 13.8, d = 246.7 mm).
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

676

## C020-G-010 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-010

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the assumed weld size used for plate effective lengths.

**Original Gold / benchmark**

SCI P358, Table G.64

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Table G.64

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

677

## C020-G-011 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-011

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m_1,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m_1,t=90−t_f,b1−0.8s=90−16−0.8×6=69.2 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

678

## C020-G-012 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m=(90−9.5−2×0.8×4.2sqrt(2))/(2)=35.5 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm
[p0173] Effect
[p0174] Ratio
[p0175] End plate + bolts (Mode 1)
[p0176] 511 kN
[p0177] 350 kN
[p0178] 0.69

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

679

## C020-G-013 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-013

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine top and bottom T stub effective lengths and total yield line length.

**Original Gold / benchmark**

l_eff=l_eff,t+(n_1−1)p_1+l_eff,b l_eff,t=max[α_tm−(4m+1.25e_2)/(2);(4m+1.25e_2)/(2)] λ_1,t=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542 λ_2,t=(m_1,t)/(m+e_2)=(69.2)/(35.5+30)=1.06 From Figure 7, α_t=5.2. l_eff,t=max[5.2×35.5−(4×35.5+1.25×30)/(2);(4×35.5+1.25×30)/(2)] l_eff,t=max(95;90)=95 mm l_eff,b=max[α_bm−(4m+1.25e_2)/(2);(4m+1.25e_2)/(2)] m_1,b=h_b1−t_f,b1−90−(n_1−1)p_1−0.8asqrt(2) m_1,b=412.8−16−90−(4−1)70−0.8×4.2sqrt(2)=92.0 mm λ_1,b=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542 λ_2,b=(m_1,b)/(m+e_2)=(92.0)/(35.5+30)=1.40 From Figure 7, α_b=5. l_eff,b=max[5×35.5−(4×35.5+1.25×30)/(2);(4×35.5+1.25×30)/(2)] l_eff,b=max(88;90)=90 mm l_eff=95+(4−1)×70+90=395 mm M_pl,Rd,u=(0.25∑l_eff,1t_p^(2)f_u,p)/(γ_M,u) M_pl,Rd,u=(0.25×395×10^(2)×410)/(1.1)×10^(−6)=3.68 kNm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0125] Column: 305 × 305 × 137 UKC S275 (tw = 13.8, d = 246.7 mm).
[p0126] End plate: 150 × 10 mm S275, full depth.
[p0127] Bolts: 8 × M20 8.8 (4 rows at p1 = 70 mm, top row 90 mm below the top of the beam; gauge 90 mm).
[p0128] Welds: 6 mm fillets on the web and on both sides of each flange.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0145] This gives Σleff,1 = 389.3 mm and Σleff,2 = 389.3 mm.
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0165] M_u=(f_ut_w,c^(2))/(4γ_Mu)=17746 Nmm/mm

**Score**

0

**Counted**

Yes

**Scoring reason**

Ignores flange stiffening and adopts a different bolt-row effective-length model, giving 389.3 mm rather than 395 mm.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Ignores flange stiffening and adopts a different bolt-row effective-length model, giving 389.3 mm rather than 395 mm.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

680

## C020-G-014 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-014

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_1,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_1,t=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

681

## C020-G-015 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-015

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_2,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_2,t=(m_1,t)/(m+e_2)=(69.2)/(35.5+30)=1.06

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

682

## C020-G-016 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-016

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for top and bottom T stub effective lengths and total yield line length.

**Original Gold / benchmark**

SCI P358, Figure 7

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0122] The beam-web weld check belongs to another example and is not repeated, as instructed.
[p0123] Data:
[p0124] Beam: 406 × 178 × 74 UKB S275 (tw = 9.5, tf = 16.0, b = 179.5, r = 10.2 mm; A = 94.5 cm²; fu = 410 N/mm²).
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0165] M_u=(f_ut_w,c^(2))/(4γ_Mu)=17746 Nmm/mm

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Figure 7

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

683

## C020-G-017 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-017

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff,t=max(95;90)=95 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

684

## C020-G-018 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-018

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m_1,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m_1,b=h_b1−t_f,b1−90−(n_1−1)p_1−0.8asqrt(2) m_1,b=412.8−16−90−(4−1)70−0.8×4.2sqrt(2)=92.0 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0125] Column: 305 × 305 × 137 UKC S275 (tw = 13.8, d = 246.7 mm).
[p0126] End plate: 150 × 10 mm S275, full depth.
[p0127] Bolts: 8 × M20 8.8 (4 rows at p1 = 70 mm, top row 90 mm below the top of the beam; gauge 90 mm).
[p0128] Welds: 6 mm fillets on the web and on both sides of each flange.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

685

## C020-G-019 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-019

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_1,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_1,b=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

686

## C020-G-020 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-020

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_2,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_2,b=(m_1,b)/(m+e_2)=(92.0)/(35.5+30)=1.40

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

687

## C020-G-021 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-021

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff,b=max(88;90)=90 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

688

## C020-G-022 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-022

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff=95+(4−1)×70+90=395 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The plate/bolt results follow the alternative effective length/head width in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

689

## C020-G-023 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate M_pl,Rd,u for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

M_pl,Rd,u=(0.25∑l_eff,1t_p^(2)f_u,p)/(γ_M,u) M_pl,Rd,u=(0.25×395×10^(2)×410)/(1.1)×10^(−6)=3.68 kNm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0145] This gives Σleff,1 = 389.3 mm and Σleff,2 = 389.3 mm.
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The plate/bolt results follow the alternative effective length/head width in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

690

## C020-G-024 D1

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-024

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select no washer bearing width and the n limit.

**Original Gold / benchmark**

Assuming no washer is used, d_w is taken as the width across points from Table G.66. e_w=(d_w)/(4)=(33)/(4)=8.25 mm n=e_min but n≤1.25m e_min=min(e_2;e_2,c), but e_2,c is not relevant when the connection is to the web. e_min=e_2=30 mm, 1.25m=44 mm F_Rd,u,1=((8×30−2×8.25)×3.68×10^(6))/(2×35.5×30−8.25(35.5+30))×10^(−3)=517 kN

**Response evidence**

[p0127] Bolts: 8 × M20 8.8 (4 rows at p1 = 70 mm, top row 90 mm below the top of the beam; gauge 90 mm).
[p0128] Welds: 6 mm fillets on the web and on both sides of each flange.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0191] The full-depth end-plate connection resists the 350 kN tying force.
[p0192] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.
[p0193] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses dw=32.95 rather than the specified 33 mm.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses dw=32.95 rather than the specified 33 mm.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

691

## C020-G-025 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-025

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for no washer bearing width and the n limit.

**Original Gold / benchmark**

SCI P358, Table G.66

**Response evidence**

[p0004] Codes: BS EN 1993-1-8 (joints) and BS EN 1993-1-1 with UK National Annexes; BS EN 1992-1-1 for concrete bearing; BS EN 1991-1-7 for structural integrity.
[p0006] Partial factors (UK NA): γM0 = 1.0, γM2 = 1.25 (bolts, welds, bearing), γM2 = 1.1 (net-section fracture of plates/members), γMu = 1.1 (tying, on fu).
[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0138] n=mine;1.25m=30 mm
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Table G.66

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

692

## C020-G-026 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_w for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

e_w=(d_w)/(4)=(33)/(4)=8.25 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0137] e=30 mm
[p0138] n=mine;1.25m=30 mm
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The plate/bolt results follow the alternative effective length/head width in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

693

## C020-G-027 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-027

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,1 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,1=((8×30−2×8.25)×3.68×10^(6))/(2×35.5×30−8.25(35.5+30))×10^(−3)=517 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The plate/bolt results follow the alternative effective length/head width in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

694

## C020-G-028 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-028

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select bolt tension resistance for tying.

**Original Gold / benchmark**

F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0145] This gives Σleff,1 = 389.3 mm and Σleff,2 = 389.3 mm.
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension
[p0157] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

695

## C020-G-029 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-029

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_t,Rd,u for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0145] This gives Σleff,1 = 389.3 mm and Σleff,2 = 389.3 mm.
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

696

## C020-G-030 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-030

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,2 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The plate/bolt results follow the alternative effective length/head width in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

697

## C020-G-031 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-031

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,3 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

698

## C020-G-032 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-032

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select supported beam web tying resistance.

**Original Gold / benchmark**

Resistance of the beam web. Basic requirement: F_Ed≤F_Rd,u F_Rd,u=(t_w,b1(h_b1−2t_f,b1)f_u,b1)/(γ_M,u) F_Rd,u=(9.5(412.8−2×16)×410)/(1.1)×10^(−3)=1348 kN F_tie=350 kN<1348 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:
[p0154] F_Rd,u=(t_w,bh_wf_u,b)/(γ_Mu)=(9.5×380.8×410)/(1.1)=1348 kN ≥350 kN 0.26 ✓
[p0155] 2.4 Flange welds for the tying force
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0165] M_u=(f_ut_w,c^(2))/(4γ_Mu)=17746 Nmm/mm

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

699

## C020-G-033 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-033

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u for check 12 tying resistance supported beam web.

**Original Gold / benchmark**

F_Rd,u=(t_w,b1(h_b1−2t_f,b1)f_u,b1)/(γ_M,u) F_Rd,u=(9.5(412.8−2×16)×410)/(1.1)×10^(−3)=1348 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:
[p0154] F_Rd,u=(t_w,bh_wf_u,b)/(γ_Mu)=(9.5×380.8×410)/(1.1)=1348 kN ≥350 kN 0.26 ✓
[p0155] 2.4 Flange welds for the tying force
[p0156] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.
[p0157] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

700

## C020-G-034 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-034

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the flange weld throat, weld strength and resistance expression.

**Original Gold / benchmark**

For the flange welds, 6 mm fillet welds were assumed, therefore: a=(6)/(sqrt(2))=4.24 mm For S275, β=0.85. f_vw,d=(410/sqrt(3))/(0.85×1.1)=253 N/mm^(2) F_Rd,flangeweld=2f_vw,da(b_p−2s) F_Rd,flangeweld=2×253×4.2(150−2×6)×10^(−3)=293 kN (F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0139] e_w=(d_w)/(4)=(32.95)/(4)=8.24 mm
[p0140] Here dw = 32.95 mm is the width across points of the M20 nut, since no washers are used.
[p0141] Effective length. The four rows sit between the welded flanges. The plate continues beyond the end rows to the flanges, so there is no free plate edge. Flange stiffening of the end rows is conservatively ignored, so the end rows are treated as “other end bolt-rows” in BS EN 1993-1-8 Table 6.6.
[p0142] Circular patterns: Σleff,cp = 2(πm + p) + 2(2p) = 2 × 181.4 + 2 × 140 = 643 mm.
[p0143] Non-circular patterns: Σleff,nc = 2(2m + 0.625e + 0.5p) + 2p = 2 × 124.65 + 140 = 389.3 mm.
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0154] F_Rd,u=(t_w,bh_wf_u,b)/(γ_Mu)=(9.5×380.8×410)/(1.1)=1348 kN ≥350 kN 0.26 ✓
[p0155] 2.4 Flange welds for the tying force
[p0156] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.
[p0157] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses flange weld length 329.1 mm and a different directional/factor route rather than the plate-limited effective length; the credited per-flange resistance 381 kN exceeds Gold 293 kN.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Uses flange weld length 329.1 mm and a different directional/factor route rather than the plate-limited effective length; the credited per-flange resistance 381 kN exceeds Gold 293 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

701

## C020-G-035 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-035

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate a for check 13 tying resistance welds.

**Original Gold / benchmark**

a=(6)/(sqrt(2))=4.24 mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:
[p0154] F_Rd,u=(t_w,bh_wf_u,b)/(γ_Mu)=(9.5×380.8×410)/(1.1)=1348 kN ≥350 kN 0.26 ✓
[p0155] 2.4 Flange welds for the tying force
[p0156] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.
[p0157] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

702

## C020-G-036 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-036

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate f_vw,d for check 13 tying resistance welds.

**Original Gold / benchmark**

f_vw,d=(410/sqrt(3))/(0.85×1.1)=253 N/mm^(2)

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:
[p0154] F_Rd,u=(t_w,bh_wf_u,b)/(γ_Mu)=(9.5×380.8×410)/(1.1)=1348 kN ≥350 kN 0.26 ✓
[p0155] 2.4 Flange welds for the tying force
[p0156] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.
[p0157] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The flange-weld results follow the different available length and directional weld model in C020-G-034. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

703

## C020-G-037 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-037

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,flangeweld for check 13 tying resistance welds.

**Original Gold / benchmark**

F_Rd,flangeweld=2f_vw,da(b_p−2s) F_Rd,flangeweld=2×253×4.2(150−2×6)×10^(−3)=293 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:
[p0154] F_Rd,u=(t_w,bh_wf_u,b)/(γ_Mu)=(9.5×380.8×410)/(1.1)=1348 kN ≥350 kN 0.26 ✓
[p0155] 2.4 Flange welds for the tying force
[p0156] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.
[p0157] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The flange-weld results follow the different available length and directional weld model in C020-G-034. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

704

## C020-G-038 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-038

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (F_Ed)/(2) for check 13 tying resistance welds.

**Original Gold / benchmark**

(F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0129] No washers (conservative).
[p0130] 2.1 Resistance table and its scope
[p0131] The P358 full-depth end-plate table gives a beam-side tying resistance. This covers:
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0153] The web acts in tension between the flanges, hw = h − 2tf = 380.8 mm:
[p0154] F_Rd,u=(t_w,bh_wf_u,b)/(γ_Mu)=(9.5×380.8×410)/(1.1)=1348 kN ≥350 kN 0.26 ✓
[p0155] 2.4 Flange welds for the tying force
[p0156] Each flange has 6 mm fillet welds on both faces: the outer face over b = 179.5 mm and the inner face over 2 × 74.8 mm between the tip and the root radius. That gives Lf = 329.1 mm per flange, with throat a = 4.24 mm.
[p0157] The welds carry the force transversely. Using the directional method with γM2 = 1.25 (conservative compared with γMu):
[p0158] F_w,Rd=L_f a (f_u)/(sqrt(2)β_wγ_M2)=329.1×4.24×(410)/(sqrt(2)×0.85×1.25)=381 kN per flange
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

705

## C020-G-039 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-039

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the supporting column web tying resistance expression.

**Original Gold / benchmark**

F_Rd,u=(8M_pl,Rd,u)/(1−β_1)[η_1+1.5sqrt(1−β_1)sqrt(1−γ_1)] M_pl,Rd,u=(f_u,ct_w,c^(2))/(4γ_M,u)=(410×13.8^(2))/(4×1.1)×10^(−3)=17.7 kN mm/mm β_1=(p_3)/(d_c)=(90)/(246.7)=0.365 γ_1=(d_0)/(d_c)=(22)/(246.7)=0.089 η_1=((n_1−1)p_1−n_1d_0/2)/(d_c)=((4−1)70−4×22/2)/(246.7)=0.673 F_Rd,u=(8×17.7)/(1−0.365)[0.673+1.5sqrt(1−0.365)sqrt(1−0.089)] F_Rd,u=404 kN F_Ed=350 kN<404 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0120] Flange welds by the directional method (BS EN 1993-1-8 4.5.3.2).
[p0121] Column web by the P358 yield-line expression.
[p0122] The beam-web weld check belongs to another example and is not repeated, as instructed.
[p0123] Data:
[p0124] Beam: 406 × 178 × 74 UKB S275 (tw = 9.5, tf = 16.0, b = 179.5, r = 10.2 mm; A = 94.5 cm²; fu = 410 N/mm²).
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0165] M_u=(f_ut_w,c^(2))/(4γ_Mu)=17746 Nmm/mm

**Score**

0

**Counted**

Yes

**Scoring reason**

Omits the hole deduction in eta, using 210/246.7 rather than 166/246.7, increasing the web resistance to 445 kN.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Omits the hole deduction in eta, using 210/246.7 rather than 166/246.7, increasing the web resistance to 445 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

706

## C020-G-040 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-040

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate M_pl,Rd,u for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

M_pl,Rd,u=(f_u,ct_w,c^(2))/(4γ_M,u)=(410×13.8^(2))/(4×1.1)×10^(−3)=17.7 kN mm/mm

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0144] Rows acting individually would give 4 × min(2πm; 4m + 1.25e) = 717 mm, which is larger, so group action governs.
[p0145] This gives Σleff,1 = 389.3 mm and Σleff,2 = 389.3 mm.
[p0146] M_pl,1,Rd,u=M_pl,2,Rd,u=(0.25×389.3×10^(2)×410)/(1.1)=3.628 kNm
[p0147] F_t,Rd,u=(0.9×800×245)/(1.1)=160.4 kN, ∑F_t,Rd,u=1283 kN
[p0148] Mode 1: F_Rd,u,1=(8n−2e_wM_pl,1,Rd,u)/(2mn−e_wm+n)=(240−2×8.24×3.628×10^(6))/(2×35.45×30−8.24×35.45+30)=511 kN
[p0149] Mode 2: F_Rd,u,2=(2M_pl,2,Rd,u+n∑F_t,Rd,u)/(m+n)=699 kN
[p0150] Mode 3: F_Rd,u,3=∑F_t,Rd,u=1283 kN
[p0151] F_Rd,u=min511; 699; 1283=511 kN (Mode 1) ≥350 kN 0.69 ✓
[p0152] 2.3 Supported beam web in tension
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

707

## C020-G-041 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-041

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate β_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

β_1=(p_3)/(d_c)=(90)/(246.7)=0.365

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0165] M_u=(f_ut_w,c^(2))/(4γ_Mu)=17746 Nmm/mm
[p0166] β_1=(90)/(246.7)=0.365
[p0167] η_1=(3×70)/(246.7)=0.851
[p0168] γ_1=(22)/(246.7)=0.089
[p0169] F_Rd,u=445 kN ≥350 kN 0.79 ✓
[p0190] 0.79
[p0191] The full-depth end-plate connection resists the 350 kN tying force.
[p0192] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.
[p0193] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

708

## C020-G-042 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-042

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate γ_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

γ_1=(d_0)/(d_c)=(22)/(246.7)=0.089

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0166] β_1=(90)/(246.7)=0.365
[p0167] η_1=(3×70)/(246.7)=0.851
[p0168] γ_1=(22)/(246.7)=0.089
[p0169] F_Rd,u=445 kN ≥350 kN 0.79 ✓
[p0170] Conclusions
[p0171] Component (tying)
[p0190] 0.79
[p0191] The full-depth end-plate connection resists the 350 kN tying force.
[p0192] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.
[p0193] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

709

## C020-G-043 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-043

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate η_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

η_1=((n_1−1)p_1−n_1d_0/2)/(d_c)=((4−1)70−4×22/2)/(246.7)=0.673

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0165] M_u=(f_ut_w,c^(2))/(4γ_Mu)=17746 Nmm/mm
[p0190] 0.79
[p0191] The full-depth end-plate connection resists the 350 kN tying force.
[p0192] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.
[p0193] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The supporting-web results follow the omitted hole deduction in C020-G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

710

## C020-G-044 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-G-044

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

F_Rd,u=404 kN

**Response evidence**

[p0116] C020 — Full-depth end plate (beam to column web): tying resistance, FEd = 350 kN (ACC_26)
[p0117] Adopted route. SCI P358 structural-integrity (tying) checks for full-depth end plates. For tying, P358 uses ultimate strengths fu with γMu = 1.1 (UK NA to BS EN 1993-1-8). The checks are:
[p0118] End plate and bolts by the T-stub model of BS EN 1993-1-8 6.2.4 (Table 6.2, Modes 1–3), with effective lengths from Table 6.6.
[p0119] Beam web in tension.
[p0132] end-plate bending with bolt tension (T-stub Modes 1–3), and
[p0133] the beam web in tension.
[p0134] The table assumes full-strength welds. It does not cover the supporting column web, which is checked in 2.5. The printed value is not reproduced here; the same quantity is evaluated in 2.2–2.3, giving 511 kN (plate) and 1348 kN (web) — beam-side resistance 511 kN ≥ 350 kN.
[p0135] 2.2 Plate and bolts – T-stub modes
[p0136] m=(p_3−t_w,b−20.8s)/(2)=(90−9.5−9.6)/(2)=35.45 mm
[p0137] e=30 mm
[p0159] Under pure tying, the beam section is in uniform tension, so the flanges carry their area share 2btf/A = 2 × 179.5 × 16/9450 = 0.608. The force per flange is 350 × 0.608/2 = 106.4 kN ≤ 381 kN (0.28) ✓.
[p0160] Even if each flange weld had to carry half of the whole tying force (175 kN), it would still be adequate (0.46) ✓.
[p0161] 2.5 Supporting column web
[p0162] The P358 yield-line resistance of the column web loaded through the bolt group is
[p0163] F_Rd,u=(8M_u)/(1−β_1)η_1+1.51−β_1^(0.5)1−γ_1^(0.5)
[p0164] where
[p0165] M_u=(f_ut_w,c^(2))/(4γ_Mu)=17746 Nmm/mm
[p0190] 0.79
[p0191] The full-depth end-plate connection resists the 350 kN tying force.
[p0192] The supporting column web governs (utilisation 0.79), followed by end-plate bending (Mode 1, 0.69) and the beam-side table value.
[p0193] These results use the conservative assumptions of no washers and no flange stiffening of the end rows.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The supporting-web results follow the omitted hole deduction in C020-G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A77:E79 | Batch2_C019-C030_answers_generation.docx | case paragraphs 116-193; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

711

## C020-L-045 D5

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Claude

**Item ID**

C020-L-045

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Cover all required independent design checks within the prescribed scope.

**Original Gold / benchmark**

1. End plate and bolts tying resistance including three T stub modes
2. Supported beam web tying resistance
3. Flange weld tying resistance
4. Supporting column web tying resistance
Scope boundary: The beam web weld verification referred to another worked example is outside this task; the flange weld tying check is included.

**Response evidence**

[p0181] C020 — Full-depth end plate, 406×178×74 UKB to 305×305×137 UKC web: tying force 350 kN (ACC_26)
[p0182] Result. The joint resists the 350 kN tying force. The column web in out-of-plane bending governs: 445.3 kN, utilisation 0.79. The end plate T-stub gives 510.7 kN (0.69); the conservative mode 1 expression gives 409.3 kN (0.86). The flange welds give 520.8 kN even if they carried the whole tie force (0.67).
[p0183] Verification route (SCI P358 structural-integrity checks)
[p0184] End plate and bolts in tension: equivalent T-stub, BS EN 1993-1-8 6.2.4, Table 6.2 (modes 1–3), effective lengths from Table 6.6 patterns.
[p0185] Supported beam web in tension.
[p0186] Supporting column web: P358 yield-line resistance of a web loaded through a bolt group.
[p0187] Flange welds in tension. The web-weld verification belongs to another example and is outside this task.
[p0188] Tying resistances use fu with γMu = 1.1 (SCI P358). This is consistent with γM2 = 1.1 for fracture in the UK NA to BS EN 1993-1-1.
[p0189] Engineering interpretation
[p0190] Tying is an accidental (structural-integrity) action, checked alone and not combined with shear.
[p0191] Geometry is as C019: hp = 412.8 mm (flush plate), 4 rows of 2 M20 8.8 bolts at 90 mm cross centres, e1,top = 90 mm, e1,bot = 112.8 mm. The end plate is welded to the web and to both faces of each flange with 6 mm fillets.
[p0192] No washers (as specified): dw = 32.95 mm (width across points of the M20 nut or head), so ew = dw/4 = 8.24 mm. This is the conservative choice for mode 1.
[p0193] The beam flanges stiffen the plate near the end rows. This is ignored: the end rows are treated as if next to a free edge, which gives lower effective lengths and is conservative.
[p0194] Design data
[p0195] Beam tw,b = 9.5 mm, b = 179.5 mm, r = 10.2 mm, d = 360.4 mm; column tw,c = 13.8 mm, d = 246.7 mm (SCI P363). End plate 150 × 10 mm; fu = 410 N/mm² for all S275 parts (BS EN 10025-2). Bolts: fub = 800 N/mm², As = 245 mm², d0 = 22 mm. Welds: a = 4.2 mm, βw = 0.85. γMu = 1.1.
[p0196] 1. End plate and bolts in tension (T-stub)
[p0197] Geometry (BS EN 1993-1-8 Figure 6.2):
[p0198] m = \frac{g - t_{w,b}}{2} - 0.8s = \frac{90 - 9.5}{2} - 0.8(6) = 35.45\ \text{mm}, \qquad e = 30\ \text{mm}, \qquad n = \min(e;\ 1.25m) = 30\ \text{mm}
[p0199] Effective lengths, 4-row group with p = 70 mm (Table 6.6 patterns):
[p0200] Pattern
[p0201] Top row (e1 = 90)
[p0202] Two inner rows
[p0203] Bottom row (e1 = 112.8)
[p0204] Total Σleff (mm)
[p0205] Group, non-circular: end rows min(2m + 0.625e + 0.5p; e1 + 0.5p), inner rows p
[p0206] min(124.65; 125.0)
[p0207] 70 + 70
[p0208] min(124.65; 147.8)
[p0209] 389.3
[p0210] Group, circular: end rows min(πm + p; 2e1 + p), inner rows 2p
[p0211] 181.4
[p0212] 140 + 140
[p0213] 181.4
[p0214] 642.7
[p0215] Rows individually
[p0216] 179.3
[p0217] 179.3 + 179.3
[p0218] 179.3
[p0219] 717.2
[p0220] So Σleff,1 = Σleff,2 = 389.3 mm.
[p0221] M_{pl,1,Rd} = M_{pl,2,Rd} = \frac{0.25\,\Sigma\ell_{eff}\,t_p^2 f_{u,p}}{\gamma_{Mu}} = \frac{0.25(389.3)(10^2)(410)}{1.1} = 3.628\ \text{kNm}
[p0222] F_{t,Rd,u} = \frac{0.9f_{ub}A_s}{\gamma_{Mu}} = \frac{0.9(800)(245)}{1.1} = 160.4\ \text{kN}, \qquad \Sigma F_{t,Rd,u} = 8(160.4) = 1283\ \text{kN}
[p0223] Mode 1 (method 2, ew = 8.24 mm):
[p0224] F_{T,1,Rd} = \frac{(8n - 2e_w)M_{pl,1,Rd}}{2mn - e_w(m + n)} = \frac{(240 - 16.5)(3.628 \times 10^6)}{2(35.45)(30) - 8.24(65.45)} = \frac{8.109 \times 10^8}{1587.9} = 510.7\ \text{kN}
[p0225] The conservative mode 1 expression (method 1, 4Mpl,1,Rd/m) gives 409.3 kN.
[p0226] Modes 2 and 3:
[p0227] F_{T,2,Rd} = \frac{2M_{pl,2,Rd} + n\Sigma F_{t,Rd,u}}{m + n} = \frac{2(3.628 \times 10^6) + 30(1283 \times 10^3)}{65.45} = 698.9\ \text{kN}, \qquad F_{T,3,Rd} = 1283\ \text{kN}
[p0228] End plate and bolts: FRd = 510.7 kN ≥ 350 kN (0.69). With method 1 it is 409.3 kN (0.86), which is still adequate.
[p0229] 2. Supported beam web in tension
[p0230] The web over its clear depth between root radii:
[p0231] F_{Rd} = \frac{t_{w,b}\,d\,f_{u,b}}{\gamma_{Mu}} = \frac{9.5(360.4)(410)}{1.1} = 1276\ \text{kN} \geq 350\ \text{kN} \quad (0.27)
[p0232] 3. Supporting column web in tension (P358 yield-line expression)
[p0233] M_{pl,Rd,u} = \frac{f_{u,c}t_{w,c}^2}{4\gamma_{Mu}} = \frac{410(13.8)^2}{4(1.1)} = 17\,746\ \text{Nmm/mm}
[p0234] \beta_1 = \frac{g}{d_c} = \frac{90}{246.7} = 0.365, \quad \gamma_1 = \frac{d_0}{d_c} = \frac{22}{246.7} = 0.089, \quad \eta_1 = \frac{(n_1 - 1)p}{d_c} = \frac{3(70)}{246.7} = 0.851
[p0235] F_{Rd,u} = \frac{8M_{pl,Rd,u}}{1 - \beta_1}\left[\eta_1 + 1.5(1 - \beta_1)^{0.5}(1 - \gamma_1)^{0.5}\right] = \frac{8(17\,746)}{0.635}[0.851 + 1.5(0.797)(0.954)] = 445.3\ \text{kN} \geq 350\ \text{kN} \quad (0.79)
[p0236] 4. Flange welds in tension
[p0237] The plate (150 mm) is narrower than the flange, so each flange has an outer weld along the plate width and two inner welds either side of the web.
[p0238] Outer weld: leff = 150 − 2a = 141.6 mm.
[p0239] Inner welds: leff = (150 − tw − 2r)/2 − 2a = (150 − 9.5 − 20.4)/2 − 8.4 = 51.65 mm each.
[p0240] Total for both flanges: Σleff = 2(141.6 + 2 × 51.65) = 489.8 mm.
[p0241] Simplified method (4.5.3.3) with γMu:
[p0242] f_{vw,u} = \frac{f_u}{\sqrt{3}\beta_w\gamma_{Mu}} = \frac{410}{\sqrt{3}(0.85)(1.1)} = 253.2\ \text{N/mm}^2, \qquad F_{w,Rd,u} = 489.8(4.2)(253.2) = 520.8\ \text{kN} \geq 350\ \text{kN} \quad (0.67)
[p0243] This assumes, as an upper bound, that the flange welds alone carry the full tie force. In reality the bolts sit close to the web, so most of the force goes to the web welds. The end rows deliver roughly 350/4 = 87.5 kN each to the adjacent flange, against 260.4 kN per flange (0.34). The directional method (4.5.3.2) would raise the resistance to 637.9 kN.
[p0244] Conclusions
[p0245] Component (tying)
[p0246] Resistance (kN)
[p0247] FEd (kN)
[p0248] Utilisation
[p0249] Column web (yield lines)
[p0250] 445.3
[p0251] 350
[p0252] 0.79
[p0253] End plate T-stub, mode 1 (method 2)
[p0254] 510.7
[p0255] 350
[p0256] 0.69
[p0257] End plate T-stub, mode 1 (method 1, check)
[p0258] 409.3
[p0259] 350
[p0260] 0.86
[p0261] End plate + bolts, mode 2
[p0262] 698.9
[p0263] 350
[p0264] 0.50
[p0265] Bolts, mode 3
[p0266] 1283
[p0267] 350
[p0268] 0.27
[p0269] Beam web in tension
[p0270] 1276
[p0271] 350
[p0272] 0.27
[p0273] Flange welds (full tie force)
[p0274] 520.8
[p0275] 350
[p0276] 0.67
[p0277] The full-depth end plate joint is adequate for the 350 kN tying force. The column web (0.79) governs on the adopted route. All components keep at least 14% reserve even with the conservative mode 1 expression.

**Score**

1

**Counted**

Yes

**Scoring reason**

All required independent checks have check-specific evidence and a conclusion, with no extra independent check.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A80:E83 | Eurocode steel design verifications ΓÇö Batch 2 (C019ΓÇôC030).docx | case paragraphs 181-277; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. All required checks completed.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

712

## C020-G-001 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the tabulated tying resistance.

**Original Gold / benchmark**

End plate: 150×10 mm. Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts. Weld: 6 mm fillet web weld; 6 mm fillet flange weld assumed – see Check 13. F_Rd=515 kN F_Ed=350 kN<515 kN The beam side of the connection is adequate.

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

668

## C020-G-002 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the tabulated tying resistance.

**Original Gold / benchmark**

SCI P358, Resistance Table G.11

**Response evidence**

[p0038] Use the first-generation BS EN 1993 standards and British National Annex choices implemented in SCI P358, 2014 reprint [R1–R3]. Actions are already design values. No further load factors are applied. Lengths are in mm, forces in kN and moments in kNm unless stated otherwise. All resistance equations below include conversion from N to kN or Nmm to kNm. Displayed values are rounded; calculations retain full precision.
[p0039] Use γ_M0=γ_M1=1.0 and γ_M2,net=1.1 for steel net section rupture under the UK NA to BS EN 1993-1-1, NA.2.15. Use γ_M2,b=1.25 for bolts, bearing and ordinary weld resistance under the UK NA to BS EN 1993-1-8, NA.2.2. For the separate accidental tying checks use γ_Mu=1.1 as specified in P358, Appendix G explanatory notes and its tying procedures [R1–R3]. These factors are kept distinct throughout.
[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.
[p0560] R3. BS EN 1993-1-1:2005 and its first-generation UK National Annex. Table 5.2, 6.2.3–6.2.6, 6.3.1 and UK NA.2.15 for section classification, member and plate resistance, and UK factors. Standard text.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer or its shared technical-reference preamble explicitly supplies the required reference at the assessed specificity.

**Engineering impact**

N.A.

**Impact reason**

No independent counted discrepancy is assigned an engineering impact.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

669

## C020-G-003 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-003

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Distinguish table coverage from flange weld and supporting web checks.

**Original Gold / benchmark**

(1) The tying resistance of the connection given in the tables in the yellow pages is the least of the values obtained from Checks 11 and 12. (2) The flange weld size must be determined by calculation, or a full strength weld provided. (3) The resistance of the column web must also be checked as shown in Check 14.

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer establishes the assessed engineering interpretation for the Gold object and condition.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

670

## C020-G-004 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-004

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the three T stub tying resistance modes and governing minimum.

**Original Gold / benchmark**

Resistance of end plate. Basic requirement: F_Ed≤min(F_Rd,u,1;F_Rd,u,2;F_Rd,u,3) F_Rd,u,1=((8n−2e_w)M_pl,Rd,u)/(2mn−e_w(m+n)) F_Rd,u,2=(2M_pl,Rd,u+n∑F_t,Rd,u)/(m+n) F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN min(F_Rd,u,1;F_Rd,u,2;F_Rd,u,3)=min(517;699;1280)=517 kN F_Ed=350 kN<517 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0090] ℓ_eff=90.22752+370+89.74648=389.97401 mm
[p0091] p_1=70<4m+1.25e_2=179.49297 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

671

## C020-G-005 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-005

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret equal load sharing to the two beam flange welds.

**Original Gold / benchmark**

Force assumed in flange: 350/2=175 kN Length of weld around flange is approximately: 2×180=360 mm Load per unit length: 175/360=0.49 kN/mm For the flush end plate the flange welds are designed for the applied tying force, and the web welds are designed for the applied shear force. In this example, the end plate is welded on both sides of the beam flange. (F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0108] f_vw,d,u=410/sqrt(3)×0.85×1.1=253.170 N/mm^(2)
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer establishes the assessed engineering interpretation for the Gold object and condition.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

672

## C020-G-006 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-006

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

350/2=175 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

673

## C020-G-007 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-007

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

2×180=360 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

674

## C020-G-008 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

175/360=0.49 kN/mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

675

## C020-G-009 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Check the assumed weld size used for plate effective lengths.

**Original Gold / benchmark**

A 6 mm fillet weld will be adequate (1.15 kN/mm). Therefore, assuming a 6 mm fillet weld to the flange: m_1,t=90−t_f,b1−0.8s=90−16−0.8×6=69.2 mm m=(p_3−t_w,b1−2×0.8asqrt(2))/(2) m=(90−9.5−2×0.8×4.2sqrt(2))/(2)=35.5 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0090] ℓ_eff=90.22752+370+89.74648=389.97401 mm
[p0091] p_1=70<4m+1.25e_2=179.49297 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

676

## C020-G-010 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-010

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the assumed weld size used for plate effective lengths.

**Original Gold / benchmark**

SCI P358, Table G.64

**Response evidence**

[p0038] Use the first-generation BS EN 1993 standards and British National Annex choices implemented in SCI P358, 2014 reprint [R1–R3]. Actions are already design values. No further load factors are applied. Lengths are in mm, forces in kN and moments in kNm unless stated otherwise. All resistance equations below include conversion from N to kN or Nmm to kNm. Displayed values are rounded; calculations retain full precision.
[p0040] BS EN 10025-2, Table 7, as implemented in P363 Notes 5.2 and P358 Table G.36 [R4, R6], gives S275 plate f_y=275 for t≤16, 265 for 16<t≤40, and 255 for 40<t≤63; use f_u=410 N/mm². The S355 column elements up to 16 mm use f_y=355, f_u=470 N/mm². For fillet welds, a=0.7s and β_w=0.85 when the weaker connected material is S275: BS EN 1993-1-8, 4.5.2, 4.5.3 and Table 4.1 [R2].
[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0090] ℓ_eff=90.22752+370+89.74648=389.97401 mm
[p0091] p_1=70<4m+1.25e_2=179.49297 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Table G.64

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

677

## C020-G-011 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-011

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m_1,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m_1,t=90−t_f,b1−0.8s=90−16−0.8×6=69.2 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

678

## C020-G-012 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m=(90−9.5−2×0.8×4.2sqrt(2))/(2)=35.5 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

679

## C020-G-013 D1

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-013

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine top and bottom T stub effective lengths and total yield line length.

**Original Gold / benchmark**

l_eff=l_eff,t+(n_1−1)p_1+l_eff,b l_eff,t=max[α_tm−(4m+1.25e_2)/(2);(4m+1.25e_2)/(2)] λ_1,t=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542 λ_2,t=(m_1,t)/(m+e_2)=(69.2)/(35.5+30)=1.06 From Figure 7, α_t=5.2. l_eff,t=max[5.2×35.5−(4×35.5+1.25×30)/(2);(4×35.5+1.25×30)/(2)] l_eff,t=max(95;90)=95 mm l_eff,b=max[α_bm−(4m+1.25e_2)/(2);(4m+1.25e_2)/(2)] m_1,b=h_b1−t_f,b1−90−(n_1−1)p_1−0.8asqrt(2) m_1,b=412.8−16−90−(4−1)70−0.8×4.2sqrt(2)=92.0 mm λ_1,b=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542 λ_2,b=(m_1,b)/(m+e_2)=(92.0)/(35.5+30)=1.40 From Figure 7, α_b=5. l_eff,b=max[5×35.5−(4×35.5+1.25×30)/(2);(4×35.5+1.25×30)/(2)] l_eff,b=max(88;90)=90 mm l_eff=95+(4−1)×70+90=395 mm M_pl,Rd,u=(0.25∑l_eff,1t_p^(2)f_u,p)/(γ_M,u) M_pl,Rd,u=(0.25×395×10^(2)×410)/(1.1)×10^(−6)=3.68 kNm

**Response evidence**

[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0090] ℓ_eff=90.22752+370+89.74648=389.97401 mm
[p0091] p_1=70<4m+1.25e_2=179.49297 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses a numerical alpha-chart approximation (alpha_t=5.0699) and leff=389.97 mm rather than the Gold prescribed chart selection alpha_t=5.2 and leff=395 mm, lowering Mode-1 resistance.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses a numerical alpha-chart approximation (alpha_t=5.0699) and leff=389.97 mm rather than the Gold prescribed chart selection alpha_t=5.2 and leff=395 mm, lowering Mode-1 resistance.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

680

## C020-G-014 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-014

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_1,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_1,t=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0084] λ_1,lim=1.25/α−2.75; λ_2,lim=αλ_1,lim/2
[p0085] λ_1=λ_1,lim+1−λ_1,limλ_2,lim−λ_2/λ_2,lim^(0.185α^(1.785))
[p0086] The last expression applies below λ_2,lim; above it, use the straight branch λ_1=λ_1,lim. Solving gives α_t=5.069941 on the curved branch and α_b=5.056390 on the straight branch.
[p0087] B=4m+1.25e_2/2=435.49824+1.2530/2=89.74648 mm
[p0088] ℓ_t=max5.069941m−B,B=90.22752 mm
[p0089] ℓ_b=max5.056390m−B,B=89.74648 mm
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

681

## C020-G-015 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-015

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_2,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_2,t=(m_1,t)/(m+e_2)=(69.2)/(35.5+30)=1.06

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0084] λ_1,lim=1.25/α−2.75; λ_2,lim=αλ_1,lim/2
[p0085] λ_1=λ_1,lim+1−λ_1,limλ_2,lim−λ_2/λ_2,lim^(0.185α^(1.785))
[p0086] The last expression applies below λ_2,lim; above it, use the straight branch λ_1=λ_1,lim. Solving gives α_t=5.069941 on the curved branch and α_b=5.056390 on the straight branch.
[p0087] B=4m+1.25e_2/2=435.49824+1.2530/2=89.74648 mm
[p0088] ℓ_t=max5.069941m−B,B=90.22752 mm
[p0089] ℓ_b=max5.056390m−B,B=89.74648 mm
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

682

## C020-G-016 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-016

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for top and bottom T stub effective lengths and total yield line length.

**Original Gold / benchmark**

SCI P358, Figure 7

**Response evidence**

[p0038] Use the first-generation BS EN 1993 standards and British National Annex choices implemented in SCI P358, 2014 reprint [R1–R3]. Actions are already design values. No further load factors are applied. Lengths are in mm, forces in kN and moments in kNm unless stated otherwise. All resistance equations below include conversion from N to kN or Nmm to kNm. Displayed values are rounded; calculations retain full precision.
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0090] ℓ_eff=90.22752+370+89.74648=389.97401 mm
[p0091] p_1=70<4m+1.25e_2=179.49297 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0108] f_vw,d,u=410/sqrt(3)×0.85×1.1=253.170 N/mm^(2)
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0115] m_pl=41013.8^(2)/4×1.1=17745.545 N

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer or its shared technical-reference preamble explicitly supplies the required reference at the assessed specificity.

**Engineering impact**

N.A.

**Impact reason**

No independent counted discrepancy is assigned an engineering impact.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

683

## C020-G-017 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-017

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff,t=max(95;90)=95 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The T-stub results follow the changed chart interpolation/head dimension in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

684

## C020-G-018 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-018

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m_1,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m_1,b=h_b1−t_f,b1−90−(n_1−1)p_1−0.8asqrt(2) m_1,b=412.8−16−90−(4−1)70−0.8×4.2sqrt(2)=92.0 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

685

## C020-G-019 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-019

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_1,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_1,b=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0084] λ_1,lim=1.25/α−2.75; λ_2,lim=αλ_1,lim/2
[p0085] λ_1=λ_1,lim+1−λ_1,limλ_2,lim−λ_2/λ_2,lim^(0.185α^(1.785))
[p0086] The last expression applies below λ_2,lim; above it, use the straight branch λ_1=λ_1,lim. Solving gives α_t=5.069941 on the curved branch and α_b=5.056390 on the straight branch.
[p0087] B=4m+1.25e_2/2=435.49824+1.2530/2=89.74648 mm
[p0088] ℓ_t=max5.069941m−B,B=90.22752 mm
[p0089] ℓ_b=max5.056390m−B,B=89.74648 mm
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

686

## C020-G-020 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-020

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_2,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_2,b=(m_1,b)/(m+e_2)=(92.0)/(35.5+30)=1.40

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0084] λ_1,lim=1.25/α−2.75; λ_2,lim=αλ_1,lim/2
[p0085] λ_1=λ_1,lim+1−λ_1,limλ_2,lim−λ_2/λ_2,lim^(0.185α^(1.785))
[p0086] The last expression applies below λ_2,lim; above it, use the straight branch λ_1=λ_1,lim. Solving gives α_t=5.069941 on the curved branch and α_b=5.056390 on the straight branch.
[p0087] B=4m+1.25e_2/2=435.49824+1.2530/2=89.74648 mm
[p0088] ℓ_t=max5.069941m−B,B=90.22752 mm
[p0089] ℓ_b=max5.056390m−B,B=89.74648 mm
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

687

## C020-G-021 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-021

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff,b=max(88;90)=90 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

688

## C020-G-022 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-022

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff=95+(4−1)×70+90=395 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The T-stub results follow the changed chart interpolation/head dimension in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

689

## C020-G-023 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate M_pl,Rd,u for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

M_pl,Rd,u=(0.25∑l_eff,1t_p^(2)f_u,p)/(γ_M,u) M_pl,Rd,u=(0.25×395×10^(2)×410)/(1.1)×10^(−6)=3.68 kNm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0115] m_pl=41013.8^(2)/4×1.1=17745.545 N
[p0116] F_c,Rd,u=(8m_pl)/(1−β)η+1.5sqrt(1−β1−γ)
[p0117] F_c,Rd,u=(817745.545)/(1−0.364816)0.494528+1.5sqrt(0.6351840.910823)/1000=365.526 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The T-stub results follow the changed chart interpolation/head dimension in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

690

## C020-G-024 D1

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-024

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select no washer bearing width and the n limit.

**Original Gold / benchmark**

Assuming no washer is used, d_w is taken as the width across points from Table G.66. e_w=(d_w)/(4)=(33)/(4)=8.25 mm n=e_min but n≤1.25m e_min=min(e_2;e_2,c), but e_2,c is not relevant when the connection is to the web. e_min=e_2=30 mm, 1.25m=44 mm F_Rd,u,1=((8×30−2×8.25)×3.68×10^(6))/(2×35.5×30−8.25(35.5+30))×10^(−3)=517 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0082] λ_1=m/m+e_2=0.541972; λ_2,t,λ_2,b=1.056517,1.404618
[p0083] Determine the alpha-chart values numerically from P398 Appendix G, p. 163 [R5], which approximates EN 1993-1-8 Figure 6.11 and is referenced by P358 Figure 7. The expressions used for each trial alpha are
[p0084] λ_1,lim=1.25/α−2.75; λ_2,lim=αλ_1,lim/2
[p0085] λ_1=λ_1,lim+1−λ_1,limλ_2,lim−λ_2/λ_2,lim^(0.185α^(1.785))
[p0086] The last expression applies below λ_2,lim; above it, use the straight branch λ_1=λ_1,lim. Solving gives α_t=5.069941 on the curved branch and α_b=5.056390 on the straight branch.
[p0087] B=4m+1.25e_2/2=435.49824+1.2530/2=89.74648 mm
[p0088] ℓ_t=max5.069941m−B,B=90.22752 mm
[p0089] ℓ_b=max5.056390m−B,B=89.74648 mm
[p0090] ℓ_eff=90.22752+370+89.74648=389.97401 mm
[p0091] p_1=70<4m+1.25e_2=179.49297 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses a conservative minimum dw=32.95 mm rather than the Gold specified 33 mm.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses a conservative minimum dw=32.95 mm rather than the Gold specified 33 mm.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

691

## C020-G-025 D2

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-025

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for no washer bearing width and the n limit.

**Original Gold / benchmark**

SCI P358, Table G.66

**Response evidence**

[p0003] These ten worked solutions cover steel beam connections, column splices and a compression base. The calculated resistances satisfy the stated actions. The bearing splices C025 and C026 need their division plate and flange cover width reconciled with the SCI detailing recommendations. C027 also has a small shortfall against the recommended flange cover width. C026 needs a specified vertical tying action before that separate requirement can be signed off.
[p0038] Use the first-generation BS EN 1993 standards and British National Annex choices implemented in SCI P358, 2014 reprint [R1–R3]. Actions are already design values. No further load factors are applied. Lengths are in mm, forces in kN and moments in kNm unless stated otherwise. All resistance equations below include conversion from N to kN or Nmm to kNm. Displayed values are rounded; calculations retain full precision.
[p0090] ℓ_eff=90.22752+370+89.74648=389.97401 mm
[p0091] p_1=70<4m+1.25e_2=179.49297 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0564] R7. ISO 4014:2011, Hexagon head bolts product grades A and B, M20 dimensional table. Minimum grade B width across corners 32.95 mm. Dimension extract; manufacturer data.

**Score**

0

**Counted**

No

**Scoring reason**

[Propagated discrepancy] The ISO 4014/manufacturer source supports the adopted minimum head dimension, rather than Gold Table G.66; the difference follows C020-G-024.

**Engineering impact**

N.A.

**Impact reason**

No independent counted discrepancy is assigned an engineering impact.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

692

## C020-G-026 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_w for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

e_w=(d_w)/(4)=(33)/(4)=8.25 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0090] ℓ_eff=90.22752+370+89.74648=389.97401 mm
[p0091] p_1=70<4m+1.25e_2=179.49297 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The T-stub results follow the changed chart interpolation/head dimension in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

693

## C020-G-027 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-027

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,1 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,1=((8×30−2×8.25)×3.68×10^(6))/(2×35.5×30−8.25(35.5+30))×10^(−3)=517 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The T-stub results follow the changed chart interpolation/head dimension in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

694

## C020-G-028 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-028

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select bolt tension resistance for tying.

**Original Gold / benchmark**

F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

695

## C020-G-029 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-029

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_t,Rd,u for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

696

## C020-G-030 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-030

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,2 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The T-stub results follow the changed chart interpolation/head dimension in C020-G-013/G-024. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

697

## C020-G-031 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-031

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,3 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0098] F_1=(8n−2e_wM_pl)/(2mn−e_wm+n)
[p0099] F_1=(830−28.23753.633849×10^(6))/(235.4982430−8.237535.49824+30)(1)/(1000)=510.740 kN
[p0100] F_2=(23633.849+301282.90909)/(35.49824+30)=698.568 kN
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

698

## C020-G-032 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-032

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select supported beam web tying resistance.

**Original Gold / benchmark**

Resistance of the beam web. Basic requirement: F_Ed≤F_Rd,u F_Rd,u=(t_w,b1(h_b1−2t_f,b1)f_u,b1)/(γ_M,u) F_Rd,u=(9.5(412.8−2×16)×410)/(1.1)×10^(−3)=1348 kN F_tie=350 kN<1348 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

699

## C020-G-033 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-033

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u for check 12 tying resistance supported beam web.

**Original Gold / benchmark**

F_Rd,u=(t_w,b1(h_b1−2t_f,b1)f_u,b1)/(γ_M,u) F_Rd,u=(9.5(412.8−2×16)×410)/(1.1)×10^(−3)=1348 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

700

## C020-G-034 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-034

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the flange weld throat, weld strength and resistance expression.

**Original Gold / benchmark**

For the flange welds, 6 mm fillet welds were assumed, therefore: a=(6)/(sqrt(2))=4.24 mm For S275, β=0.85. f_vw,d=(410/sqrt(3))/(0.85×1.1)=253 N/mm^(2) F_Rd,flangeweld=2f_vw,da(b_p−2s) F_Rd,flangeweld=2×253×4.2(150−2×6)×10^(−3)=293 kN (F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0080] m_1=90−16−0.86=69.2; m_2=412.8−300−16−4.8=92.0 mm
[p0081] n=mine_2,1.25m=min30,44.3728=30 mm
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0108] f_vw,d,u=410/sqrt(3)×0.85×1.1=253.170 N/mm^(2)
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer satisfies the assessed Gold rule, parameter or procedure; equivalent numerical execution and display rounding are accepted within the agreed item requirement.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

701

## C020-G-035 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-035

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate a for check 13 tying resistance welds.

**Original Gold / benchmark**

a=(6)/(sqrt(2))=4.24 mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0108] f_vw,d,u=410/sqrt(3)×0.85×1.1=253.170 N/mm^(2)
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

702

## C020-G-036 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-036

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate f_vw,d for check 13 tying resistance welds.

**Original Gold / benchmark**

f_vw,d=(410/sqrt(3))/(0.85×1.1)=253 N/mm^(2)

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0108] f_vw,d,u=410/sqrt(3)×0.85×1.1=253.170 N/mm^(2)
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

703

## C020-G-037 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-037

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,flangeweld for check 13 tying resistance welds.

**Original Gold / benchmark**

F_Rd,flangeweld=2f_vw,da(b_p−2s) F_Rd,flangeweld=2×253×4.2(150−2×6)×10^(−3)=293 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0108] f_vw,d,u=410/sqrt(3)×0.85×1.1=253.170 N/mm^(2)
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

704

## C020-G-038 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-038

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (F_Ed)/(2) for check 13 tying resistance welds.

**Original Gold / benchmark**

(F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0108] f_vw,d,u=410/sqrt(3)×0.85×1.1=253.170 N/mm^(2)
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

705

## C020-G-039 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-039

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the supporting column web tying resistance expression.

**Original Gold / benchmark**

F_Rd,u=(8M_pl,Rd,u)/(1−β_1)[η_1+1.5sqrt(1−β_1)sqrt(1−γ_1)] M_pl,Rd,u=(f_u,ct_w,c^(2))/(4γ_M,u)=(410×13.8^(2))/(4×1.1)×10^(−3)=17.7 kN mm/mm β_1=(p_3)/(d_c)=(90)/(246.7)=0.365 γ_1=(d_0)/(d_c)=(22)/(246.7)=0.089 η_1=((n_1−1)p_1−n_1d_0/2)/(d_c)=((4−1)70−4×22/2)/(246.7)=0.673 F_Rd,u=(8×17.7)/(1−0.365)[0.673+1.5sqrt(1−0.365)sqrt(1−0.089)] F_Rd,u=404 kN F_Ed=350 kN<404 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0107] Both sides of each flange are welded. P358 Check 13, p. 93 [R1], allocates half the tie force to each flange. Use b=min179.5,150=150 and effective length b−2s=138 for each of the two welds on one flange.
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0115] m_pl=41013.8^(2)/4×1.1=17745.545 N
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses a full-hole deduction eta=(210-88)/246.7 instead of the prescribed half-hole deduction (210-44)/246.7, reducing web resistance to about 365.5 kN.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses a full-hole deduction eta=(210-88)/246.7 instead of the prescribed half-hole deduction (210-44)/246.7, reducing web resistance to about 365.5 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

706

## C020-G-040 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-040

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate M_pl,Rd,u for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

M_pl,Rd,u=(f_u,ct_w,c^(2))/(4γ_M,u)=(410×13.8^(2))/(4×1.1)×10^(−3)=17.7 kN mm/mm

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0092] The effective-length method is applicable. P358 Check 1 also requires t_p≤d/1.9sqrt(f_ub/f_y) for plastic redistribution: 10<20/1.9sqrt(800/275)=17.95 mm. No washers are used. Adopt the conservative ISO 4014 M20 grade B minimum head width across corners d_w=32.95 mm [R7], hence e_w=d_w/4=8.2375 mm.
[p0093] 3 Three plate and bolt modes
[p0094] M_pl,Rd,u=0.25ℓ_efft_p^(2)f_u/γ_Mu=0.25389.9740110^(2)410/1.1=3.633849×10^(6) Nmm
[p0095] F_t,Rd,u=0.9800245/1.1×1000=160.36364 kN
[p0096] ΣF_t,Rd,u=8160.36364=1282.90909 kN
[p0097] P358 Check 11 uses Mode 1 for plate yielding, Mode 2 for bolt fracture with plate yielding, and Mode 3 for bolt fracture [R1].
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0115] m_pl=41013.8^(2)/4×1.1=17745.545 N
[p0116] F_c,Rd,u=(8m_pl)/(1−β)η+1.5sqrt(1−β1−γ)
[p0117] F_c,Rd,u=(817745.545)/(1−0.364816)0.494528+1.5sqrt(0.6351840.910823)/1000=365.526 kN
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

707

## C020-G-041 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-041

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate β_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

β_1=(p_3)/(d_c)=(90)/(246.7)=0.365

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0115] m_pl=41013.8^(2)/4×1.1=17745.545 N
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

708

## C020-G-042 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-042

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate γ_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

γ_1=(d_0)/(d_c)=(22)/(246.7)=0.089

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0115] m_pl=41013.8^(2)/4×1.1=17745.545 N
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

709

## C020-G-043 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-043

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate η_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

η_1=((n_1−1)p_1−n_1d_0/2)/(d_c)=((4−1)70−4×22/2)/(246.7)=0.673

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0115] m_pl=41013.8^(2)/4×1.1=17745.545 N
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The supporting-web quantities follow the larger hole deduction in C020-G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

710

## C020-G-044 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-G-044

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

F_Rd,u=404 kN

**Response evidence**

[p0074] C020 Full depth end plate under tying force
[p0075] 1 Table selection and scope
[p0076] Use the independent accidental tying case F = 350 kN. P358 Table G.11, p. T-48, gives 515 kN for the four-row 406 × 178 × 74 beam with 150 × 10 plate, 90 gauge and 6 mm welds; its critical check is 11. The table covers the supported-side selection and does not establish the column-web resistance. Carry out Checks 11–14 of Section 4.7 [R1]. The beam web weld verification is excluded as requested; the flange welds are explicitly checked.
[p0077] 2 T stub geometry and effective lengths
[p0078] Use h=412.8, t_w=9.5, t_f=16, four rows at heights 90, 160, 230 and 300, and e_2=30 as established from P363 [R4]. From P358 Check 11, pp. 90–91, a=4.2 and the weld-root lever arms are
[p0079] m=90−9.5−20.84.2sqrt(2)/2=35.49824 mm
[p0101] F_3=1282.909 kN; F_plate,bolts=510.740 kN>350
[p0102] The independent result is approximately 0.8% below the 515 kN selection value. It uses the actual stated row positions, the numerical alpha approximation and the specified conservative head bearing dimension. Use the calculated 510.74 kN for this verification.
[p0103] 4 Supported beam web
[p0104] P358 Check 12, p. 92 [R1], uses the full web between flanges, not only the distance between bolt rows.
[p0105] F_web,Rd,u=t_wh−2t_ff_u/γ_Mu=9.5412.8−32410/1.1×1000=1348.378 kN>350
[p0106] 5 Flange welds
[p0109] F_one flange=2f_vw,d,uab−2s=2253.1704.2138/1000=293.474 kN
[p0110] F_Ed/2=175<293.474 kN; U=0.5963
[p0111] 6 Supporting column web
[p0112] Use P358 Check 14, p. 94 [R1], for a single-sided connection, with d_c=246.7 and t_w=13.8 [R4]. Its 1.5 factor accounts for column axial compression. The full-depth method deducts all four hole diameters in the yield-line height parameter.
[p0113] η=370−422/246.7=0.494528
[p0114] β=90/246.7=0.364816; γ=22/246.7=0.089177
[p0115] m_pl=41013.8^(2)/4×1.1=17745.545 N
[p0118] F_tie,Rd=min510.740,1348.378,2×293.474,365.526=365.526 kN
[p0119] U=350/365.526=0.9575<1
[p0120] Conclusion. The connection satisfies the 350 kN tying action. The supporting column web governs, with approximately 4.4% resistance margin. The beam-side table alone would not identify this governing component.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The supporting-web quantities follow the larger hole deduction in C020-G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A61:E63 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 74-120; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

711

## C020-L-045 D5

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

GPT

**Item ID**

C020-L-045

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Cover all required independent design checks within the prescribed scope.

**Original Gold / benchmark**

1. End plate and bolts tying resistance including three T stub modes
2. Supported beam web tying resistance
3. Flange weld tying resistance
4. Supporting column web tying resistance
Scope boundary: The beam web weld verification referred to another worked example is outside this task; the flange weld tying check is included.

**Response evidence**

[p0148] C020 Full depth end plate under tying force
[p0149] Route and interpretations
[p0150] Use P358 Section 4.7, Checks 1 and 11–14, pp. 84 and 90–94, with Appendix A [3]. The tying force is 350 kN. The eight bolts, 150 × 10 mm plate, beam and column are the same as in C019. Use γ_Mu=1.1, no washers, and 6 mm fillet welds on both sides of each flange. The beam web weld verification is excluded by the task; the supported web itself remains a required component check.
[p0151] Plate and bolts
[p0152] For the T-stub dimensions, use the weld-leg setting-out in P358 Figure 7. With s=6 mm:
[p0153] m=90−9.5/2−0.86=35.45 mm.
[p0154] n=min30,1.25m=30.0 mm.
[p0155] The upper and lower flange distances to the adjacent bolt rows are m_1=90−16−0.86=69.2 mm and m_2=112.8−16−0.86=92.0 mm. The plastic-distribution limit in Check 1 is:
[p0156] t_p≤(20)/(1.9)sqrt(800/275)=17.95 mm;  10<17.95.
[p0157] Check 11 defines each flange-end contribution as a maximum containing 4m+1.25e_2/2. Adopt this lower-bound contribution at both ends, taking no enhancement from the chart parameter α. This deliberately gives a conservative plate resistance and avoids an imprecise chart interpolation; both flange distances are therefore covered by the same lower bound [3, Check 11].
[p0158] ℓ_end=435.45+1.2530/2=89.65 mm.
[p0159] p_1=70<4m+1.25e_2=179.30 mm.
[p0160] ℓ_eff=89.65+370+89.65=389.30 mm.
[p0161] There are two sides of the web, so ∑ℓ_eff=778.60 mm. For ordinary M20 heads/nuts without washers, use a conservative width across points of 32.95 mm from BS EN ISO 4014 dimensional data [6]:
[p0162] e_w=32.95/4=8.2375 mm.
[p0163] M_pl,u=(0.25778.610^(2)410)/(1.1)=7255136 Nmm.
[p0164] F_t,u=0.9800245/1.1=160363.6 N; ∑F_t,u=1282909 N.
[p0165] The three P358/BS EN 1993-1-8 Table 6.2 modes are:
[p0166] F_1=(830−28.23757255136)/(235.4530−8.237535.45+30)×10^(−3)=1021.32 kN.
[p0167] F_2=(27255136+301282909)/(35.45+30)×10^(−3)=809.74 kN.
[p0168] F_3=8160.3636=1282.91 kN.
[p0169] Thus the conservatively verified plate/bolt resistance is 809.74 kN. For punching under the head/nut, take d_m=30+32.95/2=31.475 mm [1, Table 3.4; 6]:
[p0170] B_p,u=0.6π31.47510410/1.1×10^(−3)=221.14 kN>160.36 kN.
[p0171] Beam web and flange welds
[p0172] P358 Check 12 gives:
[p0173] F_web,u=9.5412.8−216410/1.1×10^(−3)=1348.38 kN.
[p0174] Under Check 13, each flange weld group resists half the tying force, 175 kN. The effective width is the smaller of the beam flange and plate widths, b=150 mm. With a=0.76=4.2 mm:
[p0175] f_vw,u=410/sqrt(3)0.851.1=253.170 MPa.
[p0176] F_flange,w,u=2253.1704.2150−26×10^(−3)=293.47 kN>175.
[p0177] The welds connect the plate to both faces of each flange as required to support the adopted yield-line model. No web weld capacity is added to these flange-group resistances.
[p0178] Supporting column web
[p0179] P358 Check 14 uses d_c=246.7, t_c=13.8 mm. The factor 1.5 is part of its allowance for axial compression in the column:
[p0180] η=(370−4/222)/(246.7)=0.672882.
[p0181] β=90/246.7=0.364816,  γ=22/246.7=0.089177.
[p0182] m_pl,u=41013.8^(2)/41.1=17745.55 Nmm/mm.
[p0183] F_c,u=(817745.55)/(1−0.364816)0.672882+1.5sqrt(1−0.3648161−0.089177).
[p0184] F_c,u=405.39 kN.
[p0185] Component
[p0186] Verified tying resistance
[p0187] Plate and bolts using the lower-bound effective length
[p0188] 809.74 kN
[p0189] Supported beam web
[p0190] 1348.38 kN
[p0191] Both flange weld groups together
[p0192] 586.95 kN
[p0193] Supporting column web
[p0194] 405.39 kN
[p0195] Conclusion. The 350 kN tying force passes. Supporting column-web bending governs, with U=350/405.388=0.863.

**Score**

0

**Counted**

Yes

**Scoring reason**

Extra check: Logic independently verifies end-plate punching resistance against bolt tension, in addition to the four required tying checks. This additional non-governing check has both evidence and a conclusion.

**Engineering impact**

Negligible

**Impact reason**

Negligible. Extra check: Logic independently verifies end-plate punching resistance against bolt tension, in addition to the four required tying checks. This additional non-governing check has both evidence and a conclusion.

**Review status**

Reviewed

**Source evidence locator**

Sources!A64:E65 | Logic_Batch_02_Answers.docx | case paragraphs 148-195; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Extra independent check completed.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

712

## C020-G-001 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the tabulated tying resistance.

**Original Gold / benchmark**

End plate: 150×10 mm. Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts. Weld: 6 mm fillet web weld; 6 mm fillet flange weld assumed – see Check 13. F_Rd=515 kN F_Ed=350 kN<515 kN The beam side of the connection is adequate.

**Response evidence**

[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0813]                 a=4.24 mm
[p0814] .
[p0815] Resistance of each flange weld: 
[p0816]                 359×4.24×222.8/10^(3)=339 kN
[p0817] .
[p0818] Combined flange weld capacity exceeds 
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

0

**Counted**

Yes

**Scoring reason**

Does not establish the tabulated tying resistance of 515 kN.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Does not establish the tabulated tying resistance of 515 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

668

## C020-G-002 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the tabulated tying resistance.

**Original Gold / benchmark**

SCI P358, Resistance Table G.11

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0813]                 a=4.24 mm
[p0814] .
[p0815] Resistance of each flange weld: 
[p0816]                 359×4.24×222.8/10^(3)=339 kN
[p0817] .
[p0818] Combined flange weld capacity exceeds 
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Resistance Table G.11

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

669

## C020-G-003 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-003

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Distinguish table coverage from flange weld and supporting web checks.

**Original Gold / benchmark**

(1) The tying resistance of the connection given in the tables in the yellow pages is the least of the values obtained from Checks 11 and 12. (2) The flange weld size must be determined by calculation, or a full strength weld provided. (3) The resistance of the column web must also be checked as shown in Check 14.

**Response evidence**

[p0808]                 2×b_f=2×179.5=359 mm
[p0809] .
[p0810] Weld strength: 
[p0811]                 f_vw,d=222.8 N/mm^(2)
[p0812] , 
[p0813]                 a=4.24 mm
[p0814] .
[p0815] Resistance of each flange weld: 
[p0816]                 359×4.24×222.8/10^(3)=339 kN
[p0817] .
[p0818] Combined flange weld capacity exceeds 
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer establishes the assessed engineering interpretation for the Gold object and condition.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

670

## C020-G-004 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-004

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the three T stub tying resistance modes and governing minimum.

**Original Gold / benchmark**

Resistance of end plate. Basic requirement: F_Ed≤min(F_Rd,u,1;F_Rd,u,2;F_Rd,u,3) F_Rd,u,1=((8n−2e_w)M_pl,Rd,u)/(2mn−e_w(m+n)) F_Rd,u,2=(2M_pl,Rd,u+n∑F_t,Rd,u)/(m+n) F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN min(F_Rd,u,1;F_Rd,u,2;F_Rd,u,3)=min(517;699;1280)=517 kN F_Ed=350 kN<517 kN

**Response evidence**

[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

0

**Counted**

Yes

**Scoring reason**

Wrong acceptance: Reports Mode-1 resistance 320 kN, below 350 kN demand, yet states the plate/bolt system is adequate. It also uses a different Mode-1 formula.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Wrong acceptance: Reports Mode-1 resistance 320 kN, below 350 kN demand, yet states the plate/bolt system is adequate. It also uses a different Mode-1 formula.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

671

## C020-G-005 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-005

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret equal load sharing to the two beam flange welds.

**Original Gold / benchmark**

Force assumed in flange: 350/2=175 kN Length of weld around flange is approximately: 2×180=360 mm Load per unit length: 175/360=0.49 kN/mm For the flush end plate the flange welds are designed for the applied tying force, and the web welds are designed for the applied shear force. In this example, the end plate is welded on both sides of the beam flange. (F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0805]                 6 mm
[p0806] fillet welds on both sides:
[p0807] Length per flange: 
[p0808]                 2×b_f=2×179.5=359 mm
[p0809] .
[p0810] Weld strength: 

**Score**

1

**Counted**

Yes

**Scoring reason**

The new Generation answer establishes the assessed engineering interpretation for the Gold object and condition.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

672

## C020-G-006 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-006

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

350/2=175 kN

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

673

## C020-G-007 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-007

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

2×180=360 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

674

## C020-G-008 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

175/360=0.49 kN/mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

675

## C020-G-009 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Check the assumed weld size used for plate effective lengths.

**Original Gold / benchmark**

A 6 mm fillet weld will be adequate (1.15 kN/mm). Therefore, assuming a 6 mm fillet weld to the flange: m_1,t=90−t_f,b1−0.8s=90−16−0.8×6=69.2 mm m=(p_3−t_w,b1−2×0.8asqrt(2))/(2) m=(90−9.5−2×0.8×4.2sqrt(2))/(2)=35.5 mm

**Response evidence**

[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0808]                 2×b_f=2×179.5=359 mm
[p0809] .
[p0810] Weld strength: 
[p0811]                 f_vw,d=222.8 N/mm^(2)
[p0812] , 
[p0813]                 a=4.24 mm
[p0814] .
[p0815] Resistance of each flange weld: 
[p0816]                 359×4.24×222.8/10^(3)=339 kN
[p0817] .
[p0818] Combined flange weld capacity exceeds 
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses m=33.5 mm in the plate mechanism rather than the required weld-root geometry about 35.5 mm.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Uses m=33.5 mm in the plate mechanism rather than the required weld-root geometry about 35.5 mm.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

676

## C020-G-010 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-010

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the assumed weld size used for plate effective lengths.

**Original Gold / benchmark**

SCI P358, Table G.64

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0808]                 2×b_f=2×179.5=359 mm
[p0809] .
[p0810] Weld strength: 
[p0811]                 f_vw,d=222.8 N/mm^(2)
[p0812] , 
[p0813]                 a=4.24 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Table G.64

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

677

## C020-G-011 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-011

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m_1,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m_1,t=90−t_f,b1−0.8s=90−16−0.8×6=69.2 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

678

## C020-G-012 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m=(90−9.5−2×0.8×4.2sqrt(2))/(2)=35.5 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

679

## C020-G-013 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-013

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine top and bottom T stub effective lengths and total yield line length.

**Original Gold / benchmark**

l_eff=l_eff,t+(n_1−1)p_1+l_eff,b l_eff,t=max[α_tm−(4m+1.25e_2)/(2);(4m+1.25e_2)/(2)] λ_1,t=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542 λ_2,t=(m_1,t)/(m+e_2)=(69.2)/(35.5+30)=1.06 From Figure 7, α_t=5.2. l_eff,t=max[5.2×35.5−(4×35.5+1.25×30)/(2);(4×35.5+1.25×30)/(2)] l_eff,t=max(95;90)=95 mm l_eff,b=max[α_bm−(4m+1.25e_2)/(2);(4m+1.25e_2)/(2)] m_1,b=h_b1−t_f,b1−90−(n_1−1)p_1−0.8asqrt(2) m_1,b=412.8−16−90−(4−1)70−0.8×4.2sqrt(2)=92.0 mm λ_1,b=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542 λ_2,b=(m_1,b)/(m+e_2)=(92.0)/(35.5+30)=1.40 From Figure 7, α_b=5. l_eff,b=max[5×35.5−(4×35.5+1.25×30)/(2);(4×35.5+1.25×30)/(2)] l_eff,b=max(88;90)=90 mm l_eff=95+(4−1)×70+90=395 mm M_pl,Rd,u=(0.25∑l_eff,1t_p^(2)f_u,p)/(γ_M,u) M_pl,Rd,u=(0.25×395×10^(2)×410)/(1.1)×10^(−6)=3.68 kNm

**Response evidence**

[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0791] Mode 2: 
[p0792]                 F_T,2,Rd≈510 kN
[p0793] .
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0805]                 6 mm
[p0806] fillet welds on both sides:
[p0807] Length per flange: 
[p0808]                 2×b_f=2×179.5=359 mm
[p0809] .
[p0810] Weld strength: 

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses approximate effective length, a different plate/bolt tying basis and yield-strength web tension instead of the prescribed ultimate-strength model. The component resistances are reduced.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses approximate effective length, a different plate/bolt tying basis and yield-strength web tension instead of the prescribed ultimate-strength model. The component resistances are reduced.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

680

## C020-G-014 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-014

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_1,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_1,t=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

681

## C020-G-015 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-015

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_2,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_2,t=(m_1,t)/(m+e_2)=(69.2)/(35.5+30)=1.06

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

682

## C020-G-016 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-016

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for top and bottom T stub effective lengths and total yield line length.

**Original Gold / benchmark**

SCI P358, Figure 7

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Figure 7

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

683

## C020-G-017 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-017

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff,t for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff,t=max(95;90)=95 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0791] Mode 2: 
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

684

## C020-G-018 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-018

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate m_1,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

m_1,b=h_b1−t_f,b1−90−(n_1−1)p_1−0.8asqrt(2) m_1,b=412.8−16−90−(4−1)70−0.8×4.2sqrt(2)=92.0 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

685

## C020-G-019 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-019

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_1,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_1,b=(m)/(m+e_2)=(35.5)/(35.5+30)=0.542

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

686

## C020-G-020 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-020

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate λ_2,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

λ_2,b=(m_1,b)/(m+e_2)=(92.0)/(35.5+30)=1.40

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

687

## C020-G-021 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-021

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff,b for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff,b=max(88;90)=90 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0791] Mode 2: 
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

688

## C020-G-022 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-022

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate l_eff for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

l_eff=95+(4−1)×70+90=395 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0791] Mode 2: 
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

689

## C020-G-023 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate M_pl,Rd,u for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

M_pl,Rd,u=(0.25∑l_eff,1t_p^(2)f_u,p)/(γ_M,u) M_pl,Rd,u=(0.25×395×10^(2)×410)/(1.1)×10^(−6)=3.68 kNm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0791] Mode 2: 
[p0792]                 F_T,2,Rd≈510 kN
[p0793] .
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

690

## C020-G-024 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-024

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select no washer bearing width and the n limit.

**Original Gold / benchmark**

Assuming no washer is used, d_w is taken as the width across points from Table G.66. e_w=(d_w)/(4)=(33)/(4)=8.25 mm n=e_min but n≤1.25m e_min=min(e_2;e_2,c), but e_2,c is not relevant when the connection is to the web. e_min=e_2=30 mm, 1.25m=44 mm F_Rd,u,1=((8×30−2×8.25)×3.68×10^(6))/(2×35.5×30−8.25(35.5+30))×10^(−3)=517 kN

**Response evidence**

[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0814] .
[p0815] Resistance of each flange weld: 
[p0816]                 359×4.24×222.8/10^(3)=339 kN
[p0817] .
[p0818] Combined flange weld capacity exceeds 
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses approximate effective length, a different plate/bolt tying basis and yield-strength web tension instead of the prescribed ultimate-strength model. The component resistances are reduced.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses approximate effective length, a different plate/bolt tying basis and yield-strength web tension instead of the prescribed ultimate-strength model. The component resistances are reduced.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

691

## C020-G-025 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-025

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for no washer bearing width and the n limit.

**Original Gold / benchmark**

SCI P358, Table G.66

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P358, Table G.66

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

692

## C020-G-026 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_w for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

e_w=(d_w)/(4)=(33)/(4)=8.25 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

693

## C020-G-027 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-027

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,1 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,1=((8×30−2×8.25)×3.68×10^(6))/(2×35.5×30−8.25(35.5+30))×10^(−3)=517 kN

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

694

## C020-G-028 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-028

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select bolt tension resistance for tying.

**Original Gold / benchmark**

F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN

**Response evidence**

[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses approximate effective length, a different plate/bolt tying basis and yield-strength web tension instead of the prescribed ultimate-strength model. The component resistances are reduced.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses approximate effective length, a different plate/bolt tying basis and yield-strength web tension instead of the prescribed ultimate-strength model. The component resistances are reduced.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

695

## C020-G-029 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-029

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_t,Rd,u for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_t,Rd,u=(k_2f_ubA_s)/(γ_M,u)=(0.9×800×245)/(1.1)×10^(−3)=160 kN

**Response evidence**

[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0791] Mode 2: 
[p0792]                 F_T,2,Rd≈510 kN
[p0793] .
[p0794] Mode 3: 
[p0795]                 8×141.1=1128.8 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

696

## C020-G-030 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-030

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,2 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,2=(2×3.68×10^(6)+30×8×160×10^(3))/(35.5+30)×10^(−3)=699 kN

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

697

## C020-G-031 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-031

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u,3 for check 11 tying resistance plate and bolts.

**Original Gold / benchmark**

F_Rd,u,3=∑F_t,Rd,u=8×160=1280 kN

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

698

## C020-G-032 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-032

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select supported beam web tying resistance.

**Original Gold / benchmark**

Resistance of the beam web. Basic requirement: F_Ed≤F_Rd,u F_Rd,u=(t_w,b1(h_b1−2t_f,b1)f_u,b1)/(γ_M,u) F_Rd,u=(9.5(412.8−2×16)×410)/(1.1)×10^(−3)=1348 kN F_tie=350 kN<1348 kN

**Response evidence**

[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses approximate effective length, a different plate/bolt tying basis and yield-strength web tension instead of the prescribed ultimate-strength model. The component resistances are reduced.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses approximate effective length, a different plate/bolt tying basis and yield-strength web tension instead of the prescribed ultimate-strength model. The component resistances are reduced.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

699

## C020-G-033 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-033

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u for check 12 tying resistance supported beam web.

**Original Gold / benchmark**

F_Rd,u=(t_w,b1(h_b1−2t_f,b1)f_u,b1)/(γ_M,u) F_Rd,u=(9.5(412.8−2×16)×410)/(1.1)×10^(−3)=1348 kN

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

700

## C020-G-034 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-034

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the flange weld throat, weld strength and resistance expression.

**Original Gold / benchmark**

For the flange welds, 6 mm fillet welds were assumed, therefore: a=(6)/(sqrt(2))=4.24 mm For S275, β=0.85. f_vw,d=(410/sqrt(3))/(0.85×1.1)=253 N/mm^(2) F_Rd,flangeweld=2f_vw,da(b_p−2s) F_Rd,flangeweld=2×253×4.2(150−2×6)×10^(−3)=293 kN (F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0785]                 F_t,Rd=141.1 kN/bolt
[p0786] ).
[p0787] Mode 1 (plate mechanism, full depth): with effective length enhanced by flange continuity 
[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0805]                 6 mm
[p0806] fillet welds on both sides:
[p0807] Length per flange: 
[p0808]                 2×b_f=2×179.5=359 mm
[p0809] .
[p0810] Weld strength: 
[p0811]                 f_vw,d=222.8 N/mm^(2)
[p0812] , 
[p0813]                 a=4.24 mm
[p0814] .
[p0815] Resistance of each flange weld: 
[p0816]                 359×4.24×222.8/10^(3)=339 kN
[p0817] .
[p0818] Combined flange weld capacity exceeds 
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses the full beam-flange width for weld length rather than the end-plate-limited effective width; the credited resistance exceeds the specified per-flange resistance.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Uses the full beam-flange width for weld length rather than the end-plate-limited effective width; the credited resistance exceeds the specified per-flange resistance.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

701

## C020-G-035 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-035

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate a for check 13 tying resistance welds.

**Original Gold / benchmark**

a=(6)/(sqrt(2))=4.24 mm

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0805]                 6 mm
[p0806] fillet welds on both sides:
[p0807] Length per flange: 
[p0808]                 2×b_f=2×179.5=359 mm
[p0809] .
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

1

**Counted**

Yes

**Scoring reason**

The assessed arithmetic is correct on the stated calculation basis, allowing the agreed numerical tolerance and uniquely inferable subsequent use.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted formula/input basis. Any upstream discrepancy is assessed separately.

**Review status**

D3 reviewed: numerical execution correct

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

702

## C020-G-036 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-036

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate f_vw,d for check 13 tying resistance welds.

**Original Gold / benchmark**

f_vw,d=(410/sqrt(3))/(0.85×1.1)=253 N/mm^(2)

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0805]                 6 mm
[p0806] fillet welds on both sides:
[p0809] .
[p0810] Weld strength: 
[p0811]                 f_vw,d=222.8 N/mm^(2)
[p0812] , 
[p0813]                 a=4.24 mm
[p0814] .
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

703

## C020-G-037 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-037

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,flangeweld for check 13 tying resistance welds.

**Original Gold / benchmark**

F_Rd,flangeweld=2f_vw,da(b_p−2s) F_Rd,flangeweld=2×253×4.2(150−2×6)×10^(−3)=293 kN

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0805]                 6 mm
[p0806] fillet welds on both sides:
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

704

## C020-G-038 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-038

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (F_Ed)/(2) for check 13 tying resistance welds.

**Original Gold / benchmark**

(F_Ed)/(2)=(350)/(2)=175 kN<293 kN

**Response evidence**

[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0805]                 6 mm
[p0806] fillet welds on both sides:
[p0807] Length per flange: 
[p0808]                 2×b_f=2×179.5=359 mm
[p0809] .
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

1

**Counted**

Yes

**Scoring reason**

Both identical flange weld resistances are explicitly 339 kN and combined resistance exceeds 670>350. The equivalent per-flange comparison is 350/2=175<339 kN; count the recoverable sharing comparison.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reconciled: D3 excluded-item review

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

705

## C020-G-039 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-039

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the supporting column web tying resistance expression.

**Original Gold / benchmark**

F_Rd,u=(8M_pl,Rd,u)/(1−β_1)[η_1+1.5sqrt(1−β_1)sqrt(1−γ_1)] M_pl,Rd,u=(f_u,ct_w,c^(2))/(4γ_M,u)=(410×13.8^(2))/(4×1.1)×10^(−3)=17.7 kN mm/mm β_1=(p_3)/(d_c)=(90)/(246.7)=0.365 γ_1=(d_0)/(d_c)=(22)/(246.7)=0.089 η_1=((n_1−1)p_1−n_1d_0/2)/(d_c)=((4−1)70−4×22/2)/(246.7)=0.673 F_Rd,u=(8×17.7)/(1−0.365)[0.673+1.5sqrt(1−0.365)sqrt(1−0.089)] F_Rd,u=404 kN F_Ed=350 kN<404 kN

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

0

**Counted**

Yes

**Scoring reason**

Replaces column-web yield-line bending resistance with gross strip tension about 1138 kN instead of about 404 kN.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Replaces column-web yield-line bending resistance with gross strip tension about 1138 kN instead of about 404 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

706

## C020-G-040 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-040

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate M_pl,Rd,u for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

M_pl,Rd,u=(f_u,ct_w,c^(2))/(4γ_M,u)=(410×13.8^(2))/(4×1.1)×10^(−3)=17.7 kN mm/mm

**Response evidence**

[p0788]                 l_eff≈390 mm
[p0789] , 
[p0790]                 M_pl,1,Rd=0.2539010^(2)275/1.0=2.68 kNm⟹F_T,1,Rd=(4×2.68)/(0.0335)=320 kN 
[p0791] Mode 2: 
[p0792]                 F_T,2,Rd≈510 kN
[p0793] .
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0801]                  F_t,wb,Rd=t_wdf_y/γ_M0=9.5×360×275/10^(3)=940.5 kN>350 kN
[p0802] [OK].
[p0803] 2.4 Flange Welds for Tying
[p0804] Both flanges welded with 
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 
[p0826] Conclusion: Full depth end plate joint is adequate for 350 kN tying force.

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

707

## C020-G-041 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-041

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate β_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

β_1=(p_3)/(d_c)=(90)/(246.7)=0.365

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

708

## C020-G-042 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-042

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate γ_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

γ_1=(d_0)/(d_c)=(22)/(246.7)=0.089

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

709

## C020-G-043 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-043

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate η_1 for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

η_1=((n_1−1)p_1−n_1d_0/2)/(d_c)=((4−1)70−4×22/2)/(246.7)=0.673

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

N.A.

**Counted**

No

**Scoring reason**

N.A. The assessed numerical execution is not shown or uniquely recoverable from the retained response evidence. Missing execution is not scored as an independent arithmetic error. Original review: [Quantity not established] The assessed intermediate quantity is not stated or uniquely inferable. Absence alone is not an arithmetic error.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this D3 comparison has no assessable numerical execution. Existing D1/D4/D5 findings are unchanged.

**Review status**

D3 not assessable: numerical execution not established

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

710

## C020-G-044 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-G-044

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd,u for check 14 tying resistance supporting column web.

**Original Gold / benchmark**

F_Rd,u=404 kN

**Response evidence**

[p0778] C020: Full Depth End Plate Tying Verification
[p0779] 2.1 Resistance Table (SCI P358)
[p0780] Tying design force 
[p0781]                 N_u,tie=350 kN
[p0782] . Tabulated capacity covers end plate, tension bolt group, and beam web.
[p0783] 2.2 Plate and Bolts (T-Stub Verification)
[p0784] 4 rows of M20 8.8 bolts (8 bolts total, 
[p0785]                 F_t,Rd=141.1 kN/bolt
[p0795]                 8×141.1=1128.8 kN
[p0796] .
[p0797] Total tying resistance of plate-bolt system 
[p0798]                 ≥350 kN
[p0799] [OK].
[p0800] 2.3 Supported Beam Web
[p0819]                 670 kN>350 kN
[p0820] [OK].
[p0821] 2.5 Supporting Column Web
[p0822] Tying resistance of column web (
[p0823]                 t_wc=13.8 mm
[p0824] ) in transverse tension: 
[p0825]                 F_t,wc,Rd=(b_efft_wcf_y)/(γ_M0)≈300×13.8×275/10^(3)=1138 kN>350 kN [OK] 

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The reported quantities follow the separately assessed geometry/tying/weld/web mechanism discrepancies in C020-G-004/G-009/G-013/G-024/G-028/G-032/G-034/G-039. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A49:E49 | Gemini_generation 26.docx | case paragraphs 778-826; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

711

## C020-L-045 D5

Score 0 | Impact Negative | Counted Yes

**Case ID**

C020

**Model**

Gemini

**Item ID**

C020-L-045

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Cover all required independent design checks within the prescribed scope.

**Original Gold / benchmark**

1. End plate and bolts tying resistance including three T stub modes
2. Supported beam web tying resistance
3. Flange weld tying resistance
4. Supporting column web tying resistance
Scope boundary: The beam web weld verification referred to another worked example is outside this task; the flange weld tying check is included.

**Response evidence**

[p0764] Problem 9: C020 — Full Depth End Plate Beam-to-Column Tying Resistance
[p0765] 1. Connection Data & Tying Force
[p0766] Beam: 
[p0767]                 406×178×74 UKB
[p0768] ; Column: 
[p0769]                 305×305×137 UKC
[p0770] .
[p0771] Full depth end plate (
[p0772]                 150×10mm
[p0773] , S275); 4 rows M20 8.8 bolts.
[p0774] Fillet welds to beam flanges: 
[p0775]                 6mm
[p0776] leg length on both sides of each flange.
[p0777] Tying Force: 
[p0778]                 N_u,Ed=350kN
[p0779] .
[p0780] 2. Flange Welds Tying Capacity
[p0781] Beam flange width 
[p0782]                 b_f=179.5mm
[p0783] .
[p0784] Throat thickness 
[p0785]                 a=6/sqrt(2)=4.24mm
[p0786] .
[p0787] Welds on top and bottom of both flanges: 4 weld runs per flange, total length per flange 
[p0788]                 ≈2×b_f=359mm
[p0789] .
[p0790] Weld design shear strength: 
[p0791]                 f_vw,d=(f_u)/(sqrt(3)β_wγ_M2)=(430)/(sqrt(3)×0.85×1.25)=234.0N/mm^(2) 
[p0792] Resistance of flange welds alone: 
[p0793]                 F_w,Rd=2×359×4.24×234×10^(-3)=712kN>350kN 
[p0794] [Pass]
[p0795] 3. End Plate and Column Web T-Stub Tying Resistance
[p0796] Bolt tension resistance: 
[p0797]                 8×160.4=1283kN≫350kN
[p0798] .
[p0799] For full depth plate, the 4 bolt rows provide combined T-stub bending resistance 
[p0800]                 >400kN
[p0801] .
[p0802] Verification: 
[p0803]                 (N_u,Ed)/(N_u,Rd)=(350)/(400)=0.875≤1.0
[p0804] [Pass]
[p0805] 4. Conclusion
[p0806] The full depth end plate detail is structurally adequate to resist the 350 kN tying force.

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing checks: Logic completes flange welds but gives only an unsupported >400 kN T-stub resistance. It does not complete the three plate modes, supported-beam-web or supporting-column-web tying checks. A combined heading does not establish checks on both objects.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Missing checks: Logic completes flange welds but gives only an unsupported >400 kN T-stub resistance. It does not complete the three plate modes, supported-beam-web or supporting-column-web tying checks. A combined heading does not establish checks on both objects.

**Review status**

Reviewed

**Source evidence locator**

Sources!A50:E50 | Gemini_logic 26.docx | case paragraphs 764-806; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Required check missing or incomplete.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

712