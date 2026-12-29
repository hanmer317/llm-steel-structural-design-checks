> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN; Section 6.5.4 Example 2; printed pages 361–364; PDF pages 377–380

C080 Documentation

0. Case Information

Case ID: C080

Title: Column fire resistance

Source: EUR 27346 EN

Worked Example: Section 6.5.4 Example 2

Source pages: Printed pp. 361–364; PDF pp. 377–380

1. Problem Definition

1.1 Problem Description

Consider inner column E-3 at the base level of the case-study office building. The column is 4.335 m long, with HEB 340 section in S355 steel. The normal-temperature axial compression is 3326.0 kN. It is heated on all four sides and requires 90 minutes of standard-fire resistance, R90.

Evaluate the critical temperature; verify fire resistance in the temperature, resistance and time domains; and evaluate the gypsum-board thickness needed to achieve R90.

1.2 Extracted Information from Figure

No separate problem figure is supplied in this worked example. The column designation, length and axial force are explicitly stated in the problem. The referenced thermal nomograms are retained in Section 2; no geometric or support information is inferred from the earlier whole-building illustration.

1.3 Additional Input Data

Assume fixed column supports and a braced frame for the fire design situation. (This information is required because the support and frame assumptions are needed to establish the fire buckling lengths consistently.)

The normal-temperature load comes from a fundamental combination; the accidental fire combination is not otherwise known, and the fire load-reduction factor is preset to 0.65. (This information is required because the load-combination assumption and reduction factor are needed to establish the fire design compression consistently.)

Use the stated material-property basis f_y=355 N/mm² and E=210000 N/mm² for this example. (This information is required because the specified material basis is needed to establish the reference column resistance consistently.)

The supplied Elefir-EN thermal analysis gives 999.7°C after 90 minutes for the unprotected HEB 340 under four-sided ISO 834 exposure, and 20.3 minutes to reach the original 598.5°C comparison temperature. (This information is required because the externally supplied thermal responses are needed to perform the resistance-domain and time-domain comparisons consistently.)

For the protection calculation, use hollow gypsum-board encasement with thermal conductivity 0.20 W/(mK), specific heat 1700 J/(kgK), and density 800 kg/m³. (This information is required because the protection arrangement and thermal properties inherited from the preceding thermal example are needed to establish the protection thickness consistently.)

For the nomogram heat-storage correction, preset steel specific heat to 600 J/(kgK) and steel density to 7850 kg/m³. (This information is required because these parameter presets are needed to establish the protection heat-capacity correction consistently.)

For the supplementary thermal consistency integrations, assume a uniform steel temperature initially equal to 20°C under the ISO 834 standard gas-temperature curve. (This information is required because the initial state and temperature-distribution assumptions are needed to reproduce the thermal consistency checks consistently.)

For unprotected heating, use a convective coefficient of 25 W/(m²K), carbon-steel surface emissivity of 0.7, fire emissivity of 1.0 and configuration factor of 1.0. (This information is required because the thermal boundary parameters are needed to establish the net convective and radiative heat flux consistently.)

For the supplementary thermal consistency integrations, use 0.5-second explicit forward steps, sampling the driving gas temperature at the start of each step. (This information is required because the numerical time-step and sampling presets are needed to reproduce the independently checked fire time and protected-member temperature consistently.)

2. Reference Solution

2.1 Internal force in the fire situation

According to Reference: EUR 27346 EN, Equation 6.9; EN 1993-1-2,

The normal-temperature force is based on a fundamental combination. With the accidental combination otherwise unknown, apply the specified reduction:

N_fi,Ed=η_fiN_Ed=0.653326.0=2161.9 kN.

2.2 Buckling lengths in fire

According to Reference: EUR 27346 EN, fire member buckling-length provisions,

For fixed supports and a braced frame:

l_y,fi=l_z,fi=0.5L=0.54335=2167.5 mm.

2.3 Section geometry and material properties

The HEB 340 properties are:

A=170.9 cm^(2), b=300 mm, h=340 mm.

t_f=21.5 mm, t_w=12 mm, r=27 mm.

I_y=36660 cm^(4), I_z=9690 cm^(4), f_y=355 N/mm^(2), E=210000 N/mm^(2).

2.4 Cross-section classification

According to Reference: EN 1993-1-2 classification provisions; EUR 27346 EN,

c_f=b/2−t_w/2−r=117 mm.

c_w=h−2t_f−2r=243 mm.

ε_fi=0.85sqrt(235/f_y)=0.692.

c_f/t_f=117/21.5=5.44<9ε_fi=6.23.

c_w/t_w=243/12=20.25<33ε_fi=22.8.

Both elements, and therefore the compressed HEB 340, are Class 1 in fire.

2.5 Critical temperature

According to Reference: EUR 27346 EN, 6.5.3, Equation 6.35, Table 6.2; EN 1993-1-2 buckling provisions,

The two buckling lengths are equal and there is a single fire buckling curve, so the weaker z–z axis controls:

N_cr=(π^(2)EI_z)/(l_z,fi^(2))=42748867 N.

λ=sqrt(Af_y/N_cr)=0.376724.

λ_θ=λsqrt(k_y,θ/k_E,θ).

α=0.65sqrt(235/f_y)=0.528851.

Φ_θ=0.51+αλ_θ+λ_θ^(2),  χ_fi=(1)/(Φ_θ+sqrt(Φ_θ^(2)−λ_θ^(2))).

At 20°C the two reduction factors equal 1.0. Use γ_M,fi=1.0:

N_b,fi,0,Rd=χ_fiAf_y/γ_M,fi=4951.3 kN.

μ_0=N_fi,Ed/N_b,fi,0,Rd=0.436634.

θ_a,cr=39.19ln(1)/(0.9674μ_0^(3.833))−1+482.

Update the temperature-dependent slenderness using linearly interpolated k_y and k_E from Table 6.2, recalculate the buckling factor, update the reference resistance χ_fiAf_y, and repeat the critical-temperature equation until convergence:

Trial temperature °C | sqrt(k_y/k_E) | λ_θ | χ_fi | Reference resistance kN | μ_0 | Updated temperature °C

20.00 | 1.0000 | 0.37672 | 0.81611 | 4951.3 | 0.43663 | 606.16

606.16 | 1.2341 | 0.46490 | 0.77213 | 4684.5 | 0.46150 | 597.45

597.45 | 1.2271 | 0.46227 | 0.77347 | 4692.6 | 0.46070 | 597.72

597.72 | 1.2275 | 0.46243 | 0.77338 | 4692.1 | 0.46076 | 597.70

597.71 | 1.2275 | 0.46242 | 0.77339 | 4692.1 | 0.46075 | 597.71

θ_a,cr≈597.7^(∘)C.

The source also reports 603.6°C if its critical-temperature table is interpolated instead of using Equation 6.35; this is an alternative approximate route, not the result of the displayed iterative equation.

Documentation Note: The original initial Phi = 0.673 and chi = 0.813 do not follow exactly from its displayed lambda = 0.377 and alpha = 0.529; the products give Phi approximately 0.6706 and chi approximately 0.8161. Its later multiplier sqrt(ky/kE) = 1.208 also does not follow from linearly interpolating the cited Table 6.2 near 600°C. Recalculating the same iterative route with that earlier table gives 597.7°C instead of 598.5°C. The temperature-domain threshold is updated accordingly. This retains the original critical-temperature method, rather than introducing a different fire-design procedure.

2.6 Verification in the temperature domain

According to Reference: EUR 27346 EN, 6.4.3 Example 1, Equation 6.17 and Figure 6.9,

For four-sided exposure, the modified section factor is:

A_m/V_b=(20.300+0.340)/(0.01709)=74.9 m^(−1).

k_shA_m/V=0.9A_m/V_b=67.4 m^(−1).

Figure 2.6

The nomogram indicates that the temperature at 90 minutes is above the critical temperature. Its plotted time range stops at 60 minutes; it cannot give a precise 90-minute value. Fire resistances above 60 minutes are unlikely to be achieved without protection in this case. The supplied Elefir-EN solution of Equation 6.17 gives 999.7°C after 90 minutes:

999.7^(∘)C>597.7^(∘)C.

The unprotected column does not satisfy R90 and requires protection.

2.7 Verification in the resistance domain

According to Reference: EUR 27346 EN, Table 6.2 and fire buckling equations,

Linear interpolation at 999.7°C gives:

k_y,θ=0.04006,  k_E,θ=0.0450675.

λ_θ=0.376724sqrt(0.04006/0.0450675)=0.35518.

Φ_θ=0.51+0.5288510.35518+0.35518^(2)=0.65699.

χ_fi=(1)/(0.65699+sqrt(0.65699^(2)−0.35518^(2)))=0.82665.

N_b,fi,90,Rd=(0.82665170900.04006355)/(1.0)×10^(−3)=200.9 kN.

200.9 kN<2161.9 kN.

The unprotected column does not satisfy the R90 resistance criterion.

Documentation Note: The source uses ky,theta = 0.032 at 999.7°C, although its earlier Table 6.2 gives 0.040 at 1000°C and 0.060 at 900°C. The table controls; linear interpolation gives 0.04006. Dependent slenderness, Phi, chi and resistance are recalculated, replacing the source 0.318, 0.635, 0.844 and 163.9 kN by 0.35518, 0.65699, 0.82665 and 200.9 kN. Failure at 90 minutes is unchanged.

2.8 Verification in the time domain

For k_shA_m/V=67.4 m⁻¹, the nomogram gives approximately 20 minutes to reach the critical temperature, far short of 90 minutes. The source Elefir-EN result is 20.3 minutes to reach its original 598.5°C threshold.

An independent integration of the same unprotected heating equation, with standard-fire convection and radiation, temperature-dependent steel heat capacity and 0.5-second increments, reaches the corrected 597.7°C threshold at approximately 20.30 minutes. Thus the reported precision remains 20.3 minutes:

t_fi,d≈20.3 min<t_fi,requ=90 min.

The temperature, resistance and time checks all show that protection is necessary.

2.8.1 Reproduction of the thermal consistency integrations

According to Reference: EUR 27346 EN, 6.2.1, Equations 6.5–6.7; 6.4.1–6.4.2, Equations 6.17–6.19; EN 1993-1-2:2005, 3.4.1.2,

The consistency calculation uses the initial state, heat-transfer parameters and numerical settings declared in Section 1.3. These reproduce the supplemental checks; the 0.5-second setting is a reconstruction setting, not a claim about the undisclosed Elefir-EN implementation. With time in minutes, the gas temperature is:

θ_gt=20+345log_108t+1.

For unprotected steel:

Δθ_a=(k_shA_m/V)/(ρ_ac_aθ_a)α_cθ_g−θ_a+Φε_mε_fσθ_g+273^(4)−θ_a+273^(4)Δt.

Use the previously derived k_shA_m/V=67.4 m⁻¹ and σ=5.67×10^(−8) W/(m²K⁴). The temperature-dependent carbon-steel heat capacity is:

c_aθ=425+0.773θ−0.00169θ^(2)+2.22×10^(−6)θ^(3),20≤θ<600,666+13002/738−θ,600≤θ<735,545+17820/θ−731,735≤θ<900,650,900≤θ≤1200.

Heat capacity is in J/(kgK). For protected steel, use the same steel heat-capacity law and the supplied protection properties:

ϕ=(c_pd_pρ_p)/(ρ_ac_aθ_a)(A_p)/(V).

Δθ_a=(λ_pA_p/Vθ_g−θ_aΔt)/(d_pρ_ac_aθ_a1+ϕ/3)−e^(ϕ/10)−1Δθ_g.

During a rising gas temperature, enforce the source condition Δθ_a≥0. Threshold time is linearly interpolated between the two surrounding steps. The 14 mm thickness in the protected integration is the design result established in Section 2.9, not a Section 1 prescribed answer.

2.9 Gypsum-board protection thickness

According to Reference: EUR 27346 EN, 6.4.3 Example 1, Figure 6.10, Equations 6.19 and 6.24,

Figure 2.9

The preceding thermal example uses A_p/V=74.9 m⁻¹ and the specified gypsum properties. Its initial light-protection nomogram gives approximately λ_pA_p/V/d_p≤955 W/(m³K). This leads first to 16 mm and, after accounting for stored heat, to approximately 13.7 mm, rounded up to 14 mm:

ϕ=(c_pd_pρ_p)/(c_aρ_a)(A_p)/(V),  d_p,new=(λ_pA_p/V)/(9551+ϕ/2).

16.0 mm→13.4 mm→13.7 mm→14 mm adopted.

The small critical-temperature correction is checked against the adopted thickness: independent integration of the source protected-member Equation 6.18 with the stated gypsum data gives approximately 596.9°C at 90 minutes for 14 mm, below the corrected 597.7°C threshold. The adopted nominal thickness is therefore unchanged under this uniform-temperature model.

Documentation Note: The source prints dp = 14 m. Its preceding thermal example establishes 14 mm; the unit is corrected. The integration above confirms that the revised critical temperature does not change the adopted thickness.

