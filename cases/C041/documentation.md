> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3; Example F.1; printed pages 153-161; PDF pages 161-169

C041 Documentation

0. Case Information

Case ID: C041

Title: Welded beam to column connection

Source: SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3

Worked Example: Example F.1

Source pages: Printed pp. 153-161; PDF pp. 161-169

1. Problem Definition

1.1 Problem Description

Verify the local resistance of a single sided welded beam to column connection. The column flanges are restrained in position by other steelwork. The design actions are M_Ed=170 kNm and V_Ed=57 kN. Check the unstiffened tension and compression components, column web panel shear and the fixed tension and compression stiffeners.

Figure 1.1

1.2 Extracted Information from Figure

A horizontal 305 × 165 × 46 UKB is welded to the flange of a vertical 533 × 210 × 82 UKB used as a column. The connection is on one side of the column. The diagram shows a downward beam shear and a clockwise end moment. The beam flanges frame into the column flange.

1.3 Additional Information

The beam, column and stiffeners are S275 steel. (This information is required because the material grade is needed to evaluate the connection component resistances consistently.)

Use 10 mm leg length beam flange fillet welds for the local effective width calculations. (This information is required because the fixed flange weld size is needed to establish the loaded width of the column web consistently.)

Provide a pair of partial depth tension stiffeners, each 90 mm gross width, 15 mm thickness and 225 mm length, with 15 mm corner chamfers. (This information is required because the selected stiffener dimensions are needed to verify the fixed tension zone consistently.)

Provide a pair of full depth compression stiffeners, each 80 mm gross width and 10 mm thickness, extending between the column flanges, with 15 mm corner chamfers. (This information is required because the selected compression stiffener configuration is needed to evaluate its local and flexural buckling resistance consistently.)

For the local column web compression model, assume no separately applied column axial compression or longitudinal column bending stress at the checked zone. (This information is required because the column stress condition used by the local compression model must be defined consistently.)

Take the compression stiffener buckling length as the clear distance between the column flanges. (This information is required because the effective length are needed to reproduce the local component checks consistently.)

2. Reference Solution

2.1 Section data and resistance factors

According to Reference: SCI P363 section tables; SCI P398 Example F.1; BS EN 1993-1-1 and BS EN 1993-1-8 with UK National Annexes.

Column data: h_c=528.3 mm, b_c=208.8 mm, t_fc=13.2 mm, t_wc=9.6 mm, r_c=12.7 mm and A_c=10500 mm². Its elastic and plastic major axis moduli are 1800000 and 2060000 mm³. The flange clear distance is h_wc=501.9 mm and the depth between root fillets is d_wc=476.5 mm.

Beam data: h_b=306.6 mm, b_b=165.7 mm, t_fb=11.8 mm, t_wb=6.7 mm, r_b=8.9 mm and A_b=5870 mm². Its elastic and plastic major axis moduli are approximately 646400 and 720000 mm³.

For these S275 thicknesses use f_y=275 N/mm², f_u=410 N/mm², E=210000 N/mm², γ_M0=γ_M1=1.0. The UK structural net section factor is 1.1 and the connection bolt weld and bearing factor is 1.25.

Documentation Note: The original beam elastic modulus is printed as 64640000 mm³. It is corrected to approximately 646400 mm³ from the section table. This property is not used by the following local component calculations. The printed column material thickness interval is also corrected to t≤16 mm, matching the actual 13.2 mm flange and the adopted 275 MPa yield strength.

2.2 Beam flange forces

According to Reference: BS EN 1993-1-8, Section 6.2.6.7.

F_c,Ed=F_t,Ed=(1701000)/(306.6−11.8)=576.66 kN.

The flange force used below is approximately 577 kN. The web shear of 57 kN is not substituted for the much larger column panel shear action associated with the moment couple.

2.3 Unstiffened tension zone

According to Reference: BS EN 1993-1-8, Sections 4.10, 6.2.6.3 and 6.2.6.4.3; SCI P398 welded connection STEP 2.

k=min(13.2)/(11.8)(275)/(275),1=1,

b_eff=9.6+212.7+7113.2=127.4 mm.

The effective width requirement is 275/410165.7=111.14 mm, so the width condition passes. However:

F_fc,Rd=127.411.827510^(−3)=413.41 kN<576.66 kN.

Tension stiffening is necessary. The handbook rounds b_eff to 127 mm and reports 412 kN. The small rounding difference does not change the conclusion.

For the column web loaded width, the 10 mm flange weld gives:

b_eff,t,wc=11.8+210+513.2+12.7=161.3 mm.

A_vc=10500−2208.813.2+13.29.6+212.7=5449.68 mm^(2).

This exceeds ηh_wct_wc=4818.24 mm². For a single sided joint, β=1 and:

ω=(1)/(sqrt(1+1.3b_eff,t,wct_wc/A_vc^(2)))=0.951321.

F_t,wc,Rd=ω161.39.627510^(−3)≈405.10 kN<576.66 kN.

The column web also needs strengthening in tension.

2.4 Unstiffened compression zone

According to Reference: BS EN 1993-1-8, Section 6.2.6.2.

Use the same effective loaded width. The specified zero additional longitudinal stress permits k_wc=1.0 in this local model. The conservative shear-area parameter η=1.0 is the stated resistance-basis convention, not case geometry:

λ_p=0.932sqrt((161.3476.5275)/(2100009.6^(2)))≈0.974.

ρ=(λ_p−0.2)/(λ_p^(2))≈0.816.

F_c,wc,Rd=min405.10,ρ 405.10≈330.52 kN<576.66 kN.

Compression stiffeners are required. The handbook rounded evaluation gives 331 kN.

2.5 Column web panel shear

According to Reference: BS EN 1993-1-8, Section 6.2.6.1.

ε=sqrt(235/275)=0.9244,

d_wc/t_wc=476.5/9.6=49.64<69ε=63.78.

V_wp,Rd=(0.92755449.68)/(sqrt(3))10^(−3)=778.73 kN>576.66 kN.

The unstiffened web panel passes in shear.

2.6 Fixed tension stiffeners

According to Reference: SCI P398 STEP 6A and Example F.1.

The net stiffener width at the chamfer is 90−15=75 mm:

A_sn=27515=2250 mm^(2),

F_t,s,Rd=225027510^(−3)=618.75 kN>576.66 kN.

The minimum length comparison is 1.990=171 mm. The selected 225 mm exceeds it. The shear transfer resistance of the two column web planes is:

V_pl,Rd=(20.92259.6275)/(sqrt(3))10^(−3)=617.32 kN>576.66 kN.

For comparison, a 175 mm length gives 480.14 kN and is inadequate. The fixed 225 mm length is retained. For this single sided partial depth arrangement no additional opposite side end transfer check is developed in the reference.

2.7 Fixed compression stiffeners

According to Reference: BS EN 1993-1-5, Sections 9.1 and 9.4; BS EN 1993-1-1, Section 6.3.1.2; SCI P398 STEP 6B.

The full stiffener length is h_s=501.9 mm. The outstand ratio is:

c/t_s=80/10=8<14ε=12.94.

The cruciform section including effective column web has:

A_s,eff=28010+9.630ε9.6+10≈4251.8 mm^(2).

Conservatively exclude the column web contribution to the second moment:

I_s=(280+9.6^(3)10)/(12)=4.0655×10^(6) mm^(4),

i_s=sqrt(I_s/A_s,eff)≈30.92 mm.

With L_cr=501.9 mm:

λ=(501.9)/(30.9293.90.9244)≈0.187<0.2.

Buckling reduction is not required at this slenderness:

N_c,Rd=4251.827510^(−3)≈1169.2 kN>576.66 kN.

The fixed compression stiffeners pass.

Documentation Note: Retaining the unrounded ε=sqrt(235/275) gives an effective stiffener area of about 4252 mm² rather than the rounded 4240 mm² in the source. The dependent resistance changes by less than one percent. The printed term h_sc is interpreted as the column depth h_c. No change to the fixed dimensions or adequacy conclusion is needed.

2.8 Verification conclusion and scope

The unstiffened column tension and compression components do not resist the applied moment couple. The specified tension and compression stiffeners satisfy the developed local resistance checks, and the column web panel passes in shear. The reference does not develop separate beam weld strength, stiffener attachment weld strength or overall column member checks. These are not silently added to the assessed task or claimed as verified by this local conclusion.

Documentation Note: The given column dimensions give A_vc=10500−2208.813.2+9.6+212.713.2=5449.68 mm², replacing 5450.16 mm². The web tension, compression and panel shear resistances are consistently rounded after evaluation. The local pass/fail conclusions are unchanged.

