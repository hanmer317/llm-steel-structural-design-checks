> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN; Section 6.4.3 Example 1; printed pages 353–355; PDF pages 369–371

C079 Documentation

0. Case Information

Case ID: C079

Title: Temperatures in a protected and unprotected profile

Source: EUR 27346 EN

Worked Example: Section 6.4.3 Example 1

Source pages: Printed pp. 353–355; PDF pp. 369–371

1. Problem Definition

1.1 Problem Description

Consider a HEB 340 profile heated on four sides by the standard fire curve ISO 834.

Determine the temperature after 30 minutes if the profile is unprotected, and the required gypsum-board encasement thickness for R90 if the critical steel temperature is 598.5°C.

1.2 Extracted Information from Figure

The original problem statement does not contain a problem figure. The nomograms and temperature-development plots used in the solution are retained at their calculation stages in Section 2; no graphical calculation result is pre-assigned here.

1.3 Additional Input Data

Use hollow gypsum-board encasement, heated on all four sides. (This information is required because the protection arrangement is needed to establish the appropriate protected-section factor consistently.)

The gypsum-board thermal conductivity is 0.20 W/(mK), specific heat is 1700 J/(kgK), and density is 800 kg/m³. (This information is required because the specified protection properties are needed to establish thermal conductance and stored heat consistently.)

For the protection heat-storage correction, use steel specific heat 600 J/(kgK) and density 7850 kg/m³. (This information is required because these parameter presets are needed to evaluate the protection-to-steel heat-capacity ratio consistently.)

2. Reference Solution

2.1 Temperature of the unprotected profile after 30 minutes

According to Reference: EUR 27346 EN, 6.4.1, Equation 6.17, Figure 6.9; EN 1993-1-2,

For a HEB 340 heated on four sides, the exposed-contour section factor is:

A_m/V=105.9 m^(−1).

Section geometry is b=300 mm, h=340 mm and A=17090 mm². The box section factor is:

A_m/V_b=(2b+h)/(A)=(20.300+0.340)/(170.9×10^(−4))=74.9 m^(−1).

k_sh=0.9(A_m/V_b)/(A_m/V)=0.974.9/105.9=0.6365.

Allowing for shadow effects:

k_shA_m/V=0.6365105.9=67.4 m^(−1).

This can also be found directly without first evaluating k_sh:

k_shA_m/V=0.9A_m/V_b=0.974.9=67.4 m^(−1).

Figure 2.1

With this modified section factor, the unprotected-member nomogram gives approximately:

θ_a,30≈730^(∘)C.

This temperature is a graphical solution result, not an additional input.

2.2 Initial gypsum-board thickness

According to Reference: EUR 27346 EN, 6.4.2, Table 6.3 and Figure 6.10,

The protection properties are:

λ_p=0.20 W/mK, c_p=1700 J/kgK, ρ_p=800 kg/m^(3).

For hollow encasement on four sides:

A_p/V=74.9 m^(−1).

Figure 2.2

At 90 minutes and a 598.5°C limit, the nomogram requires approximately:

(λ_p)/(d_p)(A_p)/(V)≤955 W/m^(3)K.

d_p≥(74.90.20)/(955)=0.01569 m≈0.016 m=16 mm.

2.3 Correction for heat stored in the protection

According to Reference: EUR 27346 EN, Equations 6.19, 6.21 and 6.24; ECCS (1983),

The heat-capacity ratio for the initial 16 mm thickness is:

ϕ=(c_pd_pρ_p)/(c_aρ_a)(A_p)/(V)=(17000.01680074.9)/(6007850)=0.346<0.5.

The protection is classified as light. Nevertheless, correct for its stored heat:

(1)/(1+ϕ/2)(λ_p)/(d_p)(A_p)/(V)≤955 W/m^(3)K.

This requires iteration because ϕ depends on d_p:

d_p,new=(A_p/Vλ_p)/(9551+ϕ/2).

Assumed thickness m | Heat-capacity ratio | Updated thickness m

0.0160 | 0.346 | 0.0134

0.0134 | 0.290 | 0.0137

0.0137 | 0.296 | 0.0137

The corrected thickness is approximately 13.7 mm; adopt 14 mm instead of the initial 16 mm. The adopted-thickness saving is 10016−14/16=12.5%.

2.4 Temperature-development curves

Figure 2.4

The curves show the temperature development of the unprotected HEB 340 and the gypsum-board-protected profile under four-sided ISO 834 exposure. The S-shaped part of the unprotected curve between about 700°C and 800°C arises from the peak in steel heat capacity, shown in the source material-property figure. These curves supplement the nomogram method; they are not additional member-resistance checks.

