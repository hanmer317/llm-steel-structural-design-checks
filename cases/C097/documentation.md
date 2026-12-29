> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples; Design Example 10; printed pages 169–176; PDF pages 177–184

C097 Documentation

0. Case Information

Case ID: C097

Title: Axially loaded column in fire with eccentric loading

Source: Structural Stainless Steel Manual 3rd Ed

Worked Example: Design Example 10

Source pages: Printed pp. 169–176; PDF pp. 177–184

1. Problem Definition

1.1 Problem Description

Design an unprotected rectangular hollow section subject to axial load and bending for 30 minutes fire resistance.

The column length is 2.7 m. The end reaction of a floor beam applies axial load at an eccentricity of 90 mm from the narrow face of the column.

Fixed-design verification target: a 100 × 50 × 6 mm RHS in stainless steel grade 1.4401. The original trial-section selection remains in Section 2.

Figure 1.1

1.2 Extracted Information from Figure

The floor beam loads the column at its upper end. The RHS has depth h in the eccentricity direction and width b across its narrow face. The load point lies 90 mm outside the narrow face, along the section-depth direction. The member height is 2.7 m. The elevation depicts a hinged base.

1.3 Additional Input Data

The characteristic permanent and variable axial actions are 6 kN and 7 kN respectively. (This information is required because the characteristic actions are needed to form the ambient and fire design combinations consistently.)

The initial steel temperature is 20°C. (This information is required because the initial temperature is needed to start the thermal calculation consistently.)

The resultant emissivity is 0.2 and the configuration factor is 1.0. (This information is required because the radiative boundary conditions are needed to determine the net heat flux consistently.)

For the fire action combination, conservatively preset ψ_1,1=1.0. (This information is required because the combination-factor preset is needed to establish the fire design actions consistently.)

For the ambient interaction check, conservatively preset k_y=1.2. (This information is required because the interaction-factor preset is needed to reproduce the adopted ambient buckling interaction check consistently.)

For thermal analysis, assume a uniform steel temperature and exposure to the standard nominal temperature–time curve. (This information is required because the heating and temperature-distribution assumptions are needed to establish the thermal model consistently.)

Use a convective heat-transfer coefficient of 25 W/(m²K) and steel density of 7850 kg/m³ in the thermal model. (This information is required because the thermal parameter presets are needed to calculate the steel temperature history consistently.)

Use a 2-second time step for the thermal calculation. (This information is required because the integration-step preset is needed to reproduce the thermal calculation procedure consistently.)

For the structural verification model, take the column base as pinned, as depicted, and assume that the upper end is restrained against lateral translation. The eccentric load at the upper end produces a first-order end moment, with zero moment at the pinned base. (This information is required because the support and lateral-restraint assumptions are needed to establish the buckling length and end-moment distribution consistently.)

2. Reference Solution

2.1 Actions and load combinations

The centroidal eccentricity is 90 mm plus half the section depth, introducing major-axis bending. The unfactored permanent and variable actions are 6 kN and 7 kN. Check LC1 at ULS and LC2 at 30 minutes in fire.

According to Reference: Design Manual for Structural Stainless Steel, Equation 2.3 and Section 2.3.2,

LC1: j​γ_G,jG_k,j+γ_Q,1Q_k,1,  γ_G=1.35, γ_Q=1.5.

LC2: j​γ_GA,jG_k,j+ψ_1,1Q_k,1,  γ_GA=1.0.

EN 1990 and its NA give ψ_1,1; this example conservatively adopts 1.0.

2.2 Design at ULS LC1

N_Ed=1.356+1.57=18.6 kN.

Try a 100 × 50 × 6 RHS.

M_y,Ed=18.60.09+0.10/2=2.60 kNm.

2.2.1 Material and cross-section properties

According to Reference: Design Manual for Structural Stainless Steel, Table 3.1 and Section 3.2.4,

Use grade 1.4401; take 0.2% proof stress as yield strength.

f_y=220, f_u=530, E=200000, G=76900 N/mm^(2).

For the 100 × 50 × 6 RHS:

W_el,y=32.58×10^(3), W_pl,y=43.75×10^(3) mm^(3).

A_g=1500 mm^(2), i_y=32.9, i_z=19.1, t=6 mm.

2.2.2 Classification

According to Reference: Design Manual for Structural Stainless Steel, Table 4.2,

ε=1.01,  c=h−2t=100−12=88 mm.

c/t=88/6=14.7<25.7ε=25.96.

The compressed web is Class 1; the shorter flange is also Class 1 by inspection. The section is Class 1.

2.2.3 Partial factors

According to Reference: Design Manual for Structural Stainless Steel, Table 2.1,

γ_M0=γ_M1=1.1 for LC1.

2.2.4 Axial buckling resistance

According to Reference: Design Manual for Structural Stainless Steel, 5.3.3, Equations 5.2a–5.5a,

N_b,z,Rd=(χ_zA_gf_y)/(γ_M1), χ=(1)/(ϕ+sqrt(ϕ^(2)−λ^(2)))≤1.

ϕ=0.51+αλ−λ_0+λ^(2),  λ_z=(L_cr)/(i_zπ)sqrt(f_y/E).

Conservatively take buckling length equal to the member length, L_cr=2700 mm.

λ_z=(2700)/(19.1π)sqrt(220/200000)=1.492.

According to Reference: Design Manual for Structural Stainless Steel, Table 5.1,

For hollow-section flexural buckling, α=0.49 and λ_0=0.40.

ϕ_z=0.51+0.491.492−0.4+1.492^(2)=1.881.

χ_z=(1)/(1.881+sqrt(1.881^(2)−1.492^(2)))=0.3305.

N_b,z,Rd=(0.33051500220)/(1.1)10^(−3)=99.15 kN>18.6 kN.

According to Reference: Design Manual for Structural Stainless Steel, 5.3.1,

Torsional buckling is not critical for an RHS with h/b=2. Axial buckling resistance is satisfactory.

2.2.5 Axial compression and bending

According to Reference: Design Manual for Structural Stainless Steel, 4.7.6; prEN 1993-1-3, 6.1.9,

(N_Ed)/(N_c,Rd)+(M_y,Ed+N_Ede_Ny)/(M_c,y,Rd)+(M_z,Ed+N_Ede_Nz)/(M_c,z,Rd)≤1.

N_c,Rd=(A_gf_y)/(γ_M0)=(1500220)/(1.1)10^(−3)=300 kN.

Symmetry gives e_Ny=e_Nz=0 and M_z,Ed=0.

M_c,y,Rd=(W_pl,yf_y)/(γ_M0)=(43.75×10^(3)220)/(1.1)10^(−6)=8.75 kNm.

(18.6)/(300)+(2.60)/(8.75)=0.062+0.297=0.359<1.0.

Cross-sectional resistance is satisfactory.

According to Reference: Design Manual for Structural Stainless Steel, 5.5.2, Equation 5.40,

(N_Ed)/(N_b,Rd_min)+k_y(M_y,Ed+N_Ede_Ny)/(β_W,yW_pl,yf_y/γ_M1)≤1.

For Class 1, β_W,y=1.0.

k_y=1+2λ_y−0.5(N_Ed)/(N_b,Rd,y), 1.2≤k_y≤1.2+2(N_Ed)/(N_b,Rd,y).

Determine major-axis buckling with the same method:

λ_y=(2700)/(32.9π)sqrt(220/200000)=0.866.

ϕ_y=0.51+0.490.866−0.4+0.866^(2)=0.989.

χ_y=(1)/(0.989+sqrt(0.989^(2)−0.866^(2)))=0.682.

N_b,Rd,y=(0.6821500220)/(1.1)10^(−3)=204.6 kN.

k_y=1+20.866−0.5(18.6)/(204.6)=1.07<1.2, adopt k_y=1.2.

(18.6)/(99.15)+1.2(2.60×10^(6))/(1.043.75×10^(3)220/1.1)=0.188+0.357=0.544<1.0.

Documentation Note: The source final LC1 buckling-interaction line includes ky = 1.2 in its displayed formula but reports the bending contribution as 0.297, omitting that multiplier from the arithmetic. Including it gives about 0.357 and total 0.544 instead of 0.485. The earlier valid ky = 1.2 is retained; the member still satisfies the LC1 interaction check.

The member is satisfactory for combined axial load and uniaxial moment under LC1.

2.3 Design at fire limit state LC2

N_fi,Ed=1.06+1.07=13.0 kN.

M_y,fi,Ed=13.00.09+0.05=1.82 kNm.

2.3.1 Steel temperature after 30 minutes

According to Reference: Design Manual for Structural Stainless Steel, 7.4.7, Equations 7.34–7.38,

The section is unprotected and its temperature is uniform. For a time increment:

Δθ_a,t=(A_m/V)/(c_aρ_a)h_net,dΔt.

h_net,d=h_net,c+h_net,r,  h_net,c=α_cθ_g−θ_a.

θ_g=20+345log_108t+1,  t in minutes.

h_net,r=ϕε_res5.67×10^(−8)θ_g+273^(4)−θ_a+273^(4).

Here θ_g is gas temperature and θ_a the member surface temperature. Initial inputs are:

A_m/V=200 m^(−1), α_c=25 W/m^(2)K, θ_a,0=20^(∘)C.

ε_res=0.2, ρ_a=7850 kg/m^(3), ϕ=1.0.

According to Reference: Design Manual for Structural Stainless Steel, Equation 7.4,

c_a=450+0.28θ_a−2.91×10^(−4)θ_a^(2)+1.34×10^(−7)θ_a^(3) J/kgK.

Use Δt=2 seconds. The formulae and initial data were coded in an Excel spreadsheet; the resulting steel temperature after 30 minutes is:

θ_a=811^(∘)C.

Documentation Note: An independent explicit 2-second time-step calculation using the displayed heat-flux and heat-capacity equations gives approximately 810°C at 30 minutes (809.7–809.9°C depending on whether gas temperature is sampled at the beginning or end of each step). The original spreadsheet algorithm is not supplied. Its reported 811°C and corresponding rounded interpolation factors are retained for the following reference calculation; this small numerical difference is not represented as an additional known input.

2.3.2 Mechanical properties at elevated temperature

Required retention factors are k_E,θ=E_θ/E, k_0.2proof,θ=f_0.2proof,θ/f_y, and k_u,θ=f_u,θ/f_u.

According to Reference: Design Manual for Structural Stainless Steel, Equation 7.1 and Table 7.1,

f_2,θ=f_0.2proof,θ+g_2,θf_u,θ−f_0.2proof,θ.

Linear interpolation at 811°C gives:

k_0.2proof,θ=0.377, k_u,θ=0.322, k_E,θ=0.610, g_2,θ=0.353.

f_2,θ=0.377220+0.3530.322530−0.377220=113.9 N/mm^(2).

k_2,θ=113.9/220=0.518.

According to Reference: Design Manual for Structural Stainless Steel, 7.1,

γ_M,fi=1.0.

2.3.3 Fire buckling resistance

According to Reference: Design Manual for Structural Stainless Steel, 7.4.3, Equations 7.8 and 7.10–7.12,

N_b,fi,t,Rd=(χ_z,fiA_gk_0.2proof,θf_y)/(γ_M,fi).

χ_fi=(1)/(ϕ_θ+sqrt(ϕ_θ^(2)−λ_θ^(2)))≤1.

ϕ_θ=0.51+αλ_θ−λ_0+λ_θ^(2).

λ_z,θ=λ_zsqrt(k_0.2proof,θ/k_E,θ)=1.492sqrt(0.377/0.610)=1.173.

For the hollow section, α=0.49, λ_0=0.4.

ϕ_z,θ=0.51+0.491.173−0.4+1.173^(2)=1.377.

χ_z,fi=(1)/(1.377+sqrt(1.377^(2)−1.173^(2)))=0.477.

N_b,fi,t,Rd=(0.47715000.377220)/(1.0)10^(−3)=59.3 kN>13.0 kN.

Fire buckling resistance is satisfactory.

2.3.4 Axial compression and bending in fire

According to Reference: Design Manual for Structural Stainless Steel, Equations 7.24, 7.28 and 7.29,

For Class 1:

(N_fi,Ed)/(χ_min,fiA_gk_0.2proof,θf_y/γ_M,fi)+(k_yM_y,fi,Ed)/(M_y,fi,θ,Rd)+(k_zM_z,fi,Ed)/(M_z,fi,θ,Rd)≤1.

k_y=1−(μ_yN_fi,Ed)/(χ_y,fiA_gk_0.2proof,θf_y/γ_M,fi)≤3.

μ_y=1.2β_M,y−3λ_y,θ+0.44β_M,y−0.29≤0.8.

λ_y,θ=0.866sqrt(0.377/0.610)=0.681.

According to Reference: Design Manual for Structural Stainless Steel, Table 7.3,

With the pinned base and laterally restrained upper end stated in Section 1.3, the first-order end moments are M_top=M_y,fi,Ed=1.82 kNm and M_base=0. The resulting linear triangular moment diagram gives ψ=0, so Table 7.3 gives β_M=1.8−0.7ψ=1.8.

Documentation Note: The original problem drawing depicts a pinned base, but the later reference calculation states a fixed base. The initial drawing is retained as the governing support information. The structural model uses a pinned base and explicitly assumes lateral restraint at the upper end. The top eccentric-load moment and zero base moment give a triangular first-order moment diagram, so psi = 0 and betaM = 1.8 remain valid under Table 7.3. With the stated non-sway restraint model and Lcr = 2700 mm, the subsequent slenderness, interaction coefficient and utilization of approximately 0.587 are unchanged. The upper-end lateral restraint is a declared analysis assumption, not information extracted from the drawing.

μ_y=1.21.8−30.681+0.441.8−0.29=−0.070.

ϕ_y,θ=0.51+0.490.681−0.4+0.681^(2)=0.801.

χ_y,fi=(1)/(0.801+sqrt(0.801^(2)−0.681^(2)))=0.818.

k_y=1−(−0.07013.0×10^(3))/(0.81815000.377220/1.0)=1.009<3.0.

According to Reference: Design Manual for Structural Stainless Steel, Equation 7.13,

M_y,fi,θ,Rd=k_2,θ(γ_M0)/(γ_M,fi)M_Rd=0.518(1.1)/(1.0)8.75=4.99 kNm.

(13.0×10^(3))/(0.47715000.377220/1.0)+(1.0091.82)/(4.99)≈0.219+0.368=0.587<1.0.

The section is satisfactory in fire for combined axial load and bending.

