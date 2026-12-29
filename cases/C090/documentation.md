> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN; Chapter 1 Example 7; printed pages 72–75; PDF pages 88–91

C090 Documentation

0. Case Information

Case ID: C090

Title: Beam-column of the first storey

Source: EUR 27346 EN

Worked Example: Chapter 1 Example 7

Source pages: Printed pp. 72–75; PDF pp. 88–91

1. Problem Definition

1.1 Problem Description

Verify the safety of the first-storey beam-column of the case-study building. Its length is 4.335 m and its section is HEB 320 in S355 steel. The structural-analysis envelopes for the load combinations are illustrated in Figure 1.1.

For the subsequent member checks, assume that shear is sufficiently small to neglect and simplify the member bending-moment diagram to a straight line. The governing base design forces are N_Ed=1704.0 kN and M_y,Ed=24.8 kNm.

Figure 1.1

1.2 Extracted Information from Figure

The highlighted member is the bottom storey of the illustrated building. The axial-force diagram labels 1704 kN for the governing compression. The first-storey moment diagram labels a 24.8 kNm base value and an opposite-sense 10.6 kNm upper-end value. Values from other storeys are not assigned to this member.

1.3 Additional Input Data

For the simplified member model, brace the base and top in both lateral directions and use a non-sway member check. (This information is required because the restraint and frame assumptions are needed to establish the effective lengths and equivalent moment factors consistently.)

Use E=210 GPa, G=81 GPa and the specified S355 yield-strength basis of 355 MPa. (This information is required because the material basis is needed to establish the reference member resistances consistently.)

The LTBeam elastic analysis for the member between its end restraints and the unequal end-moment distribution gives M_cr=5045.1 kNm. (This information is required because the externally supplied critical moment is needed to establish lateral-torsional slenderness consistently.)

For the non-sway member model, preset the effective-length factor to 1.0 about both principal axes; the lateral-torsional segment extends over the full 4.335 m member length. (This information is required because the effective-length and segment assumptions are needed to establish flexural and lateral-torsional slenderness consistently.)

2. Reference Solution

2.1 Geometric and material characteristics

The HEB 320 properties are:

A=161.3 cm^(2), W_pl,y=2149 cm^(3), I_y=30820 cm^(4), i_y=13.82 cm.

I_z=9239 cm^(4), i_z=7.57 cm, I_T=225.1 cm^(4), I_W=2069×10^(3) cm^(6).

f_y=355 MPa, E=210 GPa, G=81 GPa.

2.2 Cross-section classification

According to Reference: EN 1993-1-1, Table 5.2,

Because compression is high, conservatively classify the whole section in uniform compression. HEB 320 is stocky and remains Class 1 even under this assumption.

2.3 Cross-section resistance

According to Reference: EN 1993-1-1, 6.2.4 and 6.2.9.1,

The bottom section controls, with 1704.0 kN compression and 24.8 kNm major-axis moment. Take γ_M0=1.0:

N_pl,Rd=Af_y/γ_M0=161.3×10^(2)355/1000=5726.2 kN.

1704.0<5726.2 kN.

Since N_Ed>0.25N_pl,Rd=1431.5 kN, reduce the plastic moment resistance for axial force:

M_pl,y,Rd=W_pl,yf_y/γ_M0=2149×10^(3)35510^(−6)=762.9 kNm.

n=N_Ed/N_pl,Rd=1704.0/5726.2≈0.30.

a=A−2bt_f/A=161.3−2302.05/161.3≈0.24.

M_N,y,Rd=M_pl,y,Rd(1−n)/(1−0.5a)=762.9(1−0.30)/(1−0.50.24)=606.9 kNm.

M_y,Ed=24.8 kNm<606.9 kNm.

Both axial and reduced bending resistance are adequate.

2.4 Member stability by Method 2

According to Reference: EN 1993-1-1, 6.3.3, Equations 6.61 and 6.62; Annex B, Table B.2; EUR 27346 EN, Equations 1.71 and 1.72,

Only Method 2 is used. The thin-walled open section is susceptible to torsional deformation, so lateral-torsional instability is included. Since M_z,Ed=0, verify:

(N_Ed)/(χ_yN_Rk/γ_M1)+k_yy(M_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1.

(N_Ed)/(χ_zN_Rk/γ_M1)+k_zy(M_y,Ed)/(χ_LTM_y,Rk/γ_M1)≤1.

2.4.1 Characteristic resistances

N_Rk=Af_y=5726.2 kN,  M_y,Rk=W_pl,yf_y=762.9 kNm.

2.4.2 Flexural buckling factors

According to Reference: EN 1993-1-1, 6.3.1, Tables 6.1 and 6.2,

For both planes, L_E,y=L_E,z=4.335 m. Use the earliest tabulated radii and the material-derived reference slenderness:

λ_1=πsqrt(E/f_y)=76.409.

λ_y=4335/138.2×76.409=0.41052,  λ_z=4335/75.7×76.409=0.74946.

For rolled H sections with h/b=320/300=1.07<1.2 and t_f=20.5 mm below 40 mm, use α_y=0.34 and α_z=0.49:

Φ_i=0.51+α_iλ_i−0.2+λ_i^(2), χ_i=(1)/(Φ_i+sqrt(Φ_i^(2)−λ_i^(2))).

Φ_y≈0.6200, χ_y≈0.9219,  Φ_z≈0.9155, χ_z≈0.6939.

At the source working precision, these remain approximately χ_y=0.92 and χ_z=0.69.

2.4.3 Lateral-torsional buckling

According to Reference: EN 1993-1-1, 6.3.2.3; EUR 27346 EN, Equation 1.60,

The length between braced sections is 4.335 m. LTBeam for unequal end moments gives:

M_cr=5045.1 kNm,  λ_LT=sqrt(762.9/5045.1)=0.389≈0.39.

For a rolled H section with h/b<2, use curve b, α_LT=0.34, λ_LT,0=0.4 and β=0.75:

Φ_LT=0.51+0.340.39−0.4+0.750.39^(2)≈0.56.

χ_LT=(1)/(Φ_LT+sqrt(Φ_LT^(2)−0.75λ_LT^(2)))≈0.99.

The signed end-moment ratio comes from the initial diagram:

ψ=−10.6/24.8=−0.4274≈−0.43.

According to Reference: EN 1993-1-1, Table 6.6; EUR 27346 EN, Table 1.24,

k_c=(1)/(1.33−0.33ψ)=(1)/(1.33−0.33−0.43)≈0.68.

f=1−0.51−0.681−20.39−0.8^(2)≈0.89.

χ_LT,mod=0.99/0.89=1.11>1.0.

Adopt the cap χ_LT,mod=1.0.

2.4.4 Interaction factors

According to Reference: EN 1993-1-1, Annex B, Tables B.2 and B.3; 5.2.2(7)b,

The member is susceptible to torsional deformation. For the non-sway method and bracing at both ends, obtain equivalent moment factors from the straight-line end-moment diagram over the full length:

C_my=C_mLT=0.60+0.4ψ=0.4290≥0.40.

k_yy=C_my1+λ_y−0.2(N_Ed)/(χ_yN_Rk/γ_M1)≤C_my1+0.8(N_Ed)/(χ_yN_Rk/γ_M1).

Using the corrected unrounded factors and γ_M1=1.0 gives k_yy≈0.4582; the upper bound is approximately 0.5398, so the first expression governs.

k_zy=1−(0.1λ_z)/(C_mLT−0.25)(N_Ed)/(χ_zN_Rk/γ_M1).

k_zy≥1−(0.1)/(C_mLT−0.25)(N_Ed)/(χ_zN_Rk/γ_M1).

The first expression gives approximately 0.8205 and the lower bound approximately 0.7605. Adopt k_zy≈0.8205.

2.4.5 Interaction checks

(1704.0)/(0.92195726.2)+0.4582(24.8)/(1.0762.9)≈0.338<1.0.

(1704.0)/(0.69395726.2)+0.8205(24.8)/(1.0762.9)≈0.456<1.0.

The HEB 320 in S355 is adequate.

Documentation Note: The source first specifies iy = 13.82 cm, but later substitutes 13.58 cm. The earlier value is consistent with sqrt(Iy/A) and is retained. The first diagram gives an upper-end moment magnitude of 10.6 kNm, so the later 10.4 kNm wording is aligned to 10.6. The bending resistance remains 762.9 kNm, correcting the isolated 762.1 denominator. The final first interaction line uses 0.43 although the preceding kyy evaluation establishes approximately 0.46; the established factor is used. Recalculating dependent factors without unnecessary intermediate rounding gives utilizations approximately 0.338 and 0.456; both pass. The section, supplied LTBeam eigenvalue and scope remain unchanged.

