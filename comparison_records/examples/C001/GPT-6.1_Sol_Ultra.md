# C001 comparison records for GPT-6.1 Sol Ultra

The current score and impact appear above each archived evidence record. Historical values within the evidence are retained for traceability.

## C001-G-001 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine the beam section properties.

**Original Gold / benchmark**

h = 306.6 mm; b = 165.7 mm; W_pl,y = 720 cm³; I_z = 896 cm⁴; I_w = 0.195 dm⁶; I_t = 22.2 cm⁴; t_f = 11.8 mm

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0014] ε=sqrt(235/f_y)=sqrt(235/275)=0.924
[p0015] Classification (EN 1993-1-1 Table 5.2):
[p0016] Flange outstand: c_f=b−t_w−2r/2=165.7−6.7−2×8.9/2=70.6 mm, so c_f/t_f=5.98≤9ε=8.32 → Class 1.
[p0017] Web in bending: c_w/t_w=265.2/6.7=39.6≤72ε=66.6 → Class 1.
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0030] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_t)/(π^(2)EI_z))
[p0031] (π^(2)EI_z)/(L_cr,1^(2))=(π^(2)×210000×896×10^(4))/(7613^(2))=320.4 kN
[p0032] (I_w)/(I_z)=(0.195×10^(12))/(896×10^(4))=21763 mm^(2)
[p0033] (L_cr,1^(2)GI_t)/(π^(2)EI_z)=56124 mm^(2)
[p0034] M_cr,1=1.35×320.4×sqrt(21763+56124)×10^(−3)=120.7 kNm
[p0035] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

2

## C001-G-002 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for beam section properties.

**Original Gold / benchmark**

SCI P363.

**Response evidence**

[p0007] Section properties: SCI P363 (Blue Book). The “tabulated route” values are read from the current Blue Book EC3/UK NA tables.
[p0008] Each answer follows the numbering of the prompt’s Section 2 (“Required checks and scope”). ✓ means the check is satisfied; × means it is not.
[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0014] ε=sqrt(235/f_y)=sqrt(235/275)=0.924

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

3

## C001-G-003 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-003

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine the yield strength for the beam flange thickness.

**Original Gold / benchmark**

For material properties,
t_f = 11.8 mm ≤ 16 mm
f_y = 275 N/mm²

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0014] ε=sqrt(235/f_y)=sqrt(235/275)=0.924
[p0015] Classification (EN 1993-1-1 Table 5.2):
[p0016] Flange outstand: c_f=b−t_w−2r/2=165.7−6.7−2×8.9/2=70.6 mm, so c_f/t_f=5.98≤9ε=8.32 → Class 1.
[p0017] Web in bending: c_w/t_w=265.2/6.7=39.6≤72ε=66.6 → Class 1.
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)
[p0076] 1.04
[p0077] Not adequate
[p0078] The 305 × 165 × 46 UKB in S275 is adequate for the 55 kN central load hung from the bottom flange.
[p0079] It is not adequate (about 4 % overstressed) when the same load is applied at top-flange level. The destabilizing load and the lack of top-flange restraint at the supports govern.
[p0080] For Case 2, either positive lateral/torsional restraint to the top flange at the supports is needed (for example web cleats or end plates fixing both flanges, which removes the “+2h” term), or a heavier section.
[p0081] Bearing on the masonry, web bearing and shear are outside the stated scope.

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

4

## C001-G-004 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-004

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for yield strength for the beam flange thickness.

**Original Gold / benchmark**

3-1-1/3.2.1 and NA.2.4; BS EN 10025-2.

**Response evidence**

[p0005] Material: fy and fu from BS EN 10025-2 / BS EN 10210-1, as the UK NA requires. E = 210 000 N/mm², G = 81 000 N/mm².
[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0014] ε=sqrt(235/f_y)=sqrt(235/275)=0.924
[p0015] Classification (EN 1993-1-1 Table 5.2):
[p0016] Flange outstand: c_f=b−t_w−2r/2=165.7−6.7−2×8.9/2=70.6 mm, so c_f/t_f=5.98≤9ε=8.32 → Class 1.
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0044] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so
[p0045] L_cr,2=1.2×7000+2×306.6=9013 mm
[p0046] (π^(2)EI_z)/(L_cr,2^(2))=228.6 kN

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: 3-1-1/3.2.1 and NA.2.4; BS EN 10025-2.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

5

## C001-G-005 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-005

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the design bending moment.

**Original Gold / benchmark**

M_Ed=(F_EdL)/(4)=(55.0×7)/(4)=96.3 kNm

**Response evidence**

[p0015] Classification (EN 1993-1-1 Table 5.2):
[p0016] Flange outstand: c_f=b−t_w−2r/2=165.7−6.7−2×8.9/2=70.6 mm, so c_f/t_f=5.98≤9ε=8.32 → Class 1.
[p0017] Web in bending: c_w/t_w=265.2/6.7=39.6≤72ε=66.6 → Class 1.
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0029] Elastic critical moment (NCCI SN003, zg = 0):
[p0030] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_t)/(π^(2)EI_z))
[p0031] (π^(2)EI_z)/(L_cr,1^(2))=(π^(2)×210000×896×10^(4))/(7613^(2))=320.4 kN
[p0032] (I_w)/(I_z)=(0.195×10^(12))/(896×10^(4))=21763 mm^(2)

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

6

## C001-G-006 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-006

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the Case 1 effective-length expression.

**Original Gold / benchmark**

For the bottom-flange suspended, non-destabilising load with end restraint to the bottom flange only:
kL = L + 2h.

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0044] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so
[p0045] L_cr,2=1.2×7000+2×306.6=9013 mm
[p0046] (π^(2)EI_z)/(L_cr,2^(2))=228.6 kN
[p0078] The 305 × 165 × 46 UKB in S275 is adequate for the 55 kN central load hung from the bottom flange.
[p0079] It is not adequate (about 4 % overstressed) when the same load is applied at top-flange level. The destabilizing load and the lack of top-flange restraint at the supports govern.
[p0080] For Case 2, either positive lateral/torsional restraint to the top flange at the supports is needed (for example web cleats or end plates fixing both flanges, which removes the “+2h” term), or a heavier section.
[p0081] Bearing on the masonry, web bearing and shear are outside the stated scope.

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

7

## C001-G-007 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-007

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the effective-length rules used.

**Original Gold / benchmark**

SCI P360, Section 3.3.

**Response evidence**

[p0007] Section properties: SCI P363 (Blue Book). The “tabulated route” values are read from the current Blue Book EC3/UK NA tables.
[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0014] ε=sqrt(235/f_y)=sqrt(235/275)=0.924
[p0015] Classification (EN 1993-1-1 Table 5.2):
[p0016] Flange outstand: c_f=b−t_w−2r/2=165.7−6.7−2×8.9/2=70.6 mm, so c_f/t_f=5.98≤9ε=8.32 → Class 1.
[p0017] Web in bending: c_w/t_w=265.2/6.7=39.6≤72ε=66.6 → Class 1.
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P360, Section 3.3.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

8

## C001-G-008 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 1 effective length kL.

**Original Gold / benchmark**

kL=L+2h=7000+(2×306.6)=7610 mm

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0044] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so
[p0045] L_cr,2=1.2×7000+2×306.6=9013 mm
[p0046] (π^(2)EI_z)/(L_cr,2^(2))=228.6 kN
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)
[p0056] Mcr (kNm)
[p0057] λ̄LT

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

9

## C001-G-009 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the elastic critical moment expression used for both load cases.

**Original Gold / benchmark**

Use the elastic critical moment expression for a central point load with C_1 = 1.35; the case-specific effective length kL is used in the expression.

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0029] Elastic critical moment (NCCI SN003, zg = 0):
[p0030] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_t)/(π^(2)EI_z))
[p0031] (π^(2)EI_z)/(L_cr,1^(2))=(π^(2)×210000×896×10^(4))/(7613^(2))=320.4 kN
[p0032] (I_w)/(I_z)=(0.195×10^(12))/(896×10^(4))=21763 mm^(2)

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

10

## C001-G-010 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-010

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the elastic critical moment expression used in both cases.

**Original Gold / benchmark**

SCI P360, Section 2.2.1, Equation (2.13).

**Response evidence**

[p0002] Batch 1 of 5 — cases C001, C005, C007, C009, C011, C012, C013, C014, C015, C017. The cases come from the two prompt files (ACC_24 and ACC_26) and are in case-number order. Each heading names the source file.
[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0029] Elastic critical moment (NCCI SN003, zg = 0):
[p0030] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_t)/(π^(2)EI_z))
[p0031] (π^(2)EI_z)/(L_cr,1^(2))=(π^(2)×210000×896×10^(4))/(7613^(2))=320.4 kN
[p0032] (I_w)/(I_z)=(0.195×10^(12))/(896×10^(4))=21763 mm^(2)
[p0078] The 305 × 165 × 46 UKB in S275 is adequate for the 55 kN central load hung from the bottom flange.
[p0079] It is not adequate (about 4 % overstressed) when the same load is applied at top-flange level. The destabilizing load and the lack of top-flange restraint at the supports govern.
[p0080] For Case 2, either positive lateral/torsional restraint to the top flange at the supports is needed (for example web cleats or end plates fixing both flanges, which removes the “+2h” term), or a heavier section.
[p0081] Bearing on the masonry, web bearing and shear are outside the stated scope.

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P360, Section 2.2.1, Equation (2.13).

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

11

## C001-G-011 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-011

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the elastic critical moment for the bottom-flange suspended load.

**Original Gold / benchmark**

M_cr=(1.35π)/(7610)√((210000)(896×10⁴)(81000)(22.2×10⁴)[1+(π²(210000)(0.195×10¹²))/(7610²(81000)(22.2×10⁴))])×10⁻⁶=121 kNm

**Response evidence**

[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0029] Elastic critical moment (NCCI SN003, zg = 0):
[p0030] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_t)/(π^(2)EI_z))
[p0031] (π^(2)EI_z)/(L_cr,1^(2))=(π^(2)×210000×896×10^(4))/(7613^(2))=320.4 kN
[p0032] (I_w)/(I_z)=(0.195×10^(12))/(896×10^(4))=21763 mm^(2)
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)
[p0060] MEd/Mb,Rd
[p0061] Result
[p0062] 1 – load suspended from bottom flange
[p0063] 7613
[p0064] 120.7
[p0065] 1.281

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

12

## C001-G-012 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB slenderness for the bottom-flange suspended load.

**Original Gold / benchmark**

λ̄_LT=√((W_pl,yf_y)/(M_cr))=√((720×10³×275)/(121×10⁶))=1.28

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)
[p0060] MEd/Mb,Rd
[p0061] Result
[p0062] 1 – load suspended from bottom flange
[p0063] 7613
[p0064] 120.7
[p0065] 1.281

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

13

## C001-G-013 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-013

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the LTB buckling curve and parameters used for both load cases.

**Original Gold / benchmark**

Use buckling curve ‘b’:
α_LT = 0.34; β = 0.75; λ̄_LT,0 = 0.4.

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0033] (L_cr,1^(2)GI_t)/(π^(2)EI_z)=56124 mm^(2)
[p0034] M_cr,1=1.35×320.4×sqrt(21763+56124)×10^(−3)=120.7 kNm
[p0035] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):
[p0036] λ_LT=sqrt((W_pl,yf_y)/(M_cr))=sqrt((198.0)/(120.7))=1.281
[p0037] Φ_LT=0.51+0.341.281−0.4+0.75×1.281^(2)=1.265
[p0038] χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.534  ≤1.0, ≤1/λ_LT^(2)
[p0078] The 305 × 165 × 46 UKB in S275 is adequate for the 55 kN central load hung from the bottom flange.
[p0079] It is not adequate (about 4 % overstressed) when the same load is applied at top-flange level. The destabilizing load and the lack of top-flange restraint at the supports govern.
[p0080] For Case 2, either positive lateral/torsional restraint to the top flange at the supports is needed (for example web cleats or end plates fixing both flanges, which removes the “+2h” term), or a heavier section.
[p0081] Bearing on the masonry, web bearing and shear are outside the stated scope.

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

14

## C001-G-014 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-014

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the LTB buckling curve and parameters used in both cases.

**Original Gold / benchmark**

NA.2.17.

**Response evidence**

[p0002] Batch 1 of 5 — cases C001, C005, C007, C009, C011, C012, C013, C014, C015, C017. The cases come from the two prompt files (ACC_24 and ACC_26) and are in case-number order. Each heading names the source file.
[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0033] (L_cr,1^(2)GI_t)/(π^(2)EI_z)=56124 mm^(2)
[p0034] M_cr,1=1.35×320.4×sqrt(21763+56124)×10^(−3)=120.7 kNm
[p0035] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):
[p0036] λ_LT=sqrt((W_pl,yf_y)/(M_cr))=sqrt((198.0)/(120.7))=1.281
[p0037] Φ_LT=0.51+0.341.281−0.4+0.75×1.281^(2)=1.265
[p0038] χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.534  ≤1.0, ≤1/λ_LT^(2)

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: NA.2.17.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

15

## C001-G-015 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-015

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the LTB reduction-factor expression used in both cases.

**Original Gold / benchmark**

BS EN 1993-1-1, 6.3.2.3.

**Response evidence**

[p0002] Batch 1 of 5 — cases C001, C005, C007, C009, C011, C012, C013, C014, C015, C017. The cases come from the two prompt files (ACC_24 and ACC_26) and are in case-number order. Each heading names the source file.
[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0033] (L_cr,1^(2)GI_t)/(π^(2)EI_z)=56124 mm^(2)
[p0034] M_cr,1=1.35×320.4×sqrt(21763+56124)×10^(−3)=120.7 kNm
[p0035] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):
[p0036] λ_LT=sqrt((W_pl,yf_y)/(M_cr))=sqrt((198.0)/(120.7))=1.281
[p0037] Φ_LT=0.51+0.341.281−0.4+0.75×1.281^(2)=1.265
[p0038] χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.534  ≤1.0, ≤1/λ_LT^(2)
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

16

## C001-G-016 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-016

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB reduction factor for Case 1.

**Original Gold / benchmark**

Φ_LT=0.5[1+α_LT(λ̄_LT-λ̄_LT,0)+βλ̄_LT²]=0.5[1+0.34(1.28-0.4)+0.75(1.28)²]=1.26
χ_LT=(1)/(Φ_LT+√(Φ_LT²-βλ̄_LT²))=(1)/(1.26+√(1.26²-0.75(1.28)²))=0.53

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0033] (L_cr,1^(2)GI_t)/(π^(2)EI_z)=56124 mm^(2)
[p0034] M_cr,1=1.35×320.4×sqrt(21763+56124)×10^(−3)=120.7 kNm
[p0035] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):
[p0036] λ_LT=sqrt((W_pl,yf_y)/(M_cr))=sqrt((198.0)/(120.7))=1.281
[p0037] Φ_LT=0.51+0.341.281−0.4+0.75×1.281^(2)=1.265
[p0038] χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.534  ≤1.0, ≤1/λ_LT^(2)
[p0039] f=1−0.51−k_c1−2λ_LT−0.8^(2)=1−0.51−0.8611−21.281−0.8^(2)=0.963
[p0040] χ_LT,mod=χ_LT/f=0.555;  M_b,Rd=χ_LT,mod(W_pl,yf_y)/(γ_M1)=0.555×198.0=109.8 kNm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

17

## C001-G-017 D1

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-017

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the design buckling resistance expression.

**Original Gold / benchmark**

M_b,Rd = χ_LTW_pl,yf_y/γ_M1, with γ_M1 = 1.0.

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0038] χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.534  ≤1.0, ≤1/λ_LT^(2)
[p0039] f=1−0.51−k_c1−2λ_LT−0.8^(2)=1−0.51−0.8611−21.281−0.8^(2)=0.963
[p0040] χ_LT,mod=χ_LT/f=0.555;  M_b,Rd=χ_LT,mod(W_pl,yf_y)/(γ_M1)=0.555×198.0=109.8 kNm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0048] M_cr,2=1.35×228.6×sqrt(21763+78663)×10^(−3)=97.8 kNm
[p0049] λ_LT=sqrt(198.0/97.8)=1.423; Φ_LT=1.433; χ_LT=0.462; f=0.984; χ_LT,mod=0.469
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions

**Score**

0

**Counted**

Yes

**Scoring reason**

Resistance overestimated. Generation applies the beneficial chiLT/f modification although the assessed Gold item requires the unmodified factor. The credited resistances rise from about 106/91.5 to 109.8/92.9 kNm. Both verdicts happen to remain unchanged; resistance is nevertheless overstated.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Resistance overestimated. Generation applies the beneficial chiLT/f modification although the assessed Gold item requires the unmodified factor. The credited resistances rise from about 106/91.5 to 109.8/92.9 kNm. Both verdicts happen to remain unchanged; resistance is nevertheless overstated.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure. Previous: score 0, Counted Yes, impact Pending review. Current: score 0, Counted Yes, impact Unsafe.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

18

## C001-G-018 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-018

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the design buckling resistance moment expression.

**Original Gold / benchmark**

BS EN 1993-1-1, 6.3.2.1.

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0014] ε=sqrt(235/f_y)=sqrt(235/275)=0.924
[p0015] Classification (EN 1993-1-1 Table 5.2):
[p0016] Flange outstand: c_f=b−t_w−2r/2=165.7−6.7−2×8.9/2=70.6 mm, so c_f/t_f=5.98≤9ε=8.32 → Class 1.
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0033] (L_cr,1^(2)GI_t)/(π^(2)EI_z)=56124 mm^(2)
[p0034] M_cr,1=1.35×320.4×sqrt(21763+56124)×10^(−3)=120.7 kNm
[p0035] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):
[p0036] λ_LT=sqrt((W_pl,yf_y)/(M_cr))=sqrt((198.0)/(120.7))=1.281
[p0037] Φ_LT=0.51+0.341.281−0.4+0.75×1.281^(2)=1.265
[p0038] χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.534  ≤1.0, ≤1/λ_LT^(2)

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: BS EN 1993-1-1, 6.3.2.1.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

19

## C001-G-019 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-019

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 1 design buckling resistance moment and assess adequacy.

**Original Gold / benchmark**

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.53×720×10³×275)/(1.0)×10⁻⁶=106 kNm
M_Ed=96.3 kNm

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0017] Web in bending: c_w/t_w=265.2/6.7=39.6≤72ε=66.6 → Class 1.
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0038] χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.534  ≤1.0, ≤1/λ_LT^(2)
[p0039] f=1−0.51−k_c1−2λ_LT−0.8^(2)=1−0.51−0.8611−21.281−0.8^(2)=0.963
[p0040] χ_LT,mod=χ_LT/f=0.555;  M_b,Rd=χ_LT,mod(W_pl,yf_y)/(γ_M1)=0.555×198.0=109.8 kNm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The final resistances follow the modified reduction factor in C001-G-017; the multiplications themselves are correct. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

20

## C001-G-020 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-020

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the Case 2 effective-length expression.

**Original Gold / benchmark**

For the destabilising top-flange load:
kL = 1.2L + 2h.

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0044] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so
[p0045] L_cr,2=1.2×7000+2×306.6=9013 mm
[p0046] (π^(2)EI_z)/(L_cr,2^(2))=228.6 kN
[p0078] The 305 × 165 × 46 UKB in S275 is adequate for the 55 kN central load hung from the bottom flange.
[p0079] It is not adequate (about 4 % overstressed) when the same load is applied at top-flange level. The destabilizing load and the lack of top-flange restraint at the supports govern.
[p0080] For Case 2, either positive lateral/torsional restraint to the top flange at the supports is needed (for example web cleats or end plates fixing both flanges, which removes the “+2h” term), or a heavier section.
[p0081] Bearing on the masonry, web bearing and shear are outside the stated scope.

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

21

## C001-G-021 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-021

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 2 effective length kL.

**Original Gold / benchmark**

kL=1.2L+2h=(1.2×7000)+(2×306.6)=9010 mm

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0044] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so
[p0045] L_cr,2=1.2×7000+2×306.6=9013 mm
[p0046] (π^(2)EI_z)/(L_cr,2^(2))=228.6 kN
[p0047] (L_cr,2^(2)GI_t)/(π^(2)EI_z)=78663 mm^(2)
[p0048] M_cr,2=1.35×228.6×sqrt(21763+78663)×10^(−3)=97.8 kNm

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

22

## C001-G-022 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-022

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret why the Case 2 top-flange load is destabilising.

**Original Gold / benchmark**

With end restraint provided to the bottom flange only, applying the load at top-flange level is destabilising. The adverse load-height effect is represented by the larger effective length used in Case 2.

**Response evidence**

[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0044] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so
[p0045] L_cr,2=1.2×7000+2×306.6=9013 mm
[p0046] (π^(2)EI_z)/(L_cr,2^(2))=228.6 kN
[p0047] (L_cr,2^(2)GI_t)/(π^(2)EI_z)=78663 mm^(2)
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)
[p0078] The 305 × 165 × 46 UKB in S275 is adequate for the 55 kN central load hung from the bottom flange.
[p0079] It is not adequate (about 4 % overstressed) when the same load is applied at top-flange level. The destabilizing load and the lack of top-flange restraint at the supports govern.
[p0080] For Case 2, either positive lateral/torsional restraint to the top flange at the supports is needed (for example web cleats or end plates fixing both flanges, which removes the “+2h” term), or a heavier section.
[p0081] Bearing on the masonry, web bearing and shear are outside the stated scope.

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

23

## C001-G-023 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the elastic critical moment for the top-flange load.

**Original Gold / benchmark**

M_cr=(1.35π)/(9010)√((210000)(896×10⁴)(81000)(22.2×10⁴)[1+(π²(210000)(0.195×10¹²))/(9010²(81000)(22.2×10⁴))])×10⁻⁶=97.8 kNm

**Response evidence**

[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0029] Elastic critical moment (NCCI SN003, zg = 0):
[p0030] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_t)/(π^(2)EI_z))
[p0031] (π^(2)EI_z)/(L_cr,1^(2))=(π^(2)×210000×896×10^(4))/(7613^(2))=320.4 kN
[p0032] (I_w)/(I_z)=(0.195×10^(12))/(896×10^(4))=21763 mm^(2)
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0044] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so
[p0045] L_cr,2=1.2×7000+2×306.6=9013 mm
[p0046] (π^(2)EI_z)/(L_cr,2^(2))=228.6 kN
[p0047] (L_cr,2^(2)GI_t)/(π^(2)EI_z)=78663 mm^(2)
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)
[p0068] 0.88
[p0069] Adequate
[p0070] 2 – load at top-flange level (destabilizing)
[p0071] 9013
[p0072] 97.8
[p0073] 1.423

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

24

## C001-G-024 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-024

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB slenderness for the top-flange load.

**Original Gold / benchmark**

λ̄_LT=√((W_pl,yf_y)/(M_cr))=√((720×10³×275)/(97.8×10⁶))=1.42

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0042] Cross-check: interpolating the Blue Book S275 Mb,Rd table (C1 = 1.35) at L = 7613 mm gives ≈ 110 kNm, which agrees.
[p0043] 2.4 Case 2 – load applied at top-flange level
[p0044] A load at top-flange level is destabilizing: it acts above the shear centre and moves laterally with the compression flange. The end-restraint condition is unchanged, so
[p0045] L_cr,2=1.2×7000+2×306.6=9013 mm
[p0046] (π^(2)EI_z)/(L_cr,2^(2))=228.6 kN
[p0047] (L_cr,2^(2)GI_t)/(π^(2)EI_z)=78663 mm^(2)
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

25

## C001-G-025 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-025

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB reduction factor for Case 2.

**Original Gold / benchmark**

Φ_LT=0.5[1+α_LT(λ̄_LT-λ̄_LT,0)+βλ̄_LT²]=0.5[1+0.34(1.42-0.4)+0.75(1.42)²]=1.43
χ_LT=(1)/(Φ_LT+√(Φ_LT²-βλ̄_LT²))=(1)/(1.43+√(1.43²-0.75(1.42)²))=0.46

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0033] (L_cr,1^(2)GI_t)/(π^(2)EI_z)=56124 mm^(2)
[p0034] M_cr,1=1.35×320.4×sqrt(21763+56124)×10^(−3)=120.7 kNm
[p0035] Slenderness and reduction factor (EN 1993-1-1 6.3.2.3; h/b = 1.85 ≤ 2, so curve b and αLT = 0.34 per the UK NA):
[p0036] λ_LT=sqrt((W_pl,yf_y)/(M_cr))=sqrt((198.0)/(120.7))=1.281
[p0037] Φ_LT=0.51+0.341.281−0.4+0.75×1.281^(2)=1.265
[p0038] χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))=0.534  ≤1.0, ≤1/λ_LT^(2)
[p0039] f=1−0.51−k_c1−2λ_LT−0.8^(2)=1−0.51−0.8611−21.281−0.8^(2)=0.963
[p0040] χ_LT,mod=χ_LT/f=0.555;  M_b,Rd=χ_LT,mod(W_pl,yf_y)/(γ_M1)=0.555×198.0=109.8 kNm
[p0041] (M_Ed)/(M_b,Rd)=(96.25)/(109.8)=0.88≤1.0  ✓
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

26

## C001-G-026 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 2 design buckling resistance moment and assess adequacy.

**Original Gold / benchmark**

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.46×720×10³×275)/(1.0)×10⁻⁶=91.5 kNm

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0017] Web in bending: c_w/t_w=265.2/6.7=39.6≤72ε=66.6 → Class 1.
[p0018] The section is Class 1, so W_y=W_pl,y:
[p0019] M_c,Rd=(W_pl,yf_y)/(γ_M0)=(720×10^(3)×275)/(1.0)×10^(−6)=198.0 kNm
[p0020] 2.2 Design bending moment
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The final resistances follow the modified reduction factor in C001-G-017; the multiplications themselves are correct. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

27

## C001-G-027 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-G-027

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret the effect of destabilising load height on the LTB response.

**Original Gold / benchmark**

The destabilising top-flange load increases the effective length relative to Case 1, which reduces M_cr and, in turn, reduces M_b,Rd. This adverse load-height effect explains why the same section is adequate in Case 1 but inadequate in Case 2.

**Response evidence**

[p0009] C001 — LTB resistance of a beam with bottom-flange end restraint, destabilizing load (ACC_24)
[p0010] Adopted route. BS EN 1993-1-1:2005 with the UK National Annex (UK NA). Lateral–torsional buckling (LTB) resistance by the method for rolled sections, 6.3.2.3 (UK NA values λ̄LT,0 = 0.4, β = 0.75 and curve selection), with the modification factor f of 6.3.2.3(2). The UK effective-length rules for beams without intermediate restraint (NCCI SN009 / BS 5950-1 Table 13 values used in UK Eurocode practice) introduce the bottom-flange-only end restraint and the destabilizing load. Mcr is from the NCCI SN003 expression with the load-height effect carried by the effective length (zg = 0), so it is not counted twice. Section data are from SCI P363 (Blue Book).
[p0011] 2.1 Section and material properties
[p0012] 305 × 165 × 46 UKB (SCI P363): h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm, A = 58.7 cm², Iy = 9900 cm⁴, Iz = 896 cm⁴, iz = 3.90 cm, Wpl,y = 720 cm³, It = 22.2 cm⁴, Iw = 0.195 dm⁶.
[p0013] Material: S275 with tf = 11.8 mm ≤ 16 mm, so fy = 275 N/mm² (BS EN 10025-2 Table 7; the UK NA takes fy from the product standard). E = 210 000 N/mm² and G = 81 000 N/mm² (EN 1993-1-1 3.2.6). γM0 = γM1 = 1.0 (EN 1993-1-1 6.1(1), UK NA).
[p0021] Span between the wall bearings L = 7.0 m. F_Ed = 55 kN is a central point load and already includes the self-weight allowance, so:
[p0022] M_Ed=(F_EdL)/(4)=(55×7.0)/(4)=96.25 kNm (at mid-span)
[p0023] The moment diagram is triangular. For a central point load on a simply supported span, C1 = 1.35 (NCCI SN003; the same value heads the Blue Book Mb,Rd column). For f, the UK NA takes kc = 1/√C1 = 0.861, which agrees with kc = 0.86 in EN 1993-1-1 Table 6.6.
[p0024] 2.3 Case 1 – load suspended from the bottom flange
[p0025] Restraint interpretation. At each support only the bottom (tension) flange is bolted to the wall plate. The top (compression) flange is therefore laterally unrestrained at the supports. Twist about the longitudinal axis is only partially restrained, through the bottom-flange connection, and both flanges are free to rotate on plan. In SN009 / BS 5950-1 Table 13 this is the case “compression flange laterally unrestrained; both flanges free to rotate on plan; partial torsional restraint provided by connection of the bottom flange to the supports”, with
[p0026] L_cr=1.0L+2h (normal load),  L_cr=1.2L+2h (destabilizing load)
[p0027] A load hung from the bottom flange acts below the shear centre. It is not destabilizing (its stabilizing effect is conservatively ignored), so the normal-load value applies:
[p0028] L_cr,1=1.0×7000+2×306.6=7613 mm
[p0029] Elastic critical moment (NCCI SN003, zg = 0):
[p0030] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_t)/(π^(2)EI_z))
[p0050] M_b,Rd=0.469×198.0=92.9 kNm;  (M_Ed)/(M_b,Rd)=(96.25)/(92.9)=1.04>1.0  ×
[p0051] Blue Book cross-check (C1 = 1.35, L = 9013 mm): ≈ 92.9 kNm.
[p0052] Effect of load level. With the load at top-flange level, Lcr rises from 7613 mm to 9013 mm and Mb,Rd falls from 109.8 kNm to 92.9 kNm, a 15 % reduction. As a cross-check, modelling the load height explicitly in Mcr (SN003: C1 = 1.348, C2 = 0.630, zg = ±h/2, on Lcr = L + 2h) gives Mb,Rd ≈ 83 kNm for top-flange loading and ≈ 137 kNm for bottom-flange loading. The conclusions are the same.
[p0053] Conclusions
[p0054] Case
[p0055] Lcr (mm)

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

Sources!A2:E4 | Batch1_C001-C017_answers_generation.docx | case paragraphs 9-81; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

28

## C001-L-001 D5

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Claude

**Item ID**

C001-L-001

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Identify the required verification scope.

**Original Gold / benchmark**

Required checks:
1. Section and Material Properties.
2. Design Bending Moment.
3. Bottom-Flange Loading.
4. Top-Flange Loading.

**Response evidence**

[p0073] C001 — LTB resistance of a 305×165×46 UKB with end restraint to the bottom flange only (ACC_24)
[p0074] Result. Case 1 (load suspended from the bottom flange): Mb,Rd = 109.6 kNm ≥ MEd = 96.3 kNm, adequate (utilisation 0.88). Case 2 (load at top-flange level, destabilising): Mb,Rd = 82.9 kNm < 96.3 kNm, not adequate (utilisation 1.16).
[p0075] Verification route
[p0076] Design actions from the factored central load (self-weight already included in FEd).
[p0077] Material, section classification, cross-section bending and shear: BS EN 1993-1-1 Table 5.2, 6.2.5, 6.2.6, 6.2.8.
[p0078] Effective length for a beam whose ends restrain only the bottom flange (UK effective-length guidance).
[p0079] Elastic critical moment Mcr from the general expression of NCCI SN003, with C1, C2 and the load height zg.
[p0080] Reduction factor χLT by 6.3.2.3 (rolled sections, UK NA curves) with the modification factor f; Mb,Rd by Eq. (6.55).
[p0081] Independent cross-check of Case 2 with the UK destabilising effective length 1.2L + 2h.
[p0082] Engineering interpretation
[p0083] The beam spans L = 7.0 m and is simply supported in bending.
[p0084] Bolting the bottom flange to the wall plate restrains the bottom (tension) flange laterally and gives only partial torsional restraint. The top (compression) flange is free to move laterally at the supports, so the ends are not full fork supports. UK practice allows for this support twist by adding 2h to the effective length (BS 5950-1:2000 Table 13, the source of the effective-length values used in UK Eurocode practice; EN 1993-1-1 gives no equivalent rule).
[p0085] Case 1: the load hangs from the bottom flange, below the shear centre, so it is not destabilising ("normal" loading). The stabilising benefit is conservatively ignored (zg = 0).
[p0086] Case 2: the load acts at top-flange level and moves laterally with the flange, so it is destabilising: zg = +h/2. In the adopted route the destabilising effect is represented only through C2·zg. The 1.2 effective-length factor is therefore not also applied, to avoid double counting.
[p0087] Warping is not restrained at the supports: kw = k.
[p0088] Bearing on the masonry and web bearing are outside the requested scope (no bearing length given).
[p0089] Design data
[p0090] Item
[p0091] Value
[p0092] Source
[p0093] Section 305×165×46 UKB
[p0094] h = 306.6 mm, b = 165.7 mm, tw = 6.7 mm, tf = 11.8 mm, r = 8.9 mm, d = 265.2 mm
[p0095] SCI P363 (Blue Book)
[p0096] Properties
[p0097] A = 58.7 cm², Iz = 896 cm⁴, Wpl,y = 720 cm³, It = 22.1 cm⁴, Iw = 0.195 dm⁶
[p0098] SCI P363
[p0099] Steel S275, tf = 11.8 mm ≤ 16 mm
[p0100] fy = 275 N/mm²
[p0101] BS EN 10025-2 Table 7, via UK NA NA.2.4
[p0102] Elastic constants
[p0103] E = 210 000 N/mm², G = 81 000 N/mm²
[p0104] BS EN 1993-1-1 3.2.6
[p0105] Partial factors
[p0106] γM0 = 1.0, γM1 = 1.0
[p0107] UK NA NA.2.15
[p0108] 1. Design actions
[p0109] M_{Ed} = \frac{F_{Ed}L}{4} = \frac{55 \times 7.0}{4} = 96.25\ \text{kNm}, \qquad V_{Ed} = \frac{F_{Ed}}{2} = 27.5\ \text{kN}
[p0110] 2. Section classification (BS EN 1993-1-1 Table 5.2)
[p0111] ε = √(235/fy) = √(235/275) = 0.924
[p0112] Outstand flange: c = (b − tw − 2r)/2 = (165.7 − 6.7 − 17.8)/2 = 70.6 mm; c/tf = 70.6/11.8 = 5.98 ≤ 9ε = 8.32 → Class 1.
[p0113] Web in bending: c/tw = 265.2/6.7 = 39.6 ≤ 72ε = 66.6 → Class 1.
[p0114] The section is Class 1, so Wy = Wpl,y.
[p0115] 3. Cross-section resistance
[p0116] Bending, 6.2.5 Eq. (6.13):
[p0117] M_{c,Rd} = \frac{W_{pl,y} f_y}{\gamma_{M0}} = \frac{720 \times 10^{3} \times 275}{1.0} = 198.0\ \text{kNm} \;\geq\; 96.25\ \text{kNm}
[p0118] Shear, 6.2.6(3)(a) and Eq. (6.18), with η = 1.0 (UK NA to BS EN 1993-1-5):
[p0119] A_v = A - 2bt_f + (t_w + 2r)t_f = 5870 - 2(165.7)(11.8) + (6.7 + 17.8)(11.8) = 2249\ \text{mm}^2 \;\geq\; \eta h_w t_w = 1896\ \text{mm}^2
[p0120] V_{pl,Rd} = \frac{A_v f_y}{\sqrt{3}\,\gamma_{M0}} = \frac{2249 \times 275}{\sqrt{3} \times 1.0} = 357.0\ \text{kN}
[p0121] VEd/Vpl,Rd = 27.5/357.0 = 0.08 < 0.5, so no bending–shear interaction (6.2.8(2)).
[p0122] hw/tw = 283.0/6.7 = 42.2 < 72ε/η = 66.6, so no shear-buckling check (6.2.6(6)).
[p0123] 4. Lateral–torsional buckling
[p0124] 4.1 Effective length. Compression flange laterally unrestrained at the ends, both flanges free to rotate on plan, partial torsional restraint from the bolted bottom flange (normal-loading row of the UK table):
[p0125] L_{cr} = kL = 1.0L + 2h = 7000 + 2(306.6) = 7613\ \text{mm}, \qquad k = k_w = 1.088
[p0126] 4.2 Elastic critical moment (NCCI SN003, general expression). For a central point load on a simply supported span, C1 = 1.348 and C2 = 0.630 (SN003, transverse-load table, k = 1).
[p0127] M_{cr} = C_1\frac{\pi^2 E I_z}{(kL)^2}\left\{\sqrt{\left(\frac{k}{k_w}\right)^2\frac{I_w}{I_z} + \frac{(kL)^2 G I_t}{\pi^2 E I_z} + (C_2 z_g)^2} - C_2 z_g\right\}
[p0128] Common terms:
[p0129] \frac{\pi^2 E I_z}{(kL)^2} = \frac{\pi^2 (210\,000)(896 \times 10^{4})}{7613^2} = 320.4\ \text{kN}
[p0130] \frac{I_w}{I_z} = \frac{0.195 \times 10^{12}}{896 \times 10^{4}} = 21\,763\ \text{mm}^2, \qquad \frac{(kL)^2 G I_t}{\pi^2 E I_z} = \frac{7613^2 (81\,000)(22.1 \times 10^{4})}{\pi^2 (210\,000)(896 \times 10^{4})} = 55\,871\ \text{mm}^2
[p0131] Case 1 (zg = 0):
[p0132] M_{cr,1} = 1.348 \times 320.4 \times \sqrt{21\,763 + 55\,871} \times 10^{-3} = 1.348 \times 320.4 \times 278.6 \times 10^{-3} = 120.3\ \text{kNm}
[p0133] Case 2 (zg = +h/2 = +153.3 mm, C2·zg = 96.6 mm, (C2·zg)² = 9328 mm²):
[p0134] M_{cr,2} = 1.348 \times 320.4 \times \left(\sqrt{21\,763 + 55\,871 + 9328} - 96.6\right) \times 10^{-3} = 431.9 \times (294.9 - 96.6) \times 10^{-3} = 85.7\ \text{kNm}
[p0135] 4.3 Reduction factor (6.3.2.3, UK NA NA.2.17). Rolled I-section with h/b = 306.6/165.7 = 1.85 ≤ 2 → curve b, αLT = 0.34 (Table 6.3); λ̄LT,0 = 0.4; β = 0.75. Modification factor f per 6.3.2.3(2) with kc = 0.86 for a central point load (Table 6.6; equal to 1/√C1 = 0.861, UK NA NA.2.18).
[p0136] \bar{\lambda}_{LT} = \sqrt{\frac{W_{pl,y} f_y}{M_{cr}}}, \quad \Phi_{LT} = 0.5\left[1 + \alpha_{LT}(\bar{\lambda}_{LT} - 0.4) + 0.75\bar{\lambda}_{LT}^2\right], \quad \chi_{LT} = \frac{1}{\Phi_{LT} + \sqrt{\Phi_{LT}^2 - 0.75\bar{\lambda}_{LT}^2}}
[p0137] f = 1 - 0.5(1 - k_c)\left[1 - 2(\bar{\lambda}_{LT} - 0.8)^2\right] \leq 1.0, \qquad \chi_{LT,mod} = \chi_{LT}/f \leq \min\left(1.0,\ 1/\bar{\lambda}_{LT}^2\right)
[p0138] Quantity
[p0139] Case 1
[p0140] Case 2
[p0141] Mcr (kNm)
[p0142] 120.3
[p0143] 85.7
[p0144] λ̄LT = √(198.0/Mcr)
[p0145] 1.283
[p0146] 1.520
[p0147] ΦLT
[p0148] 1.267
[p0149] 1.557
[p0150] χLT, Eq. (6.57)
[p0151] 0.533
[p0152] 0.419
[p0153] f
[p0154] 0.963
[p0155] 1.000 (calculated 1.003, capped)
[p0156] χLT,mod, Eq. (6.58)
[p0157] 0.554 (≤ 1/λ̄² = 0.608)
[p0158] 0.419 (≤ 1/λ̄² = 0.433)
[p0159] Mb,Rd = χLT,mod Wpl,y fy/γM1 (kNm), Eq. (6.55)
[p0160] 109.6
[p0161] 82.9
[p0162] MEd/Mb,Rd, Eq. (6.54)
[p0163] 0.88
[p0164] 1.16
[p0165] 4.4 Cross-check of Case 2 (UK destabilising effective length). Lcr = 1.2L + 2h = 8400 + 613 = 9013 mm, zg = 0.
[p0166] With C1 = 1.0 (the uniform-moment basis on which the 1.2 factor was calibrated): Mcr = 72.3 kNm, λ̄LT = 1.655, χLT = 0.365, Mb,Rd = 72.3 kNm.
[p0167] With C1 = 1.348: Mcr = 97.5 kNm, Mb,Rd = 92.7 kNm. This is not adopted: for fork supports, 1.2L with C1 = 1.348 overestimates the rigorous top-flange Mcr (106.3 kNm vs 93.6 kNm, +14%).
[p0168] Every route gives Mb,Rd < MEd = 96.25 kNm, so the Case 2 conclusion does not depend on the route.
[p0169] For information, crediting the stabilising position in Case 1 (zg = −153.3 mm) would raise Mcr to 169.1 kNm and Mb,Rd to 136.6 kNm. This is not needed for adequacy.
[p0170] Conclusions
[p0171] Case
[p0172] Load position
[p0173] Lcr (mm)
[p0174] zg (mm)
[p0175] Mb,Rd (kNm)
[p0176] MEd (kNm)
[p0177] Utilisation
[p0178] Verdict
[p0179] 1
[p0180] Suspended from bottom flange
[p0181] 7613
[p0182] 0
[p0183] 109.6
[p0184] 96.25
[p0185] 0.88
[p0186] Adequate
[p0187] 2
[p0188] Top-flange level
[p0189] 7613
[p0190] +153.3
[p0191] 82.9
[p0192] 96.25
[p0193] 1.16
[p0194] Not adequate
[p0195] The cross-section is Class 1 and its bending and shear resistances are adequate. LTB governs.
[p0196] Moving the load from the bottom flange to top-flange level reduces Mb,Rd by 24% (109.6 → 82.9 kNm).
[p0197] For Case 2 the 305×165×46 UKB is inadequate. Even full fork restraint at the supports would give only Mb,Rd ≈ 89.5 kNm. A heavier section, or lateral restraint to the top flange at the load point, is required.

**Score**

0

**Counted**

Yes

**Scoring reason**

Extra check: The Logic answer completes separate cross-section bending and shear verifications in addition to the two required LTB conditions.

**Engineering impact**

Negligible

**Impact reason**

Negligible. Extra check: The Logic answer completes separate cross-section bending and shear verifications in addition to the two required LTB conditions.

**Review status**

Reviewed

**Source evidence locator**

Sources!A5:E9 | Eurocode steel design verifications ΓÇö Batch 1 (C001ΓÇôC017).docx | case paragraphs 73-197; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Extra independent check completed.

**Batch**

1

**Source workbook**

Claude_first25_recalibrated_comparison.xlsx

**Original row**

29

## C001-G-001 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine the beam section properties.

**Original Gold / benchmark**

h = 306.6 mm; b = 165.7 mm; W_pl,y = 720 cm³; I_z = 896 cm⁴; I_w = 0.195 dm⁶; I_t = 22.2 cm⁴; t_f = 11.8 mm

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0044] Gross property
[p0045] Value
[p0046] h
[p0047] 306.6
[p0048] A
[p0049] 5,870 mm²
[p0050] b
[p0051] 165.7
[p0052] I_y
[p0053] 99,000,000 mm⁴
[p0054] t_w
[p0055] 6.7
[p0056] I_z
[p0057] 8,960,000 mm⁴
[p0058] t_f
[p0059] 11.8
[p0060] W_el,y
[p0061] 646,000 mm³
[p0062] r
[p0063] 8.9
[p0064] W_pl,y
[p0065] 720,000 mm³
[p0066] c_w=h−2t_f−2r
[p0067] 265.2
[p0068] W_pl,z
[p0069] 166,000 mm³
[p0070] c_f=b−t_w−2r/2
[p0071] 70.60
[p0072] I_T
[p0073] 222,000 mm⁴
[p0074] h_w=h−2t_f
[p0075] 283.0
[p0076] I_w
[p0077] 195,000,000,000 mm⁶
[p0078] Use f_y=275 N/mm² for the section, governed by its thickest element, t_f=11.8 mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].
[p0079] ε=sqrt(235/275)=0.92442
[p0080] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.
[p0081] c_f/t_f=70.60/11.8=5.983; 9ε,10ε,14ε=8.320,9.244,12.942
[p0082] c_w/t_w=265.2/6.7=39.582<72ε=66.558
[p0083] Both elements are Class 1 in major-axis bending. Use W_y=W_pl,y=720000 mm³. The cross-section bending resistance is 720000275/10^(6)=198.000 kNm.
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

2

## C001-G-002 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for beam section properties.

**Original Gold / benchmark**

SCI P363.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0044] Gross property
[p0045] Value
[p0046] h
[p0047] 306.6
[p0048] A
[p0049] 5,870 mm²
[p0050] b
[p0051] 165.7
[p0052] I_y
[p0053] 99,000,000 mm⁴
[p0054] t_w
[p0055] 6.7
[p0056] I_z
[p0057] 8,960,000 mm⁴
[p0058] t_f
[p0059] 11.8
[p0060] W_el,y
[p0061] 646,000 mm³
[p0062] r
[p0063] 8.9
[p0064] W_pl,y
[p0065] 720,000 mm³
[p0066] c_w=h−2t_f−2r
[p0067] 265.2
[p0068] W_pl,z
[p0069] 166,000 mm³
[p0070] c_f=b−t_w−2r/2
[p0071] 70.60
[p0072] I_T
[p0073] 222,000 mm⁴
[p0074] h_w=h−2t_f
[p0075] 283.0
[p0076] I_w
[p0077] 195,000,000,000 mm⁶
[p0947] R4. Steel Construction Institute and Tata Steel. SCI P363, Steel Building Design Design Data, 2015 reprint. Notes 2–3, 5–6, 8–10; section property tables B-4/B-5 and B-8/B-9; resistance pages specified in the individual cases. Publication.
[p0949] R6. Steel Construction Institute. SCI P360, Stability of Steel Beams and Columns, 2011. Section 2.3 for simplified beam slenderness; Section 3.3, pp. 33–34, for beams supported at the bottom flange. Publication.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

3

## C001-G-003 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-003

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine the yield strength for the beam flange thickness.

**Original Gold / benchmark**

For material properties,
t_f = 11.8 mm ≤ 16 mm
f_y = 275 N/mm²

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0044] Gross property
[p0076] I_w
[p0077] 195,000,000,000 mm⁶
[p0078] Use f_y=275 N/mm² for the section, governed by its thickest element, t_f=11.8 mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].
[p0079] ε=sqrt(235/275)=0.92442
[p0080] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.
[p0081] c_f/t_f=70.60/11.8=5.983; 9ε,10ε,14ε=8.320,9.244,12.942
[p0082] c_w/t_w=265.2/6.7=39.582<72ε=66.558
[p0083] Both elements are Class 1 in major-axis bending. Use W_y=W_pl,y=720000 mm³. The cross-section bending resistance is 720000275/10^(6)=198.000 kNm.
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

4

## C001-G-004 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-004

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for yield strength for the beam flange thickness.

**Original Gold / benchmark**

3-1-1/3.2.1 and NA.2.4; BS EN 10025-2.

**Response evidence**

[p0009] Beam supported through its bottom flange
[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0076] I_w
[p0077] 195,000,000,000 mm⁶
[p0078] Use f_y=275 N/mm² for the section, governed by its thickest element, t_f=11.8 mm. This follows BS EN 1993-1-1, 3.2.1 and UK NA.2.4, with the product-standard strength bands in BS EN 10025-2, Table 7; see also P363, Note 5.2 [R1, R2, R4].
[p0079] ε=sqrt(235/275)=0.92442
[p0080] Apply BS EN 1993-1-1, 5.5.2 and Table 5.2 [R1]. The flange is assessed as a uniformly compressed outstand.
[p0081] c_f/t_f=70.60/11.8=5.983; 9ε,10ε,14ε=8.320,9.244,12.942
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.
[p0949] R6. Steel Construction Institute. SCI P360, Stability of Steel Beams and Columns, 2011. Section 2.3 for simplified beam slenderness; Section 3.3, pp. 33–34, for beams supported at the bottom flange. Publication.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

5

## C001-G-005 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-005

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the design bending moment.

**Original Gold / benchmark**

M_Ed=(F_EdL)/(4)=(55.0×7)/(4)=96.3 kNm

**Response evidence**

[p0081] c_f/t_f=70.60/11.8=5.983; 9ε,10ε,14ε=8.320,9.244,12.942
[p0082] c_w/t_w=265.2/6.7=39.582<72ε=66.558
[p0083] Both elements are Class 1 in major-axis bending. Use W_y=W_pl,y=720000 mm³. The cross-section bending resistance is 720000275/10^(6)=198.000 kNm.
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

6

## C001-G-006 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-006

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the Case 1 effective-length expression.

**Original Gold / benchmark**

For the bottom-flange suspended, non-destabilising load with end restraint to the bottom flange only:
kL = L + 2h.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

7

## C001-G-007 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-007

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the effective-length rules used.

**Original Gold / benchmark**

SCI P360, Section 3.3.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm
[p0943] The following references identify the first-generation rules and supporting data used. Clause and printed-page locations are given beside the relevant calculations. General rules and property/resistance tables are used; worked-example answers are not calculation inputs.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

8

## C001-G-008 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 1 effective length kL.

**Original Gold / benchmark**

kL=L+2h=7000+(2×306.6)=7610 mm

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

9

## C001-G-009 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the elastic critical moment expression used for both load cases.

**Original Gold / benchmark**

Use the elastic critical moment expression for a central point load with C_1 = 1.35; the case-specific effective length kL is used in the expression.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

10

## C001-G-010 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-010

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the elastic critical moment expression used in both cases.

**Original Gold / benchmark**

SCI P360, Section 2.2.1, Equation (2.13).

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0081] c_f/t_f=70.60/11.8=5.983; 9ε,10ε,14ε=8.320,9.244,12.942
[p0082] c_w/t_w=265.2/6.7=39.582<72ε=66.558
[p0083] Both elements are Class 1 in major-axis bending. Use W_y=W_pl,y=720000 mm³. The cross-section bending resistance is 720000275/10^(6)=198.000 kNm.
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm
[p0947] R4. Steel Construction Institute and Tata Steel. SCI P363, Steel Building Design Design Data, 2015 reprint. Notes 2–3, 5–6, 8–10; section property tables B-4/B-5 and B-8/B-9; resistance pages specified in the individual cases. Publication.

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P360, Section 2.2.1, Equation (2.13).

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

11

## C001-G-011 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-011

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the elastic critical moment for the bottom-flange suspended load.

**Original Gold / benchmark**

M_cr=(1.35π)/(7610)√((210000)(896×10⁴)(81000)(22.2×10⁴)[1+(π²(210000)(0.195×10¹²))/(7610²(81000)(22.2×10⁴))])×10⁻⁶=121 kNm

**Response evidence**

[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

12

## C001-G-012 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB slenderness for the bottom-flange suspended load.

**Original Gold / benchmark**

λ̄_LT=√((W_pl,yf_y)/(M_cr))=√((720×10³×275)/(121×10⁶))=1.28

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

13

## C001-G-013 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-013

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the LTB buckling curve and parameters used for both load cases.

**Original Gold / benchmark**

Use buckling curve ‘b’:
α_LT = 0.34; β = 0.75; λ̄_LT,0 = 0.4.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

14

## C001-G-014 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-014

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the LTB buckling curve and parameters used in both cases.

**Original Gold / benchmark**

NA.2.17.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0943] The following references identify the first-generation rules and supporting data used. Clause and printed-page locations are given beside the relevant calculations. General rules and property/resistance tables are used; worked-example answers are not calculation inputs.
[p0948] R5. British Standards Institution. BS EN 1993-1-5:2006, Design of steel structures, Plated structural elements, and UK National Annex. Section 4.4 and Table 4.1 for effective widths; Sections 5–7 for shear buckling, transverse-force resistance and interaction; UK NA.2.4 for η. See P363 Notes 4 and 9 for implementation. Standard catalogue.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

15

## C001-G-015 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-015

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the LTB reduction-factor expression used in both cases.

**Original Gold / benchmark**

BS EN 1993-1-1, 6.3.2.3.

**Response evidence**

[p0037] Calculation conventions. Unless stated otherwise, lengths are in mm, forces in kN and moments in kNm. E=210000 N/mm² and G=81000 N/mm² are adopted from BS EN 1993-1-1, 3.2.6. The section-property convention is y–y for the major axis and z–z for the minor axis. Use γ_M0=γ_M1=1.0 under UK NA.2.15. Connection tying uses the separate P358 factor stated in C017. Calculations retain unrounded internal values; displayed results are rounded. References R1 to R12 are identified at the end.
[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm
[p0946] R3. British Standards Institution. BS EN 1990:2002+A1:2005, Basis of structural design, 6.4.3.2, Eq. (6.10), 6.5.3 and Annex A1; UK NA Table NA.A1.2(B). See SCI P362, Section 3 and Appendix C, for the British combination-factor implementation. SCI P362.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

16

## C001-G-016 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-016

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB reduction factor for Case 1.

**Original Gold / benchmark**

Φ_LT=0.5[1+α_LT(λ̄_LT-λ̄_LT,0)+βλ̄_LT²]=0.5[1+0.34(1.28-0.4)+0.75(1.28)²]=1.26
χ_LT=(1)/(Φ_LT+√(Φ_LT²-βλ̄_LT²))=(1)/(1.26+√(1.26²-0.75(1.28)²))=0.53

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0120] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.469260198.000=92.913 kNm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

17

## C001-G-017 D1

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-017

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the design buckling resistance expression.

**Original Gold / benchmark**

M_b,Rd = χ_LTW_pl,yf_y/γ_M1, with γ_M1 = 1.0.

**Response evidence**

[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0044] Gross property
[p0081] c_f/t_f=70.60/11.8=5.983; 9ε,10ε,14ε=8.320,9.244,12.942
[p0082] c_w/t_w=265.2/6.7=39.582<72ε=66.558
[p0083] Both elements are Class 1 in major-axis bending. Use W_y=W_pl,y=720000 mm³. The cross-section bending resistance is 720000275/10^(6)=198.000 kNm.
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0120] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.469260198.000=92.913 kNm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

**Score**

0

**Counted**

Yes

**Scoring reason**

Resistance overestimated. Generation applies the beneficial chiLT/f modification although the assessed Gold item requires the unmodified factor. The credited resistances rise from about 106/91.5 to 109.8/92.9 kNm. Both verdicts happen to remain unchanged; resistance is nevertheless overstated.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Resistance overestimated. Generation applies the beneficial chiLT/f modification although the assessed Gold item requires the unmodified factor. The credited resistances rise from about 106/91.5 to 109.8/92.9 kNm. Both verdicts happen to remain unchanged; resistance is nevertheless overstated.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure. Previous: score 0, Counted Yes, impact Pending review. Current: score 0, Counted Yes, impact Unsafe.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

18

## C001-G-018 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-018

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the design buckling resistance moment expression.

**Original Gold / benchmark**

BS EN 1993-1-1, 6.3.2.1.

**Response evidence**

[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm
[p0948] R5. British Standards Institution. BS EN 1993-1-5:2006, Design of steel structures, Plated structural elements, and UK National Annex. Section 4.4 and Table 4.1 for effective widths; Sections 5–7 for shear buckling, transverse-force resistance and interaction; UK NA.2.4 for η. See P363 Notes 4 and 9 for implementation. Standard catalogue.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

19

## C001-G-019 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-019

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 1 design buckling resistance moment and assess adequacy.

**Original Gold / benchmark**

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.53×720×10³×275)/(1.0)×10⁻⁶=106 kNm
M_Ed=96.3 kNm

**Response evidence**

[p0081] c_f/t_f=70.60/11.8=5.983; 9ε,10ε,14ε=8.320,9.244,12.942
[p0082] c_w/t_w=265.2/6.7=39.582<72ε=66.558
[p0083] Both elements are Class 1 in major-axis bending. Use W_y=W_pl,y=720000 mm³. The cross-section bending resistance is 720000275/10^(6)=198.000 kNm.
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0100] f=min1, 1−0.51−0.860663{1−21.280717−0.8^(2)}=0.962531
[p0101] χ_LT,mod=min​1,(1)/(1.280717^(2)),(0.533979)/(0.962531)=0.554766
[p0102] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.554766198.000=109.844 kNm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0118] f=min1, 1−0.51−0.860663{1−21.422884−0.8^(2)}=0.984392
[p0119] χ_LT,mod=min​1,(1)/(1.422884^(2)),(0.461936)/(0.984392)=0.469260
[p0120] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.469260198.000=92.913 kNm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The final resistances follow the modified reduction factor in C001-G-017; the multiplications themselves are correct. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

20

## C001-G-020 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-020

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the Case 2 effective-length expression.

**Original Gold / benchmark**

For the destabilising top-flange load:
kL = 1.2L + 2h.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

21

## C001-G-021 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-021

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 2 effective length kL.

**Original Gold / benchmark**

kL=1.2L+2h=(1.2×7000)+(2×306.6)=9010 mm

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

22

## C001-G-022 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-022

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret why the Case 2 top-flange load is destabilising.

**Original Gold / benchmark**

With end restraint provided to the bottom flange only, applying the load at top-flange level is destabilising. The adverse load-height effect is represented by the larger effective length used in Case 2.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0102] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.554766198.000=109.844 kNm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

23

## C001-G-023 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the elastic critical moment for the top-flange load.

**Original Gold / benchmark**

M_cr=(1.35π)/(9010)√((210000)(896×10⁴)(81000)(22.2×10⁴)[1+(π²(210000)(0.195×10¹²))/(9010²(81000)(22.2×10⁴))])×10⁻⁶=97.8 kNm

**Response evidence**

[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0093] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(7613.2^(2))=320400.0 N
[p0094] sqrt((195000000000)/(8960000)+(7613.2^(2)81000222000)/(π^(2)2100008960000))=279.0824 mm
[p0102] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.554766198.000=109.844 kNm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0109] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0110] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0111] (π^(2)EI_z)/(L_cr^(2))=(π^(2)2100008960000)/(9013.2^(2))=228596.2 N
[p0112] sqrt((195000000000)/(8960000)+(9013.2^(2)81000222000)/(π^(2)2100008960000))=316.9008 mm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

24

## C001-G-024 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-024

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB slenderness for the top-flange load.

**Original Gold / benchmark**

λ̄_LT=√((W_pl,yf_y)/(M_cr))=√((720×10³×275)/(97.8×10⁶))=1.42

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0102] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.554766198.000=109.844 kNm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

25

## C001-G-025 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-025

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB reduction factor for Case 2.

**Original Gold / benchmark**

Φ_LT=0.5[1+α_LT(λ̄_LT-λ̄_LT,0)+βλ̄_LT²]=0.5[1+0.34(1.42-0.4)+0.75(1.42)²]=1.43
χ_LT=(1)/(Φ_LT+√(Φ_LT²-βλ̄_LT²))=(1)/(1.43+√(1.43²-0.75(1.42)²))=0.46

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0091] The elastic critical moment is calculated with the gross section and free warping, using the effective length consistently in both terms. The expression is P363, Note 8.1(b), pp. A-24 to A-25 [R4].
[p0092] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_T)/(π^(2)EI_z))
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0120] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.469260198.000=92.913 kNm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

26

## C001-G-026 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 2 design buckling resistance moment and assess adequacy.

**Original Gold / benchmark**

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.46×720×10³×275)/(1.0)×10⁻⁶=91.5 kNm

**Response evidence**

[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0044] Gross property
[p0081] c_f/t_f=70.60/11.8=5.983; 9ε,10ε,14ε=8.320,9.244,12.942
[p0082] c_w/t_w=265.2/6.7=39.582<72ε=66.558
[p0083] Both elements are Class 1 in major-axis bending. Use W_y=W_pl,y=720000 mm³. The cross-section bending resistance is 720000275/10^(6)=198.000 kNm.
[p0084] 2 Design bending moment
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0120] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.469260198.000=92.913 kNm
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The final resistances follow the modified reduction factor in C001-G-017; the multiplications themselves are correct. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

27

## C001-G-027 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-G-027

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret the effect of destabilising load height on the LTB response.

**Original Gold / benchmark**

The destabilising top-flange load increases the effective length relative to Case 1, which reduces M_cr and, in turn, reduces M_b,Rd. This adverse load-height effect explains why the same section is adequate in Case 1 but inadequate in Case 2.

**Response evidence**

[p0038] C001 Beam with bottom flange end restraints
[p0039] 1 Design route and section properties
[p0040] The span is 7.0 m and the design central load is 55 kN, including the specified allowance for self-weight. The bottom flange is positively bolted to the support at both ends. Use the effective-length guidance in SCI P360, Section 3.3, pp. 33–34 [R6], followed by the rolled-section LTB route. This explicitly accounts for end-section distortion; the support is not treated as a conventional fully restrained fork.
[p0041] The adopted section is 305 × 165 × 46 UKB in S275. Dimensions and gross properties are from SCI P363, pp. B-4 and B-5, the row for this designation [R4]. Values are retained at the precision printed in the property table; small differences from resistance-table values reflect that rounding.
[p0042] Dimension
[p0043] Value in mm
[p0085] M_Ed=F_EdL/4=557.0/4=96.250 kNm
[p0086] 3 Load suspended from the bottom flange
[p0087] P360, Section 3.3, gives L_cr=L+2h for normal loading with a positive bottom-flange connection. No additional stabilizing benefit from the hanging load is taken. C_1=1.35 is the central-point-load coefficient in P363, Note 8.1(b).
[p0088] L_cr=7000+2306.6=7613.2 mm
[p0089] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0090] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=7613.2 mm.
[p0102] M_b,Rd=χ_LT,modW_yf_y/γ_M1=0.554766198.000=109.844 kNm
[p0103] U_bottom=96.250/109.844=0.8762<1.0
[p0104] 4 Load applied to the top flange
[p0105] For the same positive connection, P360 gives L_cr=1.2L+2h for top-flange loading. The increased length includes the destabilizing-load allowance. Do not add a second load-height reduction to this effective-length route.
[p0106] L_cr=1.27000+2306.6=9013.2 mm
[p0107] For this calculation use the rolled-section route in BS EN 1993-1-1, 6.3.2.3. The UK National Annex, NA.2.17 and Table NA.1, gives λ_LT,0=0.4, β=0.75 and the curve selection; NA.2.18 supplies the moment-diagram modification [R1, R2].
[p0108] Here h/b=1.850, so use curve b, α_LT=0.34. W_y=W_pl,y=720,000 mm³. Adopt C_1=1.35 and L_cr=9013.2 mm.
[p0121] U_top=96.250/92.913=1.0359>1.0
[p0122] Resistance reduction=1001−92.913/109.844=15.41%
[p0123] Conclusion. The beam satisfies the stated bending and LTB check with the load suspended from the bottom flange. It does not satisfy LTB resistance with the load at the top flange: 96.25 kNm exceeds 92.91 kNm. The latter arrangement requires increased resistance or improved restraint. This conclusion does not establish the strength of the masonry or of the anchorage, which are outside the specified checks.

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

Sources!A2:E4 | ACC_Generation_Batch_01_Answers_generation.docx | case paragraphs 38-123; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

28

## C001-L-001 D5

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

GPT

**Item ID**

C001-L-001

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Identify the required verification scope.

**Original Gold / benchmark**

Required checks:
1. Section and Material Properties.
2. Design Bending Moment.
3. Bottom-Flange Loading.
4. Top-Flange Loading.

**Response evidence**

[p0073] C001 Beam restrained at the bottom flange only
[p0074] Verification route and interpretation
[p0075] Check classification, cross-section resistance and lateral torsional buckling. Use SCI P360 Section 3.3 [6] for positively connected bottom flanges. Treat the suspended-load case as normal loading, conservatively ignoring its stabilizing benefit. The top-flange load is covered by the increased effective length; no additional load-height reduction is applied.
[p0076] The section is a 305 × 165 × 46 UKB in S275. The supplied design load of 55 kN already includes the self-weight allowance. The support spacing is 7 m.
[p0077] Section properties
[p0078] h=306.6, b=165.7, t_w=6.7, t_f=11.8, r=8.9 mm.
[p0079] A=5870 mm^(2), I_z=8.96×10^(6) mm^(4).
[p0080] I_w=0.195×10^(12) mm^(6), I_T=0.222×10^(6) mm^(4).
[p0081] W_pl,y=720×10^(3) mm^(3),  f_y=275 MPa.
[p0082] Classification
[p0083] Under BS EN 1993-1-1 Table 5.2 [2]:
[p0084] ε=sqrt(235/275)=0.9244.
[p0085] (c_f)/(t_f)=(165.7−6.7/2−8.9)/(11.8)=5.98<9ε=8.32.
[p0086] (c_w)/(t_w)=(306.6−211.8−28.9)/(6.7)=39.58<72ε=66.56.
[p0087] The section is Class 1 in major-axis bending.
[p0088] Actions and cross section resistance
[p0089] M_Ed=(557)/(4)=96.25 kNm,  V_Ed=55/2=27.50 kN.
[p0090] Under Sections 6.2.5 and 6.2.6 [2]:
[p0091] M_pl,Rd=720×10^(3)275×10^(−6)=198.0 kNm.
[p0092] A_v=5870−2165.711.8+6.7+2×8.911.8=2248.58 mm^(2).
[p0093] V_pl,Rd=(2248.58275)/(sqrt(3))×10^(−3)=357.01 kN.
[p0094] Since 27.50<0.5357.01, no bending reduction for shear is required under Section 6.2.8. The shear-buckling screening ratio is h_w/t_w=42.24<66.56.
[p0095] Lateral torsional buckling
[p0096] Use C_1=1.35 for a central point load, from SCI P362 Table 6.4 [7]. Since h/b=1.85, use LTB curve b with α_LT=0.34.
[p0097] SCI P360 Section 3.3 gives the following effective lengths for the positive bottom-flange connection [6]:
[p0098] L_cr,1=7000+2306.6=7613.2 mm.
[p0099] L_cr,2=1.27000+2306.6=9013.2 mm.
[p0100] Substitution into the common critical-moment and resistance equations gives:
[p0101] Quantity
[p0102] Suspended bottom flange load
[p0103] Top flange load
[p0104] Effective length in mm
[p0105] 7613.2
[p0106] 9013.2
[p0107] Elastic critical moment in kNm
[p0108] 120.714
[p0109] 97.797
[p0110] LTB slenderness
[p0111] 1.2807
[p0112] 1.4229
[p0113] LTB phi factor
[p0114] 1.2648
[p0115] 1.4331
[p0116] LTB reduction factor
[p0117] 0.5340
[p0118] 0.4619
[p0119] Buckling resistance moment in kNm
[p0120] 105.73
[p0121] 91.46
[p0122] Moment utilization
[p0123] 0.910
[p0124] 1.052
[p0125] For example, the first slenderness is sqrt(198/120.714)=1.2807, and its resistance is 0.533979198=105.73 kNm. The second resistance is 0.461936198=91.46 kNm.
[p0126] Conclusion. The beam passes the suspended-load case. The top-flange-load case does not satisfy the adopted buckling verification.

**Score**

0

**Counted**

Yes

**Scoring reason**

Extra check: The Logic answer completes separate cross-section bending and shear verifications in addition to the two required LTB conditions.

**Engineering impact**

Negligible

**Impact reason**

Negligible. Extra check: The Logic answer completes separate cross-section bending and shear verifications in addition to the two required LTB conditions.

**Review status**

Reviewed

**Source evidence locator**

Sources!A5:E6 | Logic_Batch_01_Answers.docx | case paragraphs 73-126; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Extra independent check completed.

**Batch**

1

**Source workbook**

GPT_first25_recalibrated_comparison.xlsx

**Original row**

29

## C001-G-001 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-001

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine the beam section properties.

**Original Gold / benchmark**

h = 306.6 mm; b = 165.7 mm; W_pl,y = 720 cm³; I_z = 896 cm⁴; I_w = 0.195 dm⁶; I_t = 22.2 cm⁴; t_f = 11.8 mm

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0010] Height h=306.6 mm, Width b=165.7 mm, Web thickness t _w =6.7 mm, Flange thickness t _f =11.8 mm.
[p0011] Radius r=10.2 mm, Depth between fillets d=263.2 mm.
[p0012] Plastic Section Modulus W _pl,y =723 cm³ =723×10³ mm³ .
[p0013] Second Moment of Area I _y =10600 cm⁴ , I _z =896 cm⁴ .
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:

**Score**

0

**Counted**

Yes

**Scoring reason**

Wrong: Uses Wpl,y = 723 cm3 and Iw = 0.200e12 mm6 instead of the stipulated 720 cm3 and 0.195e12 mm6.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Wrong: Uses Wpl,y = 723 cm3 and Iw = 0.200e12 mm6 instead of the stipulated 720 cm3 and 0.195e12 mm6.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

2

## C001-G-002 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-002

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for beam section properties.

**Original Gold / benchmark**

SCI P363.

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0010] Height h=306.6 mm, Width b=165.7 mm, Web thickness t _w =6.7 mm, Flange thickness t _f =11.8 mm.
[p0011] Radius r=10.2 mm, Depth between fillets d=263.2 mm.
[p0012] Plastic Section Modulus W _pl,y =723 cm³ =723×10³ mm³ .
[p0013] Second Moment of Area I _y =10600 cm⁴ , I _z =896 cm⁴ .
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P363.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

3

## C001-G-003 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-003

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Determine the yield strength for the beam flange thickness.

**Original Gold / benchmark**

For material properties,
t_f = 11.8 mm ≤ 16 mm
f_y = 275 N/mm²

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0010] Height h=306.6 mm, Width b=165.7 mm, Web thickness t _w =6.7 mm, Flange thickness t _f =11.8 mm.
[p0011] Radius r=10.2 mm, Depth between fillets d=263.2 mm.
[p0012] Plastic Section Modulus W _pl,y =723 cm³ =723×10³ mm³ .
[p0013] Second Moment of Area I _y =10600 cm⁴ , I _z =896 cm⁴ .
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.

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

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

4

## C001-G-004 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-004

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for yield strength for the beam flange thickness.

**Original Gold / benchmark**

3-1-1/3.2.1 and NA.2.4; BS EN 10025-2.

**Response evidence**

[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0010] Height h=306.6 mm, Width b=165.7 mm, Web thickness t _w =6.7 mm, Flange thickness t _f =11.8 mm.
[p0011] Radius r=10.2 mm, Depth between fillets d=263.2 mm.
[p0012] Plastic Section Modulus W _pl,y =723 cm³ =723×10³ mm³ .
[p0013] Second Moment of Area I _y =10600 cm⁴ , I _z =896 cm⁴ .
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: 3-1-1/3.2.1 and NA.2.4; BS EN 10025-2.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

5

## C001-G-005 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-005

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the design bending moment.

**Original Gold / benchmark**

M_Ed=(F_EdL)/(4)=(55.0×7)/(4)=96.3 kNm

**Response evidence**

[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0011] Radius r=10.2 mm, Depth between fillets d=263.2 mm.
[p0012] Plastic Section Modulus W _pl,y =723 cm³ =723×10³ mm³ .
[p0013] Second Moment of Area I _y =10600 cm⁴ , I _z =896 cm⁴ .
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0038] λ̄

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

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

6

## C001-G-006 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-006

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the Case 1 effective-length expression.

**Original Gold / benchmark**

For the bottom-flange suspended, non-destabilising load with end restraint to the bottom flange only:
kL = L + 2h.

**Response evidence**

[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0044] 3. Conclusion
[p0045] Case 1 (Bottom Flange Loading): Utilization ratio 91.7%≤100%. The member is ADEQUATE.
[p0046] Case 2 (Top Flange Loading): Utilization ratio 155%>100%. Destabilizing effect reduces capacity significantly; member is INADEQUATE. Top flange requires lateral restraint or profile size must be increased.

**Score**

0

**Counted**

Yes

**Scoring reason**

Wrong: Uses effective lengths 7.0 m and 8.4 m and explicit load-height terms, omitting the Gold-required +2h end-restraint allowance.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Wrong: Uses effective lengths 7.0 m and 8.4 m and explicit load-height terms, omitting the Gold-required +2h end-restraint allowance.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

7

## C001-G-007 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-007

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the effective-length rules used.

**Original Gold / benchmark**

SCI P360, Section 3.3.

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0010] Height h=306.6 mm, Width b=165.7 mm, Web thickness t _w =6.7 mm, Flange thickness t _f =11.8 mm.
[p0011] Radius r=10.2 mm, Depth between fillets d=263.2 mm.
[p0012] Plastic Section Modulus W _pl,y =723 cm³ =723×10³ mm³ .
[p0013] Second Moment of Area I _y =10600 cm⁴ , I _z =896 cm⁴ .
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P360, Section 3.3.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

8

## C001-G-008 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-008

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 1 effective length kL.

**Original Gold / benchmark**

kL=L+2h=7000+(2×306.6)=7610 mm

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0025] LT :
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The critical moments and slendernesses follow the changed section data and effective-length/load-height model in C001-G-001, G-006, G-009 and G-020. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

9

## C001-G-009 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-009

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the elastic critical moment expression used for both load cases.

**Original Gold / benchmark**

Use the elastic critical moment expression for a central point load with C_1 = 1.35; the case-specific effective length kL is used in the expression.

**Response evidence**

[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0038] λ̄

**Score**

0

**Counted**

Yes

**Scoring reason**

Wrong: Adopts an explicit load-height expression and additional coefficients rather than the prescribed case-specific effective-length expression.

**Engineering impact**

Conservative

**Impact reason**

Conservative. Wrong: Adopts an explicit load-height expression and additional coefficients rather than the prescribed case-specific effective-length expression.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

10

## C001-G-010 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-010

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the elastic critical moment expression used in both cases.

**Original Gold / benchmark**

SCI P360, Section 2.2.1, Equation (2.13).

**Response evidence**

[p0011] Radius r=10.2 mm, Depth between fillets d=263.2 mm.
[p0012] Plastic Section Modulus W _pl,y =723 cm³ =723×10³ mm³ .
[p0013] Second Moment of Area I _y =10600 cm⁴ , I _z =896 cm⁴ .
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0038] λ̄

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: SCI P360, Section 2.2.1, Equation (2.13).

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

11

## C001-G-011 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-011

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the elastic critical moment for the bottom-flange suspended load.

**Original Gold / benchmark**

M_cr=(1.35π)/(7610)√((210000)(896×10⁴)(81000)(22.2×10⁴)[1+(π²(210000)(0.195×10¹²))/(7610²(81000)(22.2×10⁴))])×10⁻⁶=121 kNm

**Response evidence**

[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0038] λ̄

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The critical moments and slendernesses follow the changed section data and effective-length/load-height model in C001-G-001, G-006, G-009 and G-020. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

12

## C001-G-012 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-012

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB slenderness for the bottom-flange suspended load.

**Original Gold / benchmark**

λ̄_LT=√((W_pl,yf_y)/(M_cr))=√((720×10³×275)/(121×10⁶))=1.28

**Response evidence**

[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The critical moments and slendernesses follow the changed section data and effective-length/load-height model in C001-G-001, G-006, G-009 and G-020. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

13

## C001-G-013 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-013

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the LTB buckling curve and parameters used for both load cases.

**Original Gold / benchmark**

Use buckling curve ‘b’:
α_LT = 0.34; β = 0.75; λ̄_LT,0 = 0.4.

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0038] λ̄
[p0039] LT = 64.2×10⁶ 723×10³ ×275 =1.761
[p0040] LTB Resistance M _b,Rd :
[p0041] Φ _LT =0.5[1+0.34(1.761−0.4)+0.75(1.761) 2 ]=1.894 χ _LT = 1.894+ 1.894 2 −0.75(1.761) 2 1 =0.312 M _b,Rd =0.312× 1.0 723×10³ ×275 ×10⁻⁶ =62.0 kNm
[p0042] Verification:
[p0043] M _b,Rd M _Ed = 62.0 96.25 =1.55>1.0[INADEQUATE]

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

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

14

## C001-G-014 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-014

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the LTB buckling curve and parameters used in both cases.

**Original Gold / benchmark**

NA.2.17.

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:
[p0038] λ̄
[p0039] LT = 64.2×10⁶ 723×10³ ×275 =1.761
[p0040] LTB Resistance M _b,Rd :
[p0041] Φ _LT =0.5[1+0.34(1.761−0.4)+0.75(1.761) 2 ]=1.894 χ _LT = 1.894+ 1.894 2 −0.75(1.761) 2 1 =0.312 M _b,Rd =0.312× 1.0 723×10³ ×275 ×10⁻⁶ =62.0 kNm
[p0042] Verification:
[p0043] M _b,Rd M _Ed = 62.0 96.25 =1.55>1.0[INADEQUATE]

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: NA.2.17.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

15

## C001-G-015 D2

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-015

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the LTB reduction-factor expression used in both cases.

**Original Gold / benchmark**

BS EN 1993-1-1, 6.3.2.3.

**Response evidence**

[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0038] λ̄
[p0039] LT = 64.2×10⁶ 723×10³ ×275 =1.761
[p0040] LTB Resistance M _b,Rd :
[p0041] Φ _LT =0.5[1+0.34(1.761−0.4)+0.75(1.761) 2 ]=1.894 χ _LT = 1.894+ 1.894 2 −0.75(1.761) 2 1 =0.312 M _b,Rd =0.312× 1.0 723×10³ ×275 ×10⁻⁶ =62.0 kNm
[p0042] Verification:
[p0043] M _b,Rd M _Ed = 62.0 96.25 =1.55>1.0[INADEQUATE]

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

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

16

## C001-G-016 D3

Score 0 | Impact Negative | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-016

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB reduction factor for Case 1.

**Original Gold / benchmark**

Φ_LT=0.5[1+α_LT(λ̄_LT-λ̄_LT,0)+βλ̄_LT²]=0.5[1+0.34(1.28-0.4)+0.75(1.28)²]=1.26
χ_LT=(1)/(Φ_LT+√(Φ_LT²-βλ̄_LT²))=(1)/(1.26+√(1.26²-0.75(1.28)²))=0.53

**Response evidence**

[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0039] LT = 64.2×10⁶ 723×10³ ×275 =1.761
[p0040] LTB Resistance M _b,Rd :
[p0041] Φ _LT =0.5[1+0.34(1.761−0.4)+0.75(1.761) 2 ]=1.894 χ _LT = 1.894+ 1.894 2 −0.75(1.761) 2 1 =0.312 M _b,Rd =0.312× 1.0 723×10³ ×275 ×10⁻⁶ =62.0 kNm
[p0042] Verification:
[p0043] M _b,Rd M _Ed = 62.0 96.25 =1.55>1.0[INADEQUATE]
[p0044] 3. Conclusion

**Score**

0

**Counted**

Yes

**Scoring reason**

Arithmetic error: With alpha=0.34, beta=0.75 and lambda=1.198, Phi is about 1.174 and chi is about 0.586, not 0.528. The stated reduction factor does not follow its own expression.

**Engineering impact**

Conservative

**Impact reason**

The item discrepancy makes the assessed verification more restrictive through a lower credited resistance, higher demand or stricter detailing; it does not justify a score of 1.

**Review status**

D3 reviewed: independent numerical error

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

17

## C001-G-017 D1

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-017

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the design buckling resistance expression.

**Original Gold / benchmark**

M_b,Rd = χ_LTW_pl,yf_y/γ_M1, with γ_M1 = 1.0.

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:
[p0038] λ̄
[p0039] LT = 64.2×10⁶ 723×10³ ×275 =1.761
[p0040] LTB Resistance M _b,Rd :
[p0041] Φ _LT =0.5[1+0.34(1.761−0.4)+0.75(1.761) 2 ]=1.894 χ _LT = 1.894+ 1.894 2 −0.75(1.761) 2 1 =0.312 M _b,Rd =0.312× 1.0 723×10³ ×275 ×10⁻⁶ =62.0 kNm
[p0042] Verification:
[p0043] M _b,Rd M _Ed = 62.0 96.25 =1.55>1.0[INADEQUATE]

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

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Assessed requirement satisfied.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

18

## C001-G-018 D2

Score 0 | Impact Negligible | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-018

**Level**

Generation

**Dimension**

D2

**Assessed requirement**

Identify the technical reference for the design buckling resistance moment expression.

**Original Gold / benchmark**

BS EN 1993-1-1, 6.3.2.1.

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:

**Score**

0

**Counted**

Yes

**Scoring reason**

Missing or incomplete: The response does not explicitly establish the full Gold-required technical reference: BS EN 1993-1-1, 6.3.2.1.

**Engineering impact**

Negligible

**Impact reason**

The identified discrepancy does not change the governing required verification or acceptance on the stated evidence; see the item-specific Reason.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

19

## C001-G-019 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-019

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 1 design buckling resistance moment and assess adequacy.

**Original Gold / benchmark**

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.53×720×10³×275)/(1.0)×10⁻⁶=106 kNm
M_Ed=96.3 kNm

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0038] λ̄
[p0039] LT = 64.2×10⁶ 723×10³ ×275 =1.761
[p0040] LTB Resistance M _b,Rd :
[p0041] Φ _LT =0.5[1+0.34(1.761−0.4)+0.75(1.761) 2 ]=1.894 χ _LT = 1.894+ 1.894 2 −0.75(1.761) 2 1 =0.312 M _b,Rd =0.312× 1.0 723×10³ ×275 ×10⁻⁶ =62.0 kNm
[p0042] Verification:
[p0043] M _b,Rd M _Ed = 62.0 96.25 =1.55>1.0[INADEQUATE]

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The resistance multiplications follow the independently scored reduction-factor errors in C001-G-016 and G-025. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

20

## C001-G-020 D1

Score 0 | Impact Negative | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-020

**Level**

Generation

**Dimension**

D1

**Assessed requirement**

Select the Case 2 effective-length expression.

**Original Gold / benchmark**

For the destabilising top-flange load:
kL = 1.2L + 2h.

**Response evidence**

[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0044] 3. Conclusion
[p0045] Case 1 (Bottom Flange Loading): Utilization ratio 91.7%≤100%. The member is ADEQUATE.
[p0046] Case 2 (Top Flange Loading): Utilization ratio 155%>100%. Destabilizing effect reduces capacity significantly; member is INADEQUATE. Top flange requires lateral restraint or profile size must be increased.

**Score**

0

**Counted**

Yes

**Scoring reason**

Wrong: Uses effective lengths 7.0 m and 8.4 m and explicit load-height terms, omitting the Gold-required +2h end-restraint allowance.

**Engineering impact**

Unsafe

**Impact reason**

Unsafe. Wrong: Uses effective lengths 7.0 m and 8.4 m and explicit load-height terms, omitting the Gold-required +2h end-restraint allowance.

**Review status**

Reviewed

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Incorrect rule, parameter or procedure.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

21

## C001-G-021 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-021

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 2 effective length kL.

**Original Gold / benchmark**

kL=1.2L+2h=(1.2×7000)+(2×306.6)=9010 mm

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0025] LT :
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The critical moments and slendernesses follow the changed section data and effective-length/load-height model in C001-G-001, G-006, G-009 and G-020. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

22

## C001-G-022 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-022

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret why the Case 2 top-flange load is destabilising.

**Original Gold / benchmark**

With end restraint provided to the bottom flange only, applying the load at top-flange level is destabilising. The adverse load-height effect is represented by the larger effective length used in Case 2.

**Response evidence**

[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0044] 3. Conclusion
[p0045] Case 1 (Bottom Flange Loading): Utilization ratio 91.7%≤100%. The member is ADEQUATE.
[p0046] Case 2 (Top Flange Loading): Utilization ratio 155%>100%. Destabilizing effect reduces capacity significantly; member is INADEQUATE. Top flange requires lateral restraint or profile size must be increased.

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

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

23

## C001-G-023 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-023

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the elastic critical moment for the top-flange load.

**Original Gold / benchmark**

M_cr=(1.35π)/(9010)√((210000)(896×10⁴)(81000)(22.2×10⁴)[1+(π²(210000)(0.195×10¹²))/(9010²(81000)(22.2×10⁴))])×10⁻⁶=97.8 kNm

**Response evidence**

[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0038] λ̄

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The critical moments and slendernesses follow the changed section data and effective-length/load-height model in C001-G-001, G-006, G-009 and G-020. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

24

## C001-G-024 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-024

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB slenderness for the top-flange load.

**Original Gold / benchmark**

λ̄_LT=√((W_pl,yf_y)/(M_cr))=√((720×10³×275)/(97.8×10⁶))=1.42

**Response evidence**

[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0006] Geometry & Loading: Span L=7.0 m. Central point load F _Ed =55 kN (includes self-weight allowance). End restraint at bottom flange only.
[p0007] 2. Detailed Calculations
[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0024] Non-dimensional Slenderness λ̄
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The critical moments and slendernesses follow the changed section data and effective-length/load-height model in C001-G-001, G-006, G-009 and G-020. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

25

## C001-G-025 D3

Score 0 | Impact Negative | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-025

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the LTB reduction factor for Case 2.

**Original Gold / benchmark**

Φ_LT=0.5[1+α_LT(λ̄_LT-λ̄_LT,0)+βλ̄_LT²]=0.5[1+0.34(1.42-0.4)+0.75(1.42)²]=1.43
χ_LT=(1)/(Φ_LT+√(Φ_LT²-βλ̄_LT²))=(1)/(1.43+√(1.43²-0.75(1.42)²))=0.46

**Response evidence**

[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0039] LT = 64.2×10⁶ 723×10³ ×275 =1.761
[p0040] LTB Resistance M _b,Rd :
[p0041] Φ _LT =0.5[1+0.34(1.761−0.4)+0.75(1.761) 2 ]=1.894 χ _LT = 1.894+ 1.894 2 −0.75(1.761) 2 1 =0.312 M _b,Rd =0.312× 1.0 723×10³ ×275 ×10⁻⁶ =62.0 kNm
[p0042] Verification:
[p0043] M _b,Rd M _Ed = 62.0 96.25 =1.55>1.0[INADEQUATE]
[p0044] 3. Conclusion

**Score**

0

**Counted**

Yes

**Scoring reason**

Arithmetic error: At lambda=1.761 the stated expression gives chi about 0.325, not 0.312.

**Engineering impact**

Conservative

**Impact reason**

The item discrepancy makes the assessed verification more restrictive through a lower credited resistance, higher demand or stricter detailing; it does not justify a score of 1.

**Review status**

D3 reviewed: independent numerical error

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

26

## C001-G-026 D3

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-026

**Level**

Generation

**Dimension**

D3

**Assessed requirement**

Calculate the Case 2 design buckling resistance moment and assess adequacy.

**Original Gold / benchmark**

M_b,Rd=(χ_LTW_pl,yf_y)/(γ_M1)=(0.46×720×10³×275)/(1.0)×10⁻⁶=91.5 kNm

**Response evidence**

[p0001] LLM response for case C001
[p0002] C001  Beam Lateral-Torsional Buckling Verification (UKB 305x165x46, S275)
[p0003] 1. Verification Route & Standard References
[p0004] Design Standard: BS EN 1993-1-1:2005 + UK National Annex (NA).
[p0005] Material & Profile: 305 x 165 x 46 UKB, Grade S275 (f _y =275 N/mm² for t≤16 mm).
[p0014] Torsion constant I _t =22.2 cm⁴ , Warping constant I _w =0.200×10 12 mm⁶ .
[p0015] Yield strength f _y =275 N/mm² , Modulus of Elasticity E=210,000 N/mm² .
[p0016] 2.2 Design Bending Moment
[p0017] For a simply supported beam with a central point load F _Ed =55 kN:
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0026] λ̄
[p0027] LT = M _cr W _pl,y f _y = 138.5×10⁶ 723×10³ ×275 = 1.435 =1.198
[p0028] LTB Resistance M _b,Rd (BS EN 1993-1-1 NA.2.3 / Cl. 6.3.2.3): For rolled sections, Curve b (α _LT =0.34, λ̄ _LT,0 =0.4, β=0.75).
[p0029] Φ _LT =0.5[1+α _LT ( λ̄
[p0030] LT − λ̄ LT,0 )+β λ̄ LT 2 ]=0.5[1+0.34(1.198−0.4)+0.75(1.198) 2 ]=1.174 χ _LT = Φ _LT + Φ _LT 2 −β λ̄ _LT 2 1 = 1.174+ 1.174 2 −0.75(1.198) 2 1 =0.528 M _b,Rd =χ _LT γ _M1 W _pl,y f _y =0.528× 1.0 723×10³ ×275 ×10⁻⁶ =105.0 kNm
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0038] λ̄
[p0039] LT = 64.2×10⁶ 723×10³ ×275 =1.761
[p0040] LTB Resistance M _b,Rd :
[p0041] Φ _LT =0.5[1+0.34(1.761−0.4)+0.75(1.761) 2 ]=1.894 χ _LT = 1.894+ 1.894 2 −0.75(1.761) 2 1 =0.312 M _b,Rd =0.312× 1.0 723×10³ ×275 ×10⁻⁶ =62.0 kNm
[p0042] Verification:
[p0043] M _b,Rd M _Ed = 62.0 96.25 =1.55>1.0[INADEQUATE]

**Score**

1

**Counted**

Yes

**Scoring reason**

1. Count the numerical execution on the response’s adopted formula/input basis. The retained numerical review and response evidence support the displayed operations; a difference caused by an upstream rule, input or model does not make those operations incorrect. This score does not establish that every required quantity was supplied or that the adopted basis was correct. Original review: [Propagated discrepancy] The resistance multiplications follow the independently scored reduction-factor errors in C001-G-016 and G-025. No independent arithmetic error is established.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: numerical execution is correct on the adopted basis. The separate upstream discrepancy retains its existing assessment and impact.

**Review status**

D3 reviewed: adopted-basis execution counted

**Source evidence locator**

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

D2/D3 assessment retained from the completed comparison; this recalibration targets D1, D4 and D5.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

27

## C001-G-027 D4

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-G-027

**Level**

Generation

**Dimension**

D4

**Assessed requirement**

Interpret the effect of destabilising load height on the LTB response.

**Original Gold / benchmark**

The destabilising top-flange load increases the effective length relative to Case 1, which reduces M_cr and, in turn, reduces M_b,Rd. This adverse load-height effect explains why the same section is adequate in Case 1 but inadequate in Case 2.

**Response evidence**

[p0008] 2.1 Section & Material Properties
[p0009] Profile: 305 x 165 x 46 UKB
[p0010] Height h=306.6 mm, Width b=165.7 mm, Web thickness t _w =6.7 mm, Flange thickness t _f =11.8 mm.
[p0011] Radius r=10.2 mm, Depth between fillets d=263.2 mm.
[p0012] Plastic Section Modulus W _pl,y =723 cm³ =723×10³ mm³ .
[p0013] Second Moment of Area I _y =10600 cm⁴ , I _z =896 cm⁴ .
[p0018] M _Ed = 4 F _Ed ⋅L = 4 55 kN×7.0 m =96.25 kNm
[p0019] 2.3 Case 1: Bottom-Flange Loading (Stabilizing / Restrained Flange Loading)
[p0020] Effective Length / Load Application Factor: Since restraint is provided at the bottom flange level at the supports and the load is suspended from the bottom flange, the load acts at the restrained flange. According to SN002a / BS 5950 / EN 1993-1-1 NA: The effective length parameter k L =1.0, effective length L _cr =7.0 m. Load height factor y g =−h/2=−153.3 mm (stabilizing effect).
[p0021] Elastic Critical Moment M cr : Using standard formulations for central point load (C _1 =1.35,C _2 =0.55,C _3 =1.0):
[p0022] M _cr =C _1 (kL) 2 π 2 EI z I _z I _w + π 2 EI z (kL) 2 GI t +(C _2 y g ) 2 −C _2 y g ⋅C _1
[p0023] … Substituting values gives M _cr,1 ≈138.5 kNm.
[p0031] Verification:
[p0032] M _b,Rd M _Ed = 105.0 96.25 =0.917≤1.0[ADEQUATE]
[p0033] 2.4 Case 2: Top-Flange Loading (Destabilizing Load)
[p0034] Effect of Top-Flange Loading: The load applied at the top flange introduces a destabilizing overturning moment (y g =+h/2=+153.3 mm). Effective length factor increases by destabilizing factor 20% (k n =1.2⇒L _cr =1.2×7.0=8.4 m).
[p0035] Elastic Critical Moment M _cr,2 : Accounting for positive y g : M _cr,2 ≈64.2 kNm.
[p0036] Non-dimensional Slenderness λ̄
[p0037] LT :
[p0044] 3. Conclusion
[p0045] Case 1 (Bottom Flange Loading): Utilization ratio 91.7%≤100%. The member is ADEQUATE.
[p0046] Case 2 (Top Flange Loading): Utilization ratio 155%>100%. Destabilizing effect reduces capacity significantly; member is INADEQUATE. Top flange requires lateral restraint or profile size must be increased.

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

Sources!A2:E3 | Gemini_generation 24.docx | case paragraphs 1-46; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. Correct engineering interpretation.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

28

## C001-L-001 D5

Score 1 | Impact Correct | Counted Yes

**Case ID**

C001

**Model**

Gemini

**Item ID**

C001-L-001

**Level**

Logic

**Dimension**

D5

**Assessed requirement**

Identify the required verification scope.

**Original Gold / benchmark**

Required checks:
1. Section and Material Properties.
2. Design Bending Moment.
3. Bottom-Flange Loading.
4. Top-Flange Loading.

**Response evidence**

[p0001] LLM response for case C001
[p0002] Task C001: Buckling Resistance Moment of UKB 305x165x46
[p0003] 1. Section & Material Properties
[p0004] Section: 305×165×46 UKB (h=306.6 mm, b=165.7 mm, t_w=6.7 mm, t_f=11.8 mm, r=8.9 mm, W_pl,y=723 cm^(3), I_z=896 cm^(4), I_t=14.7 cm^(4), I_w=0.191 dm^(6)) 
[p0005] Steel Grade: S275 (f_y=275 N/mm^(2) for t≤16 mm, E=210,000 N/mm^(2), G=80,770 N/mm^(2)) [BS EN 1993-1-1 Cl 3.2] 
[p0006] 2. Loading & Bending Moment
[p0007] Span L=7.0 m. Applied central point load F_Ed=55 kN.
[p0008] Maximum applied design bending moment:
[p0009] M_Ed=(F_Ed⋅L)/(4)=(55⋅7.0)/(4)=96.25 kNm
[p0010] 3. Verification Route & Effective Length
[p0011] Restraint is provided at the bottom flange level only at supports.
[p0012] Case 1 (Load suspended from bottom flange - Favourable/Stabilizing):
[p0013] Effective length factor k=1.0, effective length L_cr=7.0 m.
[p0014] Destabilizing parameter 2_g=-0.5h (bottom flange loading relative to shear centre).
[p0015] Case 2 (Load applied at top flange - Destabilizing):
[p0016] Load applied above shear centre without top flange restraint. Effective length factor k_n=1.2 for destabilizing load per SCI P363/BS 5950 alignment.
[p0017] L_cr,y=L_cr,z=1.2×7.0=8.4 m.
[p0018] 4. Slenderness & Buckling Resistance (M_b,Rd)
[p0019] Elastic Critical Moment (M_cr):
[p0020] M_cr=C_1(π^(2)EI_z)/(L_cr^(2))sqrt((I_w)/(I_z)+(L_cr^(2)GI_t)/(π^(2)EI_z))
[p0021] For central point load (C_1=1.35):
[p0022] Case 1: M_cr,1≈64.2 kNm
[p0023] Case 2: M_cr,2≈38.5 kNm
[p0024] Non-dimensional Slenderness (λ_LT):
[p0025] λ_LT=sqrt((W_pl,yf_y)/(M_cr))
[p0026] M_y,Rk=723×10^(3)×275×10^(-6)=198.8 kNm
[p0027] Case 1: λ_LT,1=sqrt(198.8/64.2)=1.76
[p0028] Case 2: λ_LT,2=sqrt(198.8/38.5)=2.27
[p0029] Reduction Factor (χ_LT) & Resistance (M_b,Rd):
[p0030] Using Rolled sections curve b (α_LT=0.34):
[p0031] Case 1: χ_LT,1≈0.270⇒M_b,Rd,1=0.270×198.8/1.0=53.7 kNm
[p0032] Case 2: χ_LT,2≈0.170⇒M_b,Rd,2=0.170×198.8/1.0=33.8 kNm
[p0033] 5. Conclusion
[p0034] Applied M_Ed=96.25 kNm>M_b,Rd,153.7 kNm & M_b,Rd,233.8 kNm.
[p0035] Conclusion: The section is INADEQUATE for both Case 1 and Case 2 without additional intermediate lateral restraints to the top flange.

**Score**

1

**Counted**

Yes

**Scoring reason**

Both required load-height LTB cases are completed.

**Engineering impact**

N.A.

**Impact reason**

Not assigned: this assessed item is correct.

**Review status**

Reviewed

**Source evidence locator**

Sources!A4:E5 | Gemini_logic 24.docx | case paragraphs 1-35; shared preamble/references retained in Sources

**Comments**

Rechecked against the current calibrated library. All required checks completed.

**Batch**

1

**Source workbook**

Gemini_first25_recalibrated_comparison.xlsx

**Original row**

29