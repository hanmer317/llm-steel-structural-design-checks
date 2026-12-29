# C019 comparison records for GPT-6.1 Sol Ultra

The current score and impact appear above each archived evidence record. Historical values within the evidence are retained for traceability.

## C019-G-001 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the tabulated joint resistance and supporting thickness requirement.

**Original Gold / benchmark**

Supported beam: 406×178×74 UKB, S275. End plate: 150×10 mm. Web welds: 6 mm leg length fillet weld. Flange welds: 6 mm leg length fillet weld (assumed). Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts. F_Rd=602 kN>400 kN Web thickness of supporting column: t_w,2=13.8 mm Minimum support thickness: 5.7 mm<13.8 mm Joint is adequate.

**Response evidence**

[p0016] Bolts: 8 × M20 8.8 (4 rows × 2), p3 = 90 mm, p1 = 70 mm, top row 90 mm below the beam top.
[p0017] Welds: 6 mm web fillets; 6 mm flange fillets (assumed).
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0028] Provided
[p0029] Requirement
[p0030] End plate thickness (M20 8.8)
[p0031] 10 mm
[p0032] P358 standard 10 mm; ductility tp ≤ 0.36d√(fub/fy) = 12.3 mm (EN 1993-1-8 6.4.2(2))
[p0033] ✓

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses a calculated minimum support thickness of 7.1 mm instead of the stipulated table requirement 5.7 mm.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses a calculated minimum support thickness of 7.1 mm instead of the stipulated table requirement 5.7 mm.

**Review status**

Reviewed

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

638

## C019-G-002 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the tabulated joint resistance and supporting thickness requirement.

**Original Gold / benchmark**

SCI P358, Table G.11 in the Yellow pages

**Response evidence**

[p0008] Where a P358 yellow-page table is referred to, the printed figure is not reproduced, because it can only be read from the publication. Instead, the same resistance is evaluated from the P358 component checks, and the table’s scope is stated.
[p0016] Bolts: 8 × M20 8.8 (4 rows × 2), p3 = 90 mm, p1 = 70 mm, top row 90 mm below the beam top.
[p0017] Welds: 6 mm web fillets; 6 mm flange fillets (assumed).
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0084] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

639

## C019-G-003 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-003

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Check the adopted end plate and web bolt detailing.

**Original Gold / benchmark**

End plate: 150×10 mm thick. Web bolts: 20 mm diameter at 90 mm cross centres.

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0017] Welds: 6 mm web fillets; 6 mm flange fillets (assumed).
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0084] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0111] 200 kN
[p0112] 0.22
[p0113] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.
[p0114] Detailing complies.
[p0115] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

640

## C019-G-004 D1

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-004

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the full strength web weld criterion.

**Original Gold / benchmark**

Resistance of fillet welds connecting end plate to beam web. Web welds are designed as full strength. Basic requirement for S275 supported beam: a≥0.40t_w,b1 0.40×9.5=3.8 mm a=4.24 mm≥3.8 mm

**Response evidence**

[p0060] no reduced end distance in column web
[p0061] ✓
[p0062] 2.3 Web welds – full-strength criterion
[p0063] Two quantities matter: the fillet-weld throat (a = 6/√2 = 4.24 mm) and the weld design strength (S275, βw = 0.85, γM2 = 1.25). The comparison is per unit length of web.
[p0064] In shear (longitudinal welds, simplified method 4.5.3.3): 2a fvw,d = 2 × 4.24 × 222.8 = 1890 N/mm, which is ≥ the web shear resistance tw fy/√3 = 1508 N/mm (1.25) ✓.
[p0065] In tension (transverse, directional method 4.5.3.2, governs the full-strength recommendation): 2a fu/(√2 βw γM2) = 2315 N/mm, against tw fy/γM0 = 2612.5 N/mm (0.89). Full strength needs a ≥ 4.79 mm (leg ≥ 6.8 mm), so the 6 mm fillet is not full strength in tension.
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0113] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.
[p0114] Detailing complies.
[p0115] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

**Score**

0

**Counted**

Yes

**Scoring reason**

Replaces the prescribed a>=0.40tw criterion with a more restrictive tension-directional full-strength requirement and recommends larger welds.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Replaces the prescribed a>=0.40tw criterion with a more restrictive tension-directional full-strength requirement and recommends larger welds.

**Review status**

Reviewed

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

641

## C019-G-005 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-005

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 2 supported beam welds.

**Original Gold / benchmark**

0.40×9.5=3.8 mm

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0014] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm.
[p0015] End plate: 150 × 10 mm S275, full depth (hp = beam depth = 412.8 mm assumed).
[p0016] Bolts: 8 × M20 8.8 (4 rows × 2), p3 = 90 mm, p1 = 70 mm, top row 90 mm below the beam top.
[p0060] no reduced end distance in column web
[p0061] ✓
[p0062] 2.3 Web welds – full-strength criterion
[p0063] Two quantities matter: the fillet-weld throat (a = 6/√2 = 4.24 mm) and the weld design strength (S275, βw = 0.85, γM2 = 1.25). The comparison is per unit length of web.
[p0064] In shear (longitudinal welds, simplified method 4.5.3.3): 2a fvw,d = 2 × 4.24 × 222.8 = 1890 N/mm, which is ≥ the web shear resistance tw fy/√3 = 1508 N/mm (1.25) ✓.
[p0065] In tension (transverse, directional method 4.5.3.2, governs the full-strength recommendation): 2a fu/(√2 βw γM2) = 2315 N/mm, against tw fy/γM0 = 2612.5 N/mm (0.89). Full strength needs a ≥ 4.79 mm (leg ≥ 6.8 mm), so the 6 mm fillet is not full strength in tension.
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The weld comparison follows the changed criterion in C019-G-004. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

642

## C019-G-006 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-006

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the beam web shear area and plastic shear resistance.

**Original Gold / benchmark**

V_Ed≤V_c,Rd V_c,Rd=(A_vf_y,b1)/(sqrt(3)γ_M0) Shear area of beam web: A_v=A_b1−2b_b1t_f,b1+(t_w,b1+2r_b1)t_f,b1 A_v=9450−2×179.5×16+(9.5+2×10.2)×16=4184 mm^(2) t_f,b1=16 mm, hence f_y,b1=275 N/mm^(2). V_c,Rd=(4184×275)/(sqrt(3)×1.0)×10^(−3)=664 kN V_Ed=400 kN<664 kN

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0095] Effect
[p0096] Ratio
[p0097] Beam web shear (tw hp)
[p0098] 623 kN
[p0099] 400 kN
[p0100] 0.64

**Score**

0

**Counted**

Yes

**Scoring reason**

Adopts tw*hp and about 623 kN rather than the specified whole-section shear area and about 664 kN.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Adopts tw*hp and about 623 kN rather than the specified whole-section shear area and about 664 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

643

## C019-G-007 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-007

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v for check 4 supported beam web in shear.

**Original Gold / benchmark**

A_v=A_b1−2b_b1t_f,b1+(t_w,b1+2r_b1)t_f,b1 A_v=9450−2×179.5×16+(9.5+2×10.2)×16=4184 mm^(2)

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0095] Effect
[p0096] Ratio
[p0097] Beam web shear (tw hp)
[p0098] 623 kN
[p0099] 400 kN
[p0100] 0.64

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The beam-web quantities follow the different area selection in C019-G-006. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

644

## C019-G-008 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate V_c,Rd for check 4 supported beam web in shear.

**Original Gold / benchmark**

V_c,Rd=(4184×275)/(sqrt(3)×1.0)×10^(−3)=664 kN

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0095] Effect
[p0096] Ratio
[p0097] Beam web shear (tw hp)
[p0098] 623 kN
[p0099] 400 kN
[p0100] 0.64

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The beam-web quantities follow the different area selection in C019-G-006. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

645

## C019-G-009 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the bolt shear resistance coefficient and stress area.

**Original Gold / benchmark**

Shear resistance of a single bolt: F_v,Rd=(α_vf_ubA)/(γ_M2) For M20 8.8 bolts: F_v,Rd=(0.6×800×245)/(1.25)×10^(−3)=94 kN

**Response evidence**

[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN
[p0091] (V_Ed/2)/(minF_v,Rd;F_v,Rd,net)=(200)/(904)=0.22≤1.0 ✓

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

646

## C019-G-010 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-010

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_v,Rd for check 8 connection bolt group.

**Original Gold / benchmark**

F_v,Rd=(0.6×800×245)/(1.25)×10^(−3)=94 kN

**Response evidence**

[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN
[p0091] (V_Ed/2)/(minF_v,Rd;F_v,Rd,net)=(200)/(904)=0.22≤1.0 ✓
[p0092] Conclusions
[p0093] Check
[p0094] Resistance
[p0099] 400 kN
[p0100] 0.64
[p0101] Bolt group (0.8 n Fv,Rd)
[p0102] 602 kN
[p0103] 400 kN
[p0104] 0.66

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

647

## C019-G-011 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-011

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select bolt bearing resistance and its governing ply.

**Original Gold / benchmark**

Bearing resistance of a single bolt: F_b,Rd=min(F_b,Rd,p;F_b,Rd,2) F_b,Rd,p=(k_1,pα_b,pf_u,pdt_p)/(γ_M2) F_b,Rd,2=(k_1,2α_b,2f_u,2dt_2)/(γ_M2) Bearing on the end plate: k_1,p=min(2.8(e_2)/(d_0)−1.7;2.5) k_1,p=min(2.8(30)/(22)−1.7;2.5)=min(2.12;2.5)=2.12 α_b,p=min((p_1)/(3d_0)−(1)/(4);(f_ub)/(f_u,p);1.0) α_b,p=min((70)/(3×22)−0.25;(800)/(410);1.0) α_b,p=min(0.81;1.95;1.0)=0.81 F_b,Rd,p=(2.12×0.81×410×20×10)/(1.25)×10^(−3)=113 kN

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0014] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm.
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

648

## C019-G-012 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate k_1,p for check 8 connection bolt group.

**Original Gold / benchmark**

k_1,p=min(2.8(e_2)/(d_0)−1.7;2.5) k_1,p=min(2.8(30)/(22)−1.7;2.5)=min(2.12;2.5)=2.12

**Response evidence**

[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0079] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.
[p0080] Bearing on the 13.8 mm column web (inner in both directions, k1 = 2.50):
[p0111] 200 kN
[p0112] 0.22
[p0113] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.
[p0114] Detailing complies.
[p0115] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

649

## C019-G-013 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-013

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate α_b,p for check 8 connection bolt group.

**Original Gold / benchmark**

α_b,p=min(0.81;1.95;1.0)=0.81

**Response evidence**

[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN
[p0091] (V_Ed/2)/(minF_v,Rd;F_v,Rd,net)=(200)/(904)=0.22≤1.0 ✓
[p0111] 200 kN
[p0112] 0.22
[p0113] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.
[p0114] Detailing complies.
[p0115] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

650

## C019-G-014 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-014

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_b,Rd,p for check 8 connection bolt group.

**Original Gold / benchmark**

F_b,Rd,p=(2.12×0.81×410×20×10)/(1.25)×10^(−3)=113 kN

**Response evidence**

[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0081] αb = 0.811, giving Fb,Rd = 183.5 kN.
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0084] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0099] 400 kN
[p0100] 0.64
[p0101] Bolt group (0.8 n Fv,Rd)
[p0102] 602 kN
[p0103] 400 kN
[p0104] 0.66
[p0111] 200 kN
[p0112] 0.22
[p0113] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.
[p0114] Detailing complies.
[p0115] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

651

## C019-G-015 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-015

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Explain why column web bearing exceeds end plate bearing.

**Original Gold / benchmark**

Bearing on the supporting column: The thickness of the web of the supporting column is thicker than the end plate, the edge and end distances and bolt spacings are equal or larger than those in the end plate and the ultimate strength of the supporting column is the same as the ultimate strength in the end plate. Therefore the bearing resistance of the supporting column will be greater than that obtained for the end plate.

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0028] Provided
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0079] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.
[p0080] Bearing on the 13.8 mm column web (inner in both directions, k1 = 2.50):
[p0081] αb = 0.811, giving Fb,Rd = 183.5 kN.
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

652

## C019-G-016 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-016

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Apply the specified bolt group reduction and governing branch.

**Original Gold / benchmark**

0.8F_v,Rd=0.8×94=75.2 kN F_b,Rd=113 kN 0.8F_v,Rd<F_b,Rd, therefore: F_Rd=0.8nF_v,Rd F_Rd=0.8×94×8=602 kN V_Ed=400 kN<602 kN

**Response evidence**

[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0081] αb = 0.811, giving Fb,Rd = 183.5 kN.
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0084] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0099] 400 kN
[p0100] 0.64
[p0101] Bolt group (0.8 n Fv,Rd)
[p0102] 602 kN
[p0103] 400 kN
[p0104] 0.66
[p0111] 200 kN
[p0112] 0.22
[p0113] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.
[p0114] Detailing complies.
[p0115] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

653

## C019-G-017 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-017

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate 0.8F_v,Rd for check 8 connection bolt group.

**Original Gold / benchmark**

0.8F_v,Rd=0.8×94=75.2 kN

**Response evidence**

[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0084] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN
[p0091] (V_Ed/2)/(minF_v,Rd;F_v,Rd,net)=(200)/(904)=0.22≤1.0 ✓
[p0092] Conclusions
[p0093] Check
[p0099] 400 kN
[p0100] 0.64
[p0101] Bolt group (0.8 n Fv,Rd)
[p0102] 602 kN
[p0103] 400 kN
[p0104] 0.66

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

654

## C019-G-018 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-018

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd for check 8 connection bolt group.

**Original Gold / benchmark**

F_Rd=0.8nF_v,Rd F_Rd=0.8×94×8=602 kN

**Response evidence**

[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0084] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0099] 400 kN
[p0100] 0.64
[p0101] Bolt group (0.8 n Fv,Rd)
[p0102] 602 kN
[p0103] 400 kN
[p0104] 0.66
[p0111] 200 kN
[p0112] 0.22
[p0113] The full-depth end-plate connection resists VEd = 400 kN. The bolt group in shear governs at a utilisation of 0.66.
[p0114] Detailing complies.
[p0115] The 6 mm web welds are adequate in shear but are not full strength in tension. 8 mm fillets are recommended if full-strength welds are required, e.g. for tying.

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

655

## C019-G-019 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-019

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Identify the two column web shear planes and the force in each.

**Original Gold / benchmark**

Local shear resistance of column web supporting the beam. Basic requirement: (V_Ed)/(2)≤V_Rd,min (V_Ed)/(2)=(400)/(2)=200 kN<749 kN

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0064] In shear (longitudinal welds, simplified method 4.5.3.3): 2a fvw,d = 2 × 4.24 × 222.8 = 1890 N/mm, which is ≥ the web shear resistance tw fy/√3 = 1508 N/mm (1.25) ✓.
[p0065] In tension (transverse, directional method 4.5.3.2, governs the full-strength recommendation): 2a fu/(√2 βw γM2) = 2315 N/mm, against tw fy/γM0 = 2612.5 N/mm (0.89). Full strength needs a ≥ 4.79 mm (leg ≥ 6.8 mm), so the 6 mm fillet is not full strength in tension.
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN
[p0091] (V_Ed/2)/(minF_v,Rd;F_v,Rd,net)=(200)/(904)=0.22≤1.0 ✓
[p0107] 400 kN
[p0108] 0.59
[p0109] Column web local shear, per plane
[p0110] 904 kN
[p0111] 200 kN
[p0112] 0.22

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

656

## C019-G-020 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-020

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select gross and net supporting web shear resistance.

**Original Gold / benchmark**

Shear resistance of supporting column web: V_Rd,min=min((A_vf_y,2)/(sqrt(3)γ_M0);(A_v,netf_u,2)/(sqrt(3)γ_M2)) Therefore the shear resistance of the gross section is: (A_vf_y,2)/(sqrt(3)γ_M0)=(4899×265)/(sqrt(3)×1.0)×10^(−3)=749 kN Shear area of net section: A_v,net=A_v−n_1d_0t_2 A_v,net=4899−4×22×13.8=3685 mm^(2) Therefore the shear resistance of the net section is: (A_v,netf_u,2)/(sqrt(3)γ_M2)=(3685×410)/(sqrt(3)×1.1)×10^(−3)=793 kN Here the source uses γ_M2=1.1 for ultimate resistance of the steel cross section, as specified in SCI P358 Check 10; the bolt resistance in Check 8 uses γ_M2=1.25. V_Rd,min=min(749;793)=749 kN

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0014] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0062] 2.3 Web welds – full-strength criterion
[p0063] Two quantities matter: the fillet-weld throat (a = 6/√2 = 4.24 mm) and the weld design strength (S275, βw = 0.85, γM2 = 1.25). The comparison is per unit length of web.
[p0064] In shear (longitudinal welds, simplified method 4.5.3.3): 2a fvw,d = 2 × 4.24 × 222.8 = 1890 N/mm, which is ≥ the web shear resistance tw fy/√3 = 1508 N/mm (1.25) ✓.
[p0065] In tension (transverse, directional method 4.5.3.2, governs the full-strength recommendation): 2a fu/(√2 βw γM2) = 2315 N/mm, against tw fy/γM0 = 2612.5 N/mm (0.89). Full strength needs a ≥ 4.79 mm (leg ≥ 6.8 mm), so the 6 mm fillet is not full strength in tension.
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0084] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses full plate height for the supporting-web shear length and fy=275 rather than the specified capped effective lengths and fy=265, overestimating supporting-web resistance.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Uses full plate height for the supporting-web shear length and fy=275 rather than the specified capped effective lengths and fy=265, overestimating supporting-web resistance.

**Review status**

Reviewed

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

657

## C019-G-021 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-021

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select effective supporting web shear lengths.

**Original Gold / benchmark**

A_v=[e_t+(n_1−1)p_1+e_b]t_2 e_t=min(e_1,t;5d)=5×20=100 mm Since the connection is not near the top of the column, e_1,t is not applicable. e_b=min(p_3/2;5d)=min(90/2;5×20)=45 mm A_v=[100+(4−1)×70+45]×13.8=4899 mm^(2)

**Response evidence**

[p0016] Bolts: 8 × M20 8.8 (4 rows × 2), p3 = 90 mm, p1 = 70 mm, top row 90 mm below the beam top.
[p0017] Welds: 6 mm web fillets; 6 mm flange fillets (assumed).
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0062] 2.3 Web welds – full-strength criterion
[p0063] Two quantities matter: the fillet-weld throat (a = 6/√2 = 4.24 mm) and the weld design strength (S275, βw = 0.85, γM2 = 1.25). The comparison is per unit length of web.
[p0064] In shear (longitudinal welds, simplified method 4.5.3.3): 2a fvw,d = 2 × 4.24 × 222.8 = 1890 N/mm, which is ≥ the web shear resistance tw fy/√3 = 1508 N/mm (1.25) ✓.
[p0065] In tension (transverse, directional method 4.5.3.2, governs the full-strength recommendation): 2a fu/(√2 βw γM2) = 2315 N/mm, against tw fy/γM0 = 2612.5 N/mm (0.89). Full strength needs a ≥ 4.79 mm (leg ≥ 6.8 mm), so the 6 mm fillet is not full strength in tension.
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses full plate height for the supporting-web shear length and fy=275 rather than the specified capped effective lengths and fy=265, overestimating supporting-web resistance.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Uses full plate height for the supporting-web shear length and fy=275 rather than the specified capped effective lengths and fy=265, overestimating supporting-web resistance.

**Review status**

Reviewed

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

658

## C019-G-022 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-022

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_t for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

e_t=min(e_1,t;5d)=5×20=100 mm

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0014] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0079] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.
[p0080] Bearing on the 13.8 mm column web (inner in both directions, k1 = 2.50):
[p0081] αb = 0.811, giving Fb,Rd = 183.5 kN.
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

659

## C019-G-023 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_b for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

e_b=min(p_3/2;5d)=min(90/2;5×20)=45 mm

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0014] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0079] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.
[p0080] Bearing on the 13.8 mm column web (inner in both directions, k1 = 2.50):
[p0081] αb = 0.811, giving Fb,Rd = 183.5 kN.
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

660

## C019-G-024 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-024

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

A_v=[100+(4−1)×70+45]×13.8=4899 mm^(2)

**Response evidence**

[p0016] Bolts: 8 × M20 8.8 (4 rows × 2), p3 = 90 mm, p1 = 70 mm, top row 90 mm below the beam top.
[p0017] Welds: 6 mm web fillets; 6 mm flange fillets (assumed).
[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0079] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.
[p0080] Bearing on the 13.8 mm column web (inner in both directions, k1 = 2.50):
[p0081] αb = 0.811, giving Fb,Rd = 183.5 kN.
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The supporting-web quantities follow the changed effective length and strength in C019-G-020/G-021/G-025. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

661

## C019-G-025 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-025

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the column yield strength and distinguish steel net resistance from bolt resistance factors.

**Original Gold / benchmark**

t_f,c=21.7 mm, hence f_y,2=265 N/mm^(2). Here the source uses γ_M2=1.1 for ultimate resistance of the steel cross section, as specified in SCI P358 Check 10; the bolt resistance in Check 8 uses γ_M2=1.25.

**Response evidence**

[p0018] 2.1 Resistance table and minimum supporting web thickness
[p0019] P358 Table G.11 (full-depth end plates, S275 beams, M20 8.8 bolts, 10 mm S275 plate, 90 mm gauge) gives, for a 406 × 178 × 74 UKB with 4 bolt rows:
[p0020] the connection shear resistance, which is the lowest of the beam-web shear, end-plate shear and bolt-group values, and
[p0021] the minimum thickness of the supporting web for which that resistance can be used.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0062] 2.3 Web welds – full-strength criterion
[p0063] Two quantities matter: the fillet-weld throat (a = 6/√2 = 4.24 mm) and the weld design strength (S275, βw = 0.85, γM2 = 1.25). The comparison is per unit length of web.
[p0064] In shear (longitudinal welds, simplified method 4.5.3.3): 2a fvw,d = 2 × 4.24 × 222.8 = 1890 N/mm, which is ≥ the web shear resistance tw fy/√3 = 1508 N/mm (1.25) ✓.
[p0065] In tension (transverse, directional method 4.5.3.2, governs the full-strength recommendation): 2a fu/(√2 βw γM2) = 2315 N/mm, against tw fy/γM0 = 2612.5 N/mm (0.89). Full strength needs a ≥ 4.79 mm (leg ≥ 6.8 mm), so the 6 mm fillet is not full strength in tension.
[p0066] For the 400 kN shear itself, the weld group (2 × 360 mm along the web between root radii) resists 2 × 360 × 4.24 × 222.8 = 681 kN ≥ 400 kN ✓ (0.59).
[p0067] Conclusion. The welds are adequate for the shear and are full strength in shear. They do not meet the full-strength-in-tension recommendation, which matters for tying (C020). 8 mm fillets would meet both.
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses full plate height for the supporting-web shear length and fy=275 rather than the specified capped effective lengths and fy=265, overestimating supporting-web resistance.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Uses full plate height for the supporting-web shear length and fy=275 rather than the specified capped effective lengths and fy=265, overestimating supporting-web resistance.

**Review status**

Reviewed

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

662

## C019-G-026 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (A_vf_y,2)/(sqrt(3)γ_M0) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(A_vf_y,2)/(sqrt(3)γ_M0)=(4899×265)/(sqrt(3)×1.0)×10^(−3)=749 kN

**Response evidence**

[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0079] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN
[p0091] (V_Ed/2)/(minF_v,Rd;F_v,Rd,net)=(200)/(904)=0.22≤1.0 ✓
[p0092] Conclusions

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The supporting-web quantities follow the changed effective length and strength in C019-G-020/G-021/G-025. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

663

## C019-G-027 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-027

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v,net for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

A_v,net=A_v−n_1d_0t_2 A_v,net=4899−4×22×13.8=3685 mm^(2)

**Response evidence**

[p0010] C019 — Full-depth end plate (beam to column web) in shear, VEd = 400 kN (ACC_26)
[p0011] Adopted route. SCI P358 design procedure for full-depth end plates (shear checks), with resistances from BS EN 1993-1-8 + UK NA (γM2 = 1.25 for bolts, welds and bearing) and BS EN 1993-1-1 + UK NA (γM0 = 1.0, γM2 = 1.1 for net-section fracture). The P358 yellow-page table (Table G.11) is used for initial selection and then confirmed by the individual checks below.
[p0012] Data:
[p0013] Beam: 406 × 178 × 74 UKB S275, h = 412.8, tw = 9.5, tf = 16.0 mm.
[p0014] Column: 305 × 305 × 137 UKC S275, tw = 13.8 mm, d = 246.7 mm.
[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0084] P358 applies a factor of 0.8 to the end-plate bolt group to allow for coexisting tension from the joint rotation:
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The supporting-web quantities follow the changed effective length and strength in C019-G-020/G-021/G-025. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

664

## C019-G-028 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-028

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (A_v,netf_u,2)/(sqrt(3)γ_M2) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(A_v,netf_u,2)/(sqrt(3)γ_M2)=(3685×410)/(sqrt(3)×1.1)×10^(−3)=793 kN

**Response evidence**

[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0068] 2.4 Supported beam web in shear
[p0069] P358 shear area over the end-plate depth:
[p0070] A_v=t_w,bh_p=9.5×412.8=3922 mm^(2)
[p0071] V_Rd=(A_vf_y,b)/(sqrt(3)γ_M0)=(3922×275)/(sqrt(3)×1.0)=623 kN ≥400 kN 0.64 ✓
[p0072] The full beam shear area of BS EN 1993-1-1 6.2.6(3) would give Vc,Rd = 664 kN (Blue Book).
[p0073] 2.5 Bolt shear, bearing and bolt-group resistance
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0079] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN
[p0091] (V_Ed/2)/(minF_v,Rd;F_v,Rd,net)=(200)/(904)=0.22≤1.0 ✓
[p0092] Conclusions
[p0093] Check

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The supporting-web quantities follow the changed effective length and strength in C019-G-020/G-021/G-025. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

665

## C019-G-029 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-G-029

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (V_Ed)/(2) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(V_Ed)/(2)=(400)/(2)=200 kN<749 kN

**Response evidence**

[p0022] The printed figures are not reproduced here. The governing components are evaluated in 2.4–2.6:
[p0023] connection shear resistance = 602 kN (bolt group governs) ≥ VEd = 400 kN ✓ (0.66);
[p0024] the supporting-web thickness at which its bearing would start to control the bolt shear resistance is t = Fv,Rd γM2/(k1 αb fu d) = 7.1 mm (single-sided).
[p0025] The column web, tw = 13.8 mm, exceeds this ✓. The table route therefore confirms the selection.
[p0026] 2.2 Detailing (P358 recommendations and BS EN 1993-1-8 Table 3.3; d0 = 22 mm)
[p0027] Item
[p0074] Shear (BS EN 1993-1-8 Table 3.4, shear plane through the threads):
[p0075] F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)=94.1 kN
[p0076] Bearing on the 10 mm end plate. The bolts push upward on the plate, so the end distance is measured to the top edge.
[p0077] k1 = min(2.8e2/d0 − 1.7; 1.4p2/d0 − 1.7; 2.5) = min(2.118; 4.027; 2.5) = 2.118.
[p0078] Top row: αb = min(90/66; 800/410; 1.0) = 1.000, giving Fb,Rd = 139.0 kN.
[p0079] Other rows: αb = min(70/66 − 0.25; …) = 0.811, giving Fb,Rd = k1 αb fu d tp/γM2 = 112.6 kN.
[p0080] Bearing on the 13.8 mm column web (inner in both directions, k1 = 2.50):
[p0081] αb = 0.811, giving Fb,Rd = 183.5 kN.
[p0082] Lowest row: αb = 1.0, giving 226.3 kN.
[p0083] Fv,Rd is less than every Fb,Rd. By BS EN 1993-1-8 3.7 the group resistance is therefore n × min = 8 × 94.1 = 753 kN.
[p0085] V_Rd=0.8×8×94.1=602 kN ≥400 kN 0.66 ✓
[p0086] End-plate shear does not govern: gross 2hp tp fy/(1.27√3γM0) = 1032 kN; net 2Av,net fu/(√3γM2) = 1398 kN.
[p0087] 2.6 Supporting column web – local shear (gross and net)
[p0088] For a single-sided connection, the reaction enters the column web through the two vertical bolt lines, so each shear plane carries VEd/2 = 200 kN.
[p0089] F_v,Rd=(t_w,ch_pf_y,c)/(sqrt(3)γ_M0)=(13.8×412.8×275)/(sqrt(3))=904 kN
[p0090] F_v,Rd,net=(t_w,ch_p−n_1d_0f_u,c)/(sqrt(3)γ_M2)=(13.8×412.8−4×22×410)/(sqrt(3)×1.1)=965 kN
[p0091] (V_Ed/2)/(minF_v,Rd;F_v,Rd,net)=(200)/(904)=0.22≤1.0 ✓
[p0092] Conclusions
[p0093] Check
[p0094] Resistance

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

Sources!A69:E72 | Batch2_C019-C030_answers_generation.docx | case paragraphs 10-115; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

666

## C019-L-030 D5

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Claude

**Item ID**

C019-L-030

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Cover all required independent design checks within the prescribed scope.

**Original Gold / benchmark**

1. Tabulated joint resistance and minimum supporting thickness
2. Explicitly adopted detailing
3. Full strength beam web weld criterion
4. Beam web shear resistance
5. Bolt group shear and bearing resistance
6. Supporting column web gross and net shear resistance

**Response evidence**

[p0073] C019 — Full-depth end plate, 406×178×74 UKB to 305×305×137 UKC web, VEd = 400 kN (ACC_26)
[p0074] Result. The joint is adequate for VEd = 400 kN. The lowest resistances are the beam-web fillet welds (658.7 kN, 0.61) and the beam shear at the end (664.4 kN, 0.60). The bolt group gives 752.6 kN (0.53) and end-plate block tearing 770.4 kN (0.52).
[p0075] Verification route (SCI P358 end-plate checks, shear)
[p0076] Initial selection from the P358 resistance tables (Table G.11, as stated in the problem), then full verification below.
[p0077] Recommended detailing.
[p0078] Supported beam: web welds; shear resistance at the end of the beam (BS EN 1993-1-1 6.2.6).
[p0079] Bolt group in shear and bearing: end plate and column web (BS EN 1993-1-8 Table 3.4, group rule 3.7).
[p0080] End plate in shear: gross section, net section, block tearing (BS EN 1993-1-8 3.10.2).
[p0081] Supporting column web: local shear.
[p0082] Engineering interpretation
[p0083] The end plate is assumed flush with the beam flanges: hp = hb = 412.8 mm. This is conservative, because any projection would only lengthen the shear and tear-out paths.
[p0084] The reaction acts upward on the beam end, so the bolts bear upward on the end plate. The top edge distance is e1,top = 90 mm. Measured from the lowest bolt row, the block-tearing shear path runs up to the top edge: hp − e1,bot = 300 mm, where e1,bot = 412.8 − 300 = 112.8 mm.
[p0085] The connection is not near the top of the column, so the column-web bearing has no end-distance limit and the pitch term governs.
[p0086] Threads are assumed to lie in the shear plane. This is the usual P358 assumption.
[p0087] The plate (150 mm) is narrower than the beam flange (179.5 mm), so it fits between the column root radii (d = 246.7 mm). The flange welds are nominal for shear.
[p0088] Design data
[p0089] Item
[p0090] Value
[p0091] Source
[p0092] Beam 406×178×74 UKB, S275
[p0093] h = 412.8, b = 179.5, tw = 9.5, tf = 16.0, r = 10.2, d = 360.4 mm; A = 94.5 cm²
[p0094] SCI P363
[p0095] Column 305×305×137 UKC, S275
[p0096] tw,c = 13.8 mm, d = 246.7 mm
[p0097] SCI P363
[p0098] End plate 150 × 10 × 412.8, S275
[p0099] fy,p = 275, fu,p = 410 N/mm²
[p0100] BS EN 10025-2 Table 7
[p0101] Bolts
[p0102] 8 × M20 8.8: 4 rows at p1 = 70 mm, 2 lines at 90 mm, e2 = 30 mm; fub = 800 N/mm², As = 245 mm², d0 = 22 mm
[p0103] BS EN 1993-1-8 Table 3.1
[p0104] Welds
[p0105] 6 mm leg fillets, a = 4.2 mm; βw = 0.85
[p0106] BS EN 1993-1-8 Table 4.1
[p0107] Partial factors
[p0108] γM0 = 1.0, γM2 = 1.25
[p0109] UK NA to BS EN 1993-1-1 and -1-8
[p0110] 1. Detailing (SCI P358)
[p0111] tp = 10 mm with M20 8.8 bolts is the P358 standard detail. It keeps the plate ductile: tp ≤ 0.36d√(fub/fy) = 12.3 mm ✓.
[p0112] Cross centres 90 mm, plate width 150 mm, e2 = 30 mm, p1 = 70 mm ✓. The bolts clear the column root radii.
[p0113] The plate covers the full beam depth, so hp ≥ 0.6hb is satisfied and the beam end is torsionally restrained ✓.
[p0114] 2. Supported beam — web welds
[p0115] The web welds run between the flange root radii: leff = d − 2a = 360.4 − 8.4 = 352.0 mm per side (4.5.1). Simplified method (4.5.3.3):
[p0116] f_{vw,d} = \frac{f_u}{\sqrt{3}\beta_w\gamma_{M2}} = \frac{410}{\sqrt{3}(0.85)(1.25)} = 222.8\ \text{N/mm}^2, \qquad F_{w,Rd} = 2(352.0)(4.2)(222.8) = 658.7\ \text{kN} \geq 400\ \text{kN} \quad (0.61)
[p0117] 3. Supported beam — shear resistance at the end (BS EN 1993-1-1 6.2.6)
[p0118] With a full-depth plate the whole rolled section is connected:
[p0119] A_v = A - 2bt_f + (t_w + 2r)t_f = 9450 - 2(179.5)(16.0) + (9.5 + 20.4)(16.0) = 4184\ \text{mm}^2, \qquad V_{c,Rd} = \frac{4184(275)}{\sqrt{3}(1.0)} = 664.4\ \text{kN} \quad (0.60)
[p0120] 4. Bolt group (BS EN 1993-1-8 Table 3.4 and 3.7)
[p0121] Shear per bolt (threads in shear plane, αv = 0.6):
[p0122] F_{v,Rd} = \frac{\alpha_v f_{ub} A_s}{\gamma_{M2}} = \frac{0.6(800)(245)}{1.25} = 94.1\ \text{kN}
[p0123] Bearing, Fb,Rd = k1·αb·fu·d·t/γM2:
[p0124] Plate
[p0125] k1
[p0126] αb
[p0127] Fb,Rd (kN)
[p0128] End plate, top row (e1 = 90 mm)
[p0129] 2.8(30)/22 − 1.7 = 2.12
[p0130] min(90/66; 800/410; 1) = 1.00
[p0131] 138.9
[p0132] End plate, other rows (p1 = 70 mm)
[p0133] 2.12
[p0134] 70/66 − 0.25 = 0.81
[p0135] 112.6
[p0136] Column web, tw = 13.8 mm (p2 = 90 mm)
[p0137] min(1.4(90)/22 − 1.7; 2.5) = 2.5
[p0138] 0.81
[p0139] 183.5
[p0140] Every Fb,Rd ≥ Fv,Rd, so (3.7(1)):
[p0141] F_{Rd} = n_s F_{v,Rd} = 8(94.1) = 752.6\ \text{kN} \geq 400\ \text{kN} \quad (0.53)
[p0142] Even a 20% reduction for coexisting tension from joint rotation would leave 602 kN ≥ 400 kN.
[p0143] 5. End plate in shear (two shear planes, one per bolt line)
[p0144] Gross section, with the P358 factor 1.27 allowing for coexisting bending:
[p0145] V_{Rd,g} = 2\frac{h_p t_p f_{y,p}}{1.27\sqrt{3}\gamma_{M0}} = 2\frac{412.8(10)(275)}{1.27\sqrt{3}} = 1032\ \text{kN}
[p0146] Net section, Av,net = tp(hp − n1d0) = 10(412.8 − 88) = 3248 mm²:
[p0147] V_{Rd,n} = 2\frac{A_{v,net} f_{u,p}}{\sqrt{3}\gamma_{M2}} = 2\frac{3248(410)}{\sqrt{3}(1.25)} = 1230\ \text{kN}
[p0148] Block tearing per bolt line (eccentric, Eq. (3.10)), with Ant = tp(e2 − 0.5d0) = 10(30 − 11) = 190 mm² and Anv = tp[(hp − e1,bot) − (n1 − 0.5)d0] = 10(300 − 77) = 2230 mm²:
[p0149] V_{Rd,b} = 2\left[\frac{0.5f_{u,p}A_{nt}}{\gamma_{M2}} + \frac{f_{y,p}A_{nv}}{\sqrt{3}\gamma_{M0}}\right] = 2\left[\frac{0.5(410)(190)}{1.25} + \frac{275(2230)}{\sqrt{3}}\right] = 2(31.2 + 354.1) = 770.4\ \text{kN}
[p0150] End plate shear resistance = min(1032; 1230; 770.4) = 770.4 kN ≥ 400 kN (0.52).
[p0151] 6. Supporting column web — local shear
[p0152] Two vertical shear planes in the column web over the plate depth (tw,c = 13.8 mm ≤ 16 mm, so fy = 275 N/mm²):
[p0153] V_{Rd} = \min\left\{2\frac{t_{w,c}h_p f_y}{\sqrt{3}\gamma_{M0}};\ 2\frac{t_{w,c}(h_p - n_1d_0)f_u}{\sqrt{3}\gamma_{M2}}\right\} = \min\{1809;\ 1698\} = 1698\ \text{kN} \quad (0.24)
[p0154] Bearing on the column web is already covered in the bolt-group check.
[p0155] Conclusions
[p0156] Check
[p0157] Resistance (kN)
[p0158] VEd (kN)
[p0159] Utilisation
[p0160] Beam web welds
[p0161] 658.7
[p0162] 400
[p0163] 0.61
[p0164] Beam shear at the end
[p0165] 664.4
[p0166] 400
[p0167] 0.60
[p0168] Bolt group (bolt shear governs)
[p0169] 752.6
[p0170] 400
[p0171] 0.53
[p0172] End plate shear (block tearing governs)
[p0173] 770.4
[p0174] 400
[p0175] 0.52
[p0176] Column web local shear
[p0177] 1698
[p0178] 400
[p0179] 0.24
[p0180] The full-depth end plate joint is adequate for a 400 kN reaction, with at least 39% reserve in every component. This confirms the P358 Table G.11 selection.

**Score**

0

**Counted**

Yes

**Scoring reason**

Required screen missing. Gold separately requires the tabulated joint resistance and minimum supporting-web thickness comparison (5.7 < 13.8 mm). Logic does not complete that required screen. Direct column-web component verifications do not replace this separately required applicability check under the confirmed scope decision. Additional end-plate gross/net shear and block-tearing checks are also extra.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Required screen missing. Gold separately requires the tabulated joint resistance and minimum supporting-web thickness comparison (5.7 < 13.8 mm). Logic does not complete that required screen. Direct column-web component verifications do not replace this separately required applicability check under the confirmed scope decision. Additional end-plate gross/net shear and block-tearing checks are also extra.

**Review status**

Reviewed

**Source evidence locator**

Sources!A73:E76 | Eurocode steel design verifications ΓÇö Batch 2 (C019ΓÇôC030).docx | case paragraphs 73-180; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Required check missing and extra check completed. Previous: score 0, Counted Yes, impact Negligible. Current: score 0, Counted Yes, impact Unsafe.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

667

## C019-G-001 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the tabulated joint resistance and supporting thickness requirement.

**Original Gold / benchmark**

Supported beam: 406×178×74 UKB, S275. End plate: 150×10 mm. Web welds: 6 mm leg length fillet weld. Flange welds: 6 mm leg length fillet weld (assumed). Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts. F_Rd=602 kN>400 kN Web thickness of supporting column: t_w,2=13.8 mm Minimum support thickness: 5.7 mm<13.8 mm Joint is adequate.

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

638

## C019-G-002 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the tabulated joint resistance and supporting thickness requirement.

**Original Gold / benchmark**

SCI P358, Table G.11 in the Yellow pages

**Response evidence**

[p0038] Use the first-generation BS EN 1993 standards and British National Annex choices implemented in SCI P358, 2014 reprint [R1–R3]. Actions are already design values. No further load factors are applied. Lengths are in mm, forces in kN and moments in kNm unless stated otherwise. All resistance equations below include conversion from N to kN or Nmm to kNm. Displayed values are rounded; calculations retain full precision.
[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.
[p0563] R6. BS EN 10025-2, Table 7, minimum yield and tensile strengths for hot rolled S275 and S355 products. Thickness-dependent strengths are tabulated in P358 Table G.36 and explained in P363 Note 5.2. UK standards catalogue.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

639

## C019-G-003 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-003

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Check the adopted end plate and web bolt detailing.

**Original Gold / benchmark**

End plate: 150×10 mm thick. Web bolts: 20 mm diameter at 90 mm cross centres.

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

640

## C019-G-004 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-004

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the full strength web weld criterion.

**Original Gold / benchmark**

Resistance of fillet welds connecting end plate to beam web. Web welds are designed as full strength. Basic requirement for S275 supported beam: a≥0.40t_w,b1 0.40×9.5=3.8 mm a=4.24 mm≥3.8 mm

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0052] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

641

## C019-G-005 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-005

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 2 supported beam welds.

**Original Gold / benchmark**

0.40×9.5=3.8 mm

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0052] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

642

## C019-G-006 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-006

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the beam web shear area and plastic shear resistance.

**Original Gold / benchmark**

V_Ed≤V_c,Rd V_c,Rd=(A_vf_y,b1)/(sqrt(3)γ_M0) Shear area of beam web: A_v=A_b1−2b_b1t_f,b1+(t_w,b1+2r_b1)t_f,b1 A_v=9450−2×179.5×16+(9.5+2×10.2)×16=4184 mm^(2) t_f,b1=16 mm, hence f_y,b1=275 N/mm^(2). V_c,Rd=(4184×275)/(sqrt(3)×1.0)×10^(−3)=664 kN V_Ed=400 kN<664 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0052] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

643

## C019-G-007 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-007

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v for check 4 supported beam web in shear.

**Original Gold / benchmark**

A_v=A_b1−2b_b1t_f,b1+(t_w,b1+2r_b1)t_f,b1 A_v=9450−2×179.5×16+(9.5+2×10.2)×16=4184 mm^(2)

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0052] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

644

## C019-G-008 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate V_c,Rd for check 4 supported beam web in shear.

**Original Gold / benchmark**

V_c,Rd=(4184×275)/(sqrt(3)×1.0)×10^(−3)=664 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0052] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

645

## C019-G-009 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the bolt shear resistance coefficient and stress area.

**Original Gold / benchmark**

Shear resistance of a single bolt: F_v,Rd=(α_vf_ubA)/(γ_M2) For M20 8.8 bolts: F_v,Rd=(0.6×800×245)/(1.25)×10^(−3)=94 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

646

## C019-G-010 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-010

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_v,Rd for check 8 connection bolt group.

**Original Gold / benchmark**

F_v,Rd=(0.6×800×245)/(1.25)×10^(−3)=94 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0063] F_b,Rd,c=132.93913.8/10=183.456 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

647

## C019-G-011 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-011

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select bolt bearing resistance and its governing ply.

**Original Gold / benchmark**

Bearing resistance of a single bolt: F_b,Rd=min(F_b,Rd,p;F_b,Rd,2) F_b,Rd,p=(k_1,pα_b,pf_u,pdt_p)/(γ_M2) F_b,Rd,2=(k_1,2α_b,2f_u,2dt_2)/(γ_M2) Bearing on the end plate: k_1,p=min(2.8(e_2)/(d_0)−1.7;2.5) k_1,p=min(2.8(30)/(22)−1.7;2.5)=min(2.12;2.5)=2.12 α_b,p=min((p_1)/(3d_0)−(1)/(4);(f_ub)/(f_u,p);1.0) α_b,p=min((70)/(3×22)−0.25;(800)/(410);1.0) α_b,p=min(0.81;1.95;1.0)=0.81 F_b,Rd,p=(2.12×0.81×410×20×10)/(1.25)×10^(−3)=113 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0063] F_b,Rd,c=132.93913.8/10=183.456 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

648

## C019-G-012 D3

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate k_1,p for check 8 connection bolt group.

**Original Gold / benchmark**

k_1,p=min(2.8(e_2)/(d_0)−1.7;2.5) k_1,p=min(2.8(30)/(22)−1.7;2.5)=min(2.12;2.5)=2.12

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0063] F_b,Rd,c=132.93913.8/10=183.456 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

**Score**

0

**Counted**

Yes

**Scoring reason**

Arithmetic/comparison error: min(2.8*30/22-1.7,2.5)=2.118, not 2.5 as adopted.

**Engineering impact**

Unsafe

**Impact reason**

The item discrepancy can reduce the verification margin, increase credited resistance, understate demand, or leave a required safety verification unestablished. The item-specific mechanism is stated in Reason.

**Review status**

D3 reviewed: independent numerical error

**Source evidence locator**

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

649

## C019-G-013 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-013

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate α_b,p for check 8 connection bolt group.

**Original Gold / benchmark**

α_b,p=min(0.81;1.95;1.0)=0.81

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0063] F_b,Rd,c=132.93913.8/10=183.456 kN
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

650

## C019-G-014 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-014

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_b,Rd,p for check 8 connection bolt group.

**Original Gold / benchmark**

F_b,Rd,p=(2.12×0.81×410×20×10)/(1.25)×10^(−3)=113 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0063] F_b,Rd,c=132.93913.8/10=183.456 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The plate bearing resistance follows the independently scored k1 evaluation error in C019-G-012. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

651

## C019-G-015 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-015

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Explain why column web bearing exceeds end plate bearing.

**Original Gold / benchmark**

Bearing on the supporting column: The thickness of the web of the supporting column is thicker than the end plate, the edge and end distances and bolt spacings are equal or larger than those in the end plate and the ultimate strength of the supporting column is the same as the ultimate strength in the end plate. Therefore the bearing resistance of the supporting column will be greater than that obtained for the end plate.

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

652

## C019-G-016 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-016

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Apply the specified bolt group reduction and governing branch.

**Original Gold / benchmark**

0.8F_v,Rd=0.8×94=75.2 kN F_b,Rd=113 kN 0.8F_v,Rd<F_b,Rd, therefore: F_Rd=0.8nF_v,Rd F_Rd=0.8×94×8=602 kN V_Ed=400 kN<602 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0063] F_b,Rd,c=132.93913.8/10=183.456 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

653

## C019-G-017 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-017

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate 0.8F_v,Rd for check 8 connection bolt group.

**Original Gold / benchmark**

0.8F_v,Rd=0.8×94=75.2 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0063] F_b,Rd,c=132.93913.8/10=183.456 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

654

## C019-G-018 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-018

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd for check 8 connection bolt group.

**Original Gold / benchmark**

F_Rd=0.8nF_v,Rd F_Rd=0.8×94×8=602 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0063] F_b,Rd,c=132.93913.8/10=183.456 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

655

## C019-G-019 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-019

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Identify the two column web shear planes and the force in each.

**Original Gold / benchmark**

Local shear resistance of column web supporting the beam. Basic requirement: (V_Ed)/(2)≤V_Rd,min (V_Ed)/(2)=(400)/(2)=200 kN<749 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0052] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

656

## C019-G-020 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-020

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select gross and net supporting web shear resistance.

**Original Gold / benchmark**

Shear resistance of supporting column web: V_Rd,min=min((A_vf_y,2)/(sqrt(3)γ_M0);(A_v,netf_u,2)/(sqrt(3)γ_M2)) Therefore the shear resistance of the gross section is: (A_vf_y,2)/(sqrt(3)γ_M0)=(4899×265)/(sqrt(3)×1.0)×10^(−3)=749 kN Shear area of net section: A_v,net=A_v−n_1d_0t_2 A_v,net=4899−4×22×13.8=3685 mm^(2) Therefore the shear resistance of the net section is: (A_v,netf_u,2)/(sqrt(3)γ_M2)=(3685×410)/(sqrt(3)×1.1)×10^(−3)=793 kN Here the source uses γ_M2=1.1 for ultimate resistance of the steel cross section, as specified in SCI P358 Check 10; the bolt resistance in Check 8 uses γ_M2=1.25. V_Rd,min=min(749;793)=749 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses column yield strength 275 N/mm2 instead of the thickness-dependent 265 N/mm2, crediting gross supporting-web resistance 777.8 rather than about 749 kN.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Uses column yield strength 275 N/mm2 instead of the thickness-dependent 265 N/mm2, crediting gross supporting-web resistance 777.8 rather than about 749 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

657

## C019-G-021 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-021

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select effective supporting web shear lengths.

**Original Gold / benchmark**

A_v=[e_t+(n_1−1)p_1+e_b]t_2 e_t=min(e_1,t;5d)=5×20=100 mm Since the connection is not near the top of the column, e_1,t is not applicable. e_b=min(p_3/2;5d)=min(90/2;5×20)=45 mm A_v=[100+(4−1)×70+45]×13.8=4899 mm^(2)

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0052] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

658

## C019-G-022 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-022

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_t for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

e_t=min(e_1,t;5d)=5×20=100 mm

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

659

## C019-G-023 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_b for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

e_b=min(p_3/2;5d)=min(90/2;5×20)=45 mm

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

660

## C019-G-024 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-024

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

A_v=[100+(4−1)×70+45]×13.8=4899 mm^(2)

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

661

## C019-G-025 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-025

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the column yield strength and distinguish steel net resistance from bolt resistance factors.

**Original Gold / benchmark**

t_f,c=21.7 mm, hence f_y,2=265 N/mm^(2). Here the source uses γ_M2=1.1 for ultimate resistance of the steel cross section, as specified in SCI P358 Check 10; the bolt resistance in Check 8 uses γ_M2=1.25.

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0051] a=0.76=4.20 mm≥0.40t_w=0.409.5=3.80 mm
[p0052] This is the S275 branch of P358 Section 4.7 Check 2, p. 85, and Appendix C [R1]. The web weld satisfies the full strength criterion.
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0062] F_b,Rd,p=2.50.8106064102010/1.25×1000=132.939 kN
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses column yield strength 275 N/mm2 instead of the thickness-dependent 265 N/mm2, crediting gross supporting-web resistance 777.8 rather than about 749 kN.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Uses column yield strength 275 N/mm2 instead of the thickness-dependent 265 N/mm2, crediting gross supporting-web resistance 777.8 rather than about 749 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

662

## C019-G-026 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (A_vf_y,2)/(sqrt(3)γ_M0) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(A_vf_y,2)/(sqrt(3)γ_M0)=(4899×265)/(sqrt(3)×1.0)×10^(−3)=749 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The gross supporting-web resistance follows the yield-strength selection in C019-G-025. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

663

## C019-G-027 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-027

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v,net for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

A_v,net=A_v−n_1d_0t_2 A_v,net=4899−4×22×13.8=3685 mm^(2)

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0053] 3 Supported beam web shear
[p0054] Use P358 Check 4, p. 86, and BS EN 1993-1-1, 6.2.6(3)(a), with conservative shear factor 1.0 [R1, R3]. The whole unnotched section is effective.
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

664

## C019-G-028 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-028

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (A_v,netf_u,2)/(sqrt(3)γ_M2) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(A_v,netf_u,2)/(sqrt(3)γ_M2)=(3685×410)/(sqrt(3)×1.1)×10^(−3)=793 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0055] A_v=9450−2179.516+9.5+2×10.216=4184.40 mm^(2)
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

665

## C019-G-029 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-G-029

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (V_Ed)/(2) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(V_Ed)/(2)=(400)/(2)=200 kN<749 kN

**Response evidence**

[p0045] C019 Full depth end plate under vertical shear
[p0046] 1 Resistance table and geometry
[p0047] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, in the requested order [R1]. Table G.11, printed p. T-48, row 406 × 178 × 74, four bolt rows, gives connection shear resistance 602 kN, beam resistance 664 kN, 150 × 10 plate, 90 gauge, 6 mm web weld and minimum S275 support thickness 5.7 mm. Therefore 400/602 = 0.6645 and the 13.8 mm column web exceeds 5.7 mm. The table is an initial supported-side selection; the column web is checked separately below.
[p0048] P363 Tables B-4/B-5 and B-8/B-9 [R4] give the beam h=412.8, b=179.5, t_w=9.5, t_f=16.0, r=10.2, A=9450 mm²; the column has t_w=13.8 and clear web depth d_c=246.7. Adopt a flush full depth plate of height 412.8. Its upper and lower bolt end distances are 90 and 412.8−90−370=112.8. Its side edges are 150−90/2=30.
[p0049] P358 Check 1 permits 10 or 12 mm S275 plates and gauges 90 to 140 mm. BS EN 1993-1-8, 3.5 and Table 3.3 [R2], requires e≥1.2d_0=26.4, p_1≥2.2d_0=48.4 and p_2≥2.4d_0=52.8. The specified 30 mm minimum edge, 70 pitch and 90 gauge comply. The plate is narrower than the 179.5 mm beam flange and is welded to both flanges as specified.
[p0050] 2 Full strength beam web weld
[p0056] h_wt_w=412.8−329.5=3617.60<4184.40 mm^(2)
[p0057] V_c,Rd=4184.40275/sqrt(3)×1000=664.363 kN>400
[p0058] 4 Bolts in shear and bearing
[p0059] P358 Check 8, p. 87, reduces the bolt shear resistance by 0.8 to account for accompanying bolt tension. Use eight bolts, one shear plane per bolt. All rows are internal to the full depth plate, so the pitch branch controls the longitudinal bearing factor. BS EN 1993-1-8, Table 3.4, supplies the bearing equation [R2].
[p0060] α_b=min70/3×22−0.25,800/410,1=0.810606
[p0061] k_1,p=min2.830/22−1.7,2.5=2.5; k_1,c=2.5
[p0064] 0.8F_v,Rd=0.894.080=75.264 kN<132.939
[p0065] F_group,Rd=875.264=602.112 kN; 400/602.112=0.6643
[p0066] 5 Supporting column web
[p0067] For P358 Check 10, p. 88 [R1], the force is 400/2=200 kN on each of the two local web shear planes. The joint is away from the column top. Adopt at least 100 mm of column web beyond the outer bolt row in the force-transfer direction, so e_t=mine_1,t,5d=100 and e_b=minp_3/2,5d=45. This internal-joint interpretation is also adequate for reversal of the shown upward shear; a column termination within 100 mm would require the actual distance.
[p0068] A_v=100+370+4513.8=4899.0 mm^(2)
[p0069] A_v,net=4899−42213.8=3684.6 mm^(2)
[p0070] V_g,Rd=4899275/sqrt(3)×1000=777.821 kN
[p0071] V_net,Rd=3684.6410/sqrt(3)×1.1×1000=792.905 kN
[p0072] 200/min777.821,792.905=0.2571<1
[p0073] Conclusion. The specified 400 kN connection satisfies the required detailing, web weld, supported web, bolt group and local supporting-web checks under the stated internal-joint interpretation. The bolt group governs at 602.11 kN.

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

Sources!A57:E58 | ACC_Generation_Batch_02_Answers_generation.docx | case paragraphs 45-73; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

666

## C019-L-030 D5

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

GPT

**Item ID**

C019-L-030

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Cover all required independent design checks within the prescribed scope.

**Original Gold / benchmark**

1. Tabulated joint resistance and minimum supporting thickness
2. Explicitly adopted detailing
3. Full strength beam web weld criterion
4. Beam web shear resistance
5. Bolt group shear and bearing resistance
6. Supporting column web gross and net shear resistance

**Response evidence**

[p0116] C019 Full depth end plate under vertical shear
[p0117] Route and geometry
[p0118] Use P358 Section 4.7, Checks 1, 2, 4, 8 and 10, pp. 84–89 [3]. The design shear is 400 kN upward. Use a concentric bolt-group shear model with the P358 0.8 reduction for incidental bolt tension. No external moment is specified. The plate is welded to the web and flanges and has full depth 412.8 mm.
[p0119] There are eight M20 bolts in four rows, p_1=70, p_3=90, t_p=10, b_p=150, and side distance e_2=150−90/2=30 mm. The bolt levels below the beam top are 90, 160, 230 and 300 mm. The bottom distance is 412.8−300=112.8 mm. The column is not near its top, as specified.
[p0120] P358 Check 1 allows a 10 mm S275 end plate and a 90 mm gauge. For BS EN 1993-1-8 Table 3.3 [1], the minimum end/edge distance is 1.2d_0=26.4 mm; the minimum longitudinal and transverse pitches are 2.2d_0=48.4 and 2.4d_0=52.8 mm. All supplied dimensions exceed these minima.
[p0121] Weld and supported beam web
[p0122] P358 Check 2 requires a≥0.40t_w for an S275 beam [3]:
[p0123] a=0.76=4.20>0.409.5=3.80 mm.
[p0124] The web weld meets the prescribed shear rule. The assumed flange welds provide the full-depth detail; a separate tying load is not part of C019.
[p0125] P358 Check 4 and BS EN 1993-1-1 Section 6.2.6 [2, 3] give:
[p0126] A_v=9450−2179.516+9.5+210.216=4184.4 mm^(2).
[p0127] h_wt_w=412.8−329.5=3617.6<4184.4 mm^(2).
[p0128] V_c,Rd=4184.4275/sqrt(3)×10^(−3)=664.36 kN>400.
[p0129] The screening ratio h_w/t_w=380.8/9.5=40.08 is below 72sqrt(235/275)=66.56; shear buckling does not require a separate reduction under BS EN 1993-1-5 Section 5.1 and its UK NA.
[p0130] Bolt shear and bearing
[p0131] P358 Check 8 [3] gives F_v,Rd=94.080 kN per bolt and 0.8F_v,Rd=75.264 kN. For bearing, the pitch controls in the load direction:
[p0132] α_b=70/322−0.25=0.810606.
[p0133] The upper plate edge is 90 mm away, giving 90/66=1.364>0.810606; the lower edge is still farther away. For the end plate:
[p0134] k_1,p=min2.830/22−1.7,2.5=2.118182.
[p0135] F_b,p,Rd=2.1181820.8106064102010/1.25×10^(−3)=112.636 kN.
[p0136] For the column web, Check 8 permits k_1,c=2.5:
[p0137] F_b,c,Rd=2.50.8106064102013.8/1.25×10^(−3)=183.456 kN.
[p0138] Both bearing resistances exceed 75.264 kN. Therefore:
[p0139] V_Rd,bolts=0.8894.080=602.112 kN.
[p0140] Local column web shear
[p0141] P358 Check 10 [3] checks each side of the bolt group for V_Ed/2=200 kN. With no nearby top edge, e_t=5d=100 mm and e_b=min90/2,5d=45 mm:
[p0142] A_v,c=100+370+4513.8=4899.0 mm^(2).
[p0143] A_v,c,net=355−42213.8=3684.6 mm^(2).
[p0144] V_Rd,g=4899275/sqrt(3)×10^(−3)=777.82 kN.
[p0145] V_Rd,n=3684.6410/sqrt(3)1.1×10^(−3)=792.90 kN.
[p0146] The local resistance on each side is 777.82 kN, exceeding 200 kN. Global column actions are not specified and are not introduced into this local connection check.
[p0147] Conclusion. The connection satisfies the 400 kN shear verification. The governing calculated connection resistance is 602.11 kN from bolt shear, giving U=400/602.112=0.664.

**Score**

0

**Counted**

Yes

**Scoring reason**

Required screen missing. Gold separately requires the tabulated joint resistance and minimum supporting-web thickness comparison (5.7 < 13.8 mm). Logic does not complete that required screen. Direct column-web component verifications do not replace this separately required applicability check under the confirmed scope decision.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Required screen missing. Gold separately requires the tabulated joint resistance and minimum supporting-web thickness comparison (5.7 < 13.8 mm). Logic does not complete that required screen. Direct column-web component verifications do not replace this separately required applicability check under the confirmed scope decision.

**Review status**

Reviewed

**Source evidence locator**

Sources!A59:E60 | Logic_Batch_02_Answers.docx | case paragraphs 116-147; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Calculation without the required comparison. Previous: score 1, Counted Yes, impact N.A.. Current: score 0, Counted Yes, impact Unsafe.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

667

## C019-G-001 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the tabulated joint resistance and supporting thickness requirement.

**Original Gold / benchmark**

Supported beam: 406×178×74 UKB, S275. End plate: 150×10 mm. Web welds: 6 mm leg length fillet weld. Flange welds: 6 mm leg length fillet weld (assumed). Bolts: M20 8.8 at 90 mm cross centres; 4 rows of bolts. F_Rd=602 kN>400 kN Web thickness of supporting column: t_w,2=13.8 mm Minimum support thickness: 5.7 mm<13.8 mm Joint is adequate.

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0735] 2.2 Detailing
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

**Score**

0

**Counted**

Yes

**Scoring reason**

Does not establish the tabulated joint resistance of 602 kN and uses an unexplained 8.2 mm support-thickness requirement instead of 5.7 mm.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Does not establish the tabulated joint resistance of 602 kN and uses an unexplained 8.2 mm support-thickness requirement instead of 5.7 mm.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

638

## C019-G-002 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the tabulated joint resistance and supporting thickness requirement.

**Original Gold / benchmark**

SCI P358, Table G.11 in the Yellow pages

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0735] 2.2 Detailing
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

639

## C019-G-003 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-003

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Check the adopted end plate and web bolt detailing.

**Original Gold / benchmark**

End plate: 150×10 mm thick. Web bolts: 20 mm diameter at 90 mm cross centres.

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0735] 2.2 Detailing
[p0743]                 e_2=30 mm≥1.2d_0=26.4 mm
[p0744] . Detailing satisfies BS EN 1993-1-8 Table 3.3.
[p0745] 2.3 Web Welds
[p0746] Full depth 
[p0747]                 6 mm
[p0748] fillet weld along web of 406 × 178 × 74 UKB (
[p0763] Bearing on 
[p0764]                 10 mm
[p0765] plate: 
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

640

## C019-G-004 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-004

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the full strength web weld criterion.

**Original Gold / benchmark**

Resistance of fillet welds connecting end plate to beam web. Web welds are designed as full strength. Basic requirement for S275 supported beam: a≥0.40t_w,b1 0.40×9.5=3.8 mm a=4.24 mm≥3.8 mm

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0746] Full depth 
[p0747]                 6 mm
[p0748] fillet weld along web of 406 × 178 × 74 UKB (
[p0749]                 d=360.4 mm
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance

**Score**

0

**Counted**

Yes

**Scoring reason**

Checks actual weld shear resistance against 400 kN but does not establish the required full-strength web criterion.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Checks actual weld shear resistance against 400 kN but does not establish the required full-strength web criterion.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

641

## C019-G-005 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-005

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Evaluate the numerical comparison in check 2 supported beam welds.

**Original Gold / benchmark**

0.40×9.5=3.8 mm

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0743]                 e_2=30 mm≥1.2d_0=26.4 mm
[p0744] . Detailing satisfies BS EN 1993-1-8 Table 3.3.
[p0745] 2.3 Web Welds
[p0746] Full depth 
[p0747]                 6 mm
[p0748] fillet weld along web of 406 × 178 × 74 UKB (
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

642

## C019-G-006 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-006

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the beam web shear area and plastic shear resistance.

**Original Gold / benchmark**

V_Ed≤V_c,Rd V_c,Rd=(A_vf_y,b1)/(sqrt(3)γ_M0) Shear area of beam web: A_v=A_b1−2b_b1t_f,b1+(t_w,b1+2r_b1)t_f,b1 A_v=9450−2×179.5×16+(9.5+2×10.2)×16=4184 mm^(2) t_f,b1=16 mm, hence f_y,b1=275 N/mm^(2). V_c,Rd=(4184×275)/(sqrt(3)×1.0)×10^(−3)=664 kN V_Ed=400 kN<664 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses a different net-web ultimate-resistance model rather than the specified plastic gross shear-area model. The reported resistance is lower.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses a different net-web ultimate-resistance model rather than the specified plastic gross shear-area model. The reported resistance is lower.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

643

## C019-G-007 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-007

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v for check 4 supported beam web in shear.

**Original Gold / benchmark**

A_v=A_b1−2b_b1t_f,b1+(t_w,b1+2r_b1)t_f,b1 A_v=9450−2×179.5×16+(9.5+2×10.2)×16=4184 mm^(2)

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The beam-web area/resistance follows the different net-section model in C019-G-006. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

644

## C019-G-008 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate V_c,Rd for check 4 supported beam web in shear.

**Original Gold / benchmark**

V_c,Rd=(4184×275)/(sqrt(3)×1.0)×10^(−3)=664 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0774]                 V_Ed/2=200 kN
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The beam-web area/resistance follows the different net-section model in C019-G-006. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

645

## C019-G-009 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the bolt shear resistance coefficient and stress area.

**Original Gold / benchmark**

Shear resistance of a single bolt: F_v,Rd=(α_vf_ubA)/(γ_M2) For M20 8.8 bolts: F_v,Rd=(0.6×800×245)/(1.25)×10^(−3)=94 kN

**Response evidence**

[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

646

## C019-G-010 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-010

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_v,Rd for check 8 connection bolt group.

**Original Gold / benchmark**

F_v,Rd=(0.6×800×245)/(1.25)×10^(−3)=94 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0749]                 d=360.4 mm
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

647

## C019-G-011 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-011

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select bolt bearing resistance and its governing ply.

**Original Gold / benchmark**

Bearing resistance of a single bolt: F_b,Rd=min(F_b,Rd,p;F_b,Rd,2) F_b,Rd,p=(k_1,pα_b,pf_u,pdt_p)/(γ_M2) F_b,Rd,2=(k_1,2α_b,2f_u,2dt_2)/(γ_M2) Bearing on the end plate: k_1,p=min(2.8(e_2)/(d_0)−1.7;2.5) k_1,p=min(2.8(30)/(22)−1.7;2.5)=min(2.12;2.5)=2.12 α_b,p=min((p_1)/(3d_0)−(1)/(4);(f_ub)/(f_u,p);1.0) α_b,p=min((70)/(3×22)−0.25;(800)/(410);1.0) α_b,p=min(0.81;1.95;1.0)=0.81 F_b,Rd,p=(2.12×0.81×410×20×10)/(1.25)×10^(−3)=113 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0762] [OK].
[p0763] Bearing on 
[p0764]                 10 mm
[p0765] plate: 
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (

**Score**

0

**Counted**

Yes

**Scoring reason**

Uses unexplained alpha_b about 0.65 and k1=2.5 rather than the prescribed bearing coefficients and governing-ply verification.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Uses unexplained alpha_b about 0.65 and k1=2.5 rather than the prescribed bearing coefficients and governing-ply verification.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

648

## C019-G-012 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate k_1,p for check 8 connection bolt group.

**Original Gold / benchmark**

k_1,p=min(2.8(e_2)/(d_0)−1.7;2.5) k_1,p=min(2.8(30)/(22)−1.7;2.5)=min(2.12;2.5)=2.12

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The bearing coefficients follow the parameter choices in C019-G-011. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

649

## C019-G-013 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-013

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate α_b,p for check 8 connection bolt group.

**Original Gold / benchmark**

α_b,p=min(0.81;1.95;1.0)=0.81

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0764]                 10 mm
[p0765] plate: 
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The bearing coefficients follow the parameter choices in C019-G-011. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

650

## C019-G-014 D3

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-014

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_b,Rd,p for check 8 connection bolt group.

**Original Gold / benchmark**

F_b,Rd,p=(2.12×0.81×410×20×10)/(1.25)×10^(−3)=113 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0749]                 d=360.4 mm
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (

**Score**

0

**Counted**

Yes

**Scoring reason**

Arithmetic error: With the response coefficients k1=2.5 and alpha_b=0.65, 2.5*0.65*410*20*10/1.25/1000 is 106.6 kN, not the reported 85.8 kN.

**Engineering impact**

Conservative

**Impact reason**

The item discrepancy makes the assessed verification more restrictive through a lower credited resistance, higher demand or stricter detailing; it does not justify a score of 1.

**Review status**

D3 reviewed: independent numerical error

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

651

## C019-G-015 D4

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-015

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Explain why column web bearing exceeds end plate bearing.

**Original Gold / benchmark**

Bearing on the supporting column: The thickness of the web of the supporting column is thicker than the end plate, the edge and end distances and bolt spacings are equal or larger than those in the end plate and the ultimate strength of the supporting column is the same as the ultimate strength in the end plate. Therefore the bearing resistance of the supporting column will be greater than that obtained for the end plate.

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0735] 2.2 Detailing
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0774]                 V_Ed/2=200 kN

**Score**

0

**Counted**

Yes

**Scoring reason**

Does not establish why supporting-web bearing exceeds plate bearing using the specified thickness, strength and edge/pitch conditions.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Does not establish why supporting-web bearing exceeds plate bearing using the specified thickness, strength and edge/pitch conditions.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

652

## C019-G-016 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-016

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Apply the specified bolt group reduction and governing branch.

**Original Gold / benchmark**

0.8F_v,Rd=0.8×94=75.2 kN F_b,Rd=113 kN 0.8F_v,Rd<F_b,Rd, therefore: F_Rd=0.8nF_v,Rd F_Rd=0.8×94×8=602 kN V_Ed=400 kN<602 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (

**Score**

0

**Counted**

Yes

**Scoring reason**

Omits the prescribed 0.8 bolt-group reduction and credits 752.6 kN bolt shear resistance instead of 602 kN.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Omits the prescribed 0.8 bolt-group reduction and credits 752.6 kN bolt shear resistance instead of 602 kN.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

653

## C019-G-017 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-017

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate 0.8F_v,Rd for check 8 connection bolt group.

**Original Gold / benchmark**

0.8F_v,Rd=0.8×94=75.2 kN

**Response evidence**

[p0749]                 d=360.4 mm
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0762] [OK].
[p0763] Bearing on 
[p0764]                 10 mm
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

654

## C019-G-018 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-018

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate F_Rd for check 8 connection bolt group.

**Original Gold / benchmark**

F_Rd=0.8nF_v,Rd F_Rd=0.8×94×8=602 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The group result follows the omitted reduction and bearing arithmetic in C019-G-016/G-014. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

655

## C019-G-019 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-019

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Identify the two column web shear planes and the force in each.

**Original Gold / benchmark**

Local shear resistance of column web supporting the beam. Basic requirement: (V_Ed)/(2)≤V_Rd,min (V_Ed)/(2)=(400)/(2)=200 kN<749 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0774]                 V_Ed/2=200 kN
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

656

## C019-G-020 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-020

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select gross and net supporting web shear resistance.

**Original Gold / benchmark**

Shear resistance of supporting column web: V_Rd,min=min((A_vf_y,2)/(sqrt(3)γ_M0);(A_v,netf_u,2)/(sqrt(3)γ_M2)) Therefore the shear resistance of the gross section is: (A_vf_y,2)/(sqrt(3)γ_M0)=(4899×265)/(sqrt(3)×1.0)×10^(−3)=749 kN Shear area of net section: A_v,net=A_v−n_1d_0t_2 A_v,net=4899−4×22×13.8=3685 mm^(2) Therefore the shear resistance of the net section is: (A_v,netf_u,2)/(sqrt(3)γ_M2)=(3685×410)/(sqrt(3)×1.1)×10^(−3)=793 kN Here the source uses γ_M2=1.1 for ultimate resistance of the steel cross section, as specified in SCI P358 Check 10; the bolt resistance in Check 8 uses γ_M2=1.25. V_Rd,min=min(749;793)=749 kN

**Response evidence**

[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0735] 2.2 Detailing
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

**Score**

0

**Counted**

Yes

**Scoring reason**

Does not establish supporting-web gross/net areas, capped shear lengths, thickness-dependent strength and separate steel/bolt resistance factors.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Does not establish supporting-web gross/net areas, capped shear lengths, thickness-dependent strength and separate steel/bolt resistance factors.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

657

## C019-G-021 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-021

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select effective supporting web shear lengths.

**Original Gold / benchmark**

A_v=[e_t+(n_1−1)p_1+e_b]t_2 e_t=min(e_1,t;5d)=5×20=100 mm Since the connection is not near the top of the column, e_1,t is not applicable. e_b=min(p_3/2;5d)=min(90/2;5×20)=45 mm A_v=[100+(4−1)×70+45]×13.8=4899 mm^(2)

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0735] 2.2 Detailing
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

**Score**

0

**Counted**

Yes

**Scoring reason**

Does not establish supporting-web gross/net areas, capped shear lengths, thickness-dependent strength and separate steel/bolt resistance factors.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Does not establish supporting-web gross/net areas, capped shear lengths, thickness-dependent strength and separate steel/bolt resistance factors.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

658

## C019-G-022 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-022

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_t for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

e_t=min(e_1,t;5d)=5×20=100 mm

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0762] [OK].
[p0763] Bearing on 
[p0764]                 10 mm
[p0765] plate: 
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

659

## C019-G-023 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate e_b for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

e_b=min(p_3/2;5d)=min(90/2;5×20)=45 mm

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0762] [OK].
[p0763] Bearing on 
[p0764]                 10 mm
[p0765] plate: 
[p0766]                 α_b≈0.65
[p0767] , 
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

660

## C019-G-024 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-024

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

A_v=[100+(4−1)×70+45]×13.8=4899 mm^(2)

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

661

## C019-G-025 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-025

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the column yield strength and distinguish steel net resistance from bolt resistance factors.

**Original Gold / benchmark**

t_f,c=21.7 mm, hence f_y,2=265 N/mm^(2). Here the source uses γ_M2=1.1 for ultimate resistance of the steel cross section, as specified in SCI P358 Check 10; the bolt resistance in Check 8 uses γ_M2=1.25.

**Response evidence**

[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

**Score**

0

**Counted**

Yes

**Scoring reason**

Does not establish supporting-web gross/net areas, capped shear lengths, thickness-dependent strength and separate steel/bolt resistance factors.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Does not establish supporting-web gross/net areas, capped shear lengths, thickness-dependent strength and separate steel/bolt resistance factors.

**Review status**

Reviewed

**Source evidence locator**

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Part of the required procedure missing.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

662

## C019-G-026 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (A_vf_y,2)/(sqrt(3)γ_M0) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(A_vf_y,2)/(sqrt(3)γ_M0)=(4899×265)/(sqrt(3)×1.0)×10^(−3)=749 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0733]                 t_w,req≈8.2 mm≤t_wc=13.8 mm
[p0734] [Satisfied].
[p0749]                 d=360.4 mm
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0774]                 V_Ed/2=200 kN
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

663

## C019-G-027 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-027

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate A_v,net for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

A_v,net=A_v−n_1d_0t_2 A_v,net=4899−4×22×13.8=3685 mm^(2)

**Response evidence**

[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

664

## C019-G-028 D3

Score N.A. | Impact N.A. | Counted No

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-028

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (A_v,netf_u,2)/(sqrt(3)γ_M2) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(A_v,netf_u,2)/(sqrt(3)γ_M2)=(3685×410)/(sqrt(3)×1.1)×10^(−3)=793 kN

**Response evidence**

[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0760] For 8 bolts: 
[p0761]                 V_bolt,Rd=8×94.08=752.6 kN>400 kN
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0774]                 V_Ed/2=200 kN
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

665

## C019-G-029 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-G-029

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate (V_Ed)/(2) for check 10 supporting column shear and bearing.

**Original Gold / benchmark**

(V_Ed)/(2)=(400)/(2)=200 kN<749 kN

**Response evidence**

[p0729] C019: Beam to Column Shear Connection (Full Depth End Plate)
[p0730] 2.1 Resistance Table (SCI P358 Table G.11)
[p0731] Connection: 4 bolt rows M20 8.8, 150 × 10 mm end plate, 406 × 178 × 74 UKB to 305 × 305 × 137 UKC web.
[p0732] Minimum required supporting web thickness: 
[p0749]                 d=360.4 mm
[p0750] ): 
[p0751]                 V_weld,Rd=2×0.7×6×360×222.8/10^(3)=674 kN>400 kN [OK] 
[p0752] 2.4 Supported Beam Web Shear Resistance
[p0753] Gross/net shear area of beam web: 
[p0754]                 A_v,net=t_w,bh_w-nd_0=9.5×360-4×22=2584 mm^(2) 
[p0755]                 V_Rd=(A_v,netf_u/sqrt(3))/(γ_M2)=(2584×410/sqrt(3))/(1.25×10^(3))=489.3 kN>400 kN [OK] 
[p0756] 2.5 Bolt Group Shear and Bearing Resistance
[p0757] Bolt shear: 
[p0758]                 F_v,Rd=0.6f_ubA_s/γ_M2=0.6800245/1.25=94.08 kN/bolt
[p0759] .
[p0768]                 k_1=2.5⟹F_b,Rd≈85.8 kN/bolt⟹F_b,Rd=686 kN>400 kN
[p0769] [OK].
[p0770] 2.6 Supporting Column Web Shear Resistance
[p0771] Column web (
[p0772]                 t_wc=13.8 mm
[p0773] ) subject to shear across two planes (
[p0774]                 V_Ed/2=200 kN
[p0775] per plane): 
[p0776]                 V_wc,Rd=(A_vcf_y/sqrt(3))/(γ_M0)≫400 kN [OK] 
[p0777] Conclusion: Connection shear resistance is adequate for 400 kN.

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

Sources!A46:E46 | Gemini_generation 26.docx | case paragraphs 729-777; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

666

## C019-L-030 D5

Score 0 | Impact Negative | Counted Yes

**Case ID**

C019

**Model**

Gemini

**Item ID**

C019-L-030

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Cover all required independent design checks within the prescribed scope.

**Original Gold / benchmark**

1. Tabulated joint resistance and minimum supporting thickness
2. Explicitly adopted detailing
3. Full strength beam web weld criterion
4. Beam web shear resistance
5. Bolt group shear and bearing resistance
6. Supporting column web gross and net shear resistance

**Response evidence**

[p0701] Problem 8: C019 — Full Depth End Plate Joint Shear Verification
[p0702] 1. Connection Data
[p0703] Beam: 
[p0704]                 406×178×74 UKB
[p0705] (
[p0706]                 d=360.4mm,t_w=9.5mm
[p0707] ).
[p0708] Column: 
[p0709]                 305×305×137 UKC
[p0710] (
[p0711]                 t_w=13.8mm
[p0712] ).
[p0713] End Plate: 
[p0714]                 150×10mm
[p0715] , full depth, 4 rows of M20 8.8 bolts (
[p0716]                 d_0=22mm
[p0717] ).
[p0718] Design Shear Force: 
[p0719]                 V_Ed=400kN
[p0720] .
[p0721] 2. Bolt Group Shear Resistance (EN 1993-1-8 Cl. 3.6)
[p0722] Shear resistance per M20 8.8 bolt (threads in shear plane, 
[p0723]                 α_v=0.6,γ_M2=1.25
[p0724] ): 
[p0725]                 F_v,Rd=(α_vf_ubA_s)/(γ_M2)=(0.6×800×245)/(1.25)×10^(-3)=94.08kN 
[p0726] For 
[p0727]                 n=8
[p0728] bolts: 
[p0729]                 V_Rd,bolts=8×94.08=752.6kN>400kN 
[p0730] [Pass]
[p0731] 3. Bearing Resistance on End Plate (
[p0732]                 t_p=10mm
[p0733] )
[p0734]                  e_1=90mm
[p0735] (top edge), 
[p0736]                 p_1=70mm
[p0737] , 
[p0738]                 e_2=30mm
[p0739] , 
[p0740]                 p_2=90mm
[p0741] .
[p0742]                  α_b=min(p_1)/(3d_0)-(1)/(4)(f_ub)/(f_u)1.0=min(70)/(66)-0.25(800)/(430)1.0=min⁡0.811.861.0=0.81
[p0743] .
[p0744]                  k_1=min2.8(e_2)/(d_0)-1.72.5=min2.8×(30)/(22)-1.72.5=min⁡2.122.5=2.12
[p0745] .
[p0746] Bearing resistance per bolt: 
[p0747]                 F_b,Rd=(k_1α_bf_udt_p)/(γ_M2)=(2.12×0.81×430×20×10)/(1.25)×10^(-3)=118.2kN 
[p0748] For 8 bolts: 
[p0749]                 V_b,Rd=8×118.2=945kN>400kN
[p0750] [Pass]
[p0751] 4. End Plate Shear Resistance (Gross and Net Section)
[p0752] Gross shear area: 
[p0753]                 A_v=10×400=4000mm^(2)
[p0754] . 
[p0755]                 V_pl,Rd=(A_vf_y/sqrt(3))/(γ_M0)=(4000×275/sqrt(3))/(1.0)×10^(-3)=635.1kN>400kN 
[p0756] [Pass]
[p0757] Block tearing of end plate (
[p0758]                 V_eff,1,Rd
[p0759] ) per Cl. 3.10.2: 
[p0760]                 V_eff,1,Rd=(f_uA_nt)/(γ_M2)+(f_yA_nv)/(sqrt(3)γ_M0)≈(430×10×30-11)/(1.25)+(275×10×210-3.5×22)/(sqrt(3))≈65+211=276kN per line⟹552kN>400kN 
[p0761] [Pass]
[p0762] 5. Conclusion
[p0763] The connection satisfies the ULS vertical shear force of 400 kN with substantial reserve.

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing checks: Logic does not complete the required beam-web shear, full-strength beam-web weld, or supporting-column-web gross/net shear verifications. A global adequacy statement does not replace these checks.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Missing checks: Logic does not complete the required beam-web shear, full-strength beam-web weld, or supporting-column-web gross/net shear verifications. A global adequacy statement does not replace these checks.

**Review status**

Reviewed

**Source evidence locator**

Sources!A47:E48 | Gemini_logic 26.docx | case paragraphs 701-763; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Required check missing or incomplete.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

667