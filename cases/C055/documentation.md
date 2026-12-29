> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples for Students - In accordance with Eurocodes and the UK National Annexes; Example 06; printed pages 55–59; PDF pages 61–65

C055 Documentation

0. Case Information

Case ID: C055

Title: Roof truss

Source: SCI P387

Worked Example: Example 06

Source pages: Printed pp. 55–59; PDF pp. 61–65

1. Problem Definition

1.1 Problem Description

Design a fully welded hollow-section roof truss for a roof accessible only for normal maintenance and repair. The span is 14 m and the pitch is 15°. The snow load obtained from BS EN 1991-1-3 is less than 0.6 kN/m², so the characteristic imposed roof load is taken from BS EN 1991-1-1 and its National Annex. Hollow sections are used for the tension chord, rafters and internal members. Loads are concentrated at the joints; all joints are assumed pinned in the analysis, so members carry axial forces only.

Unless otherwise stated, references are to BS EN 1993-1-1. The member design and serviceability check are included; connection design is discussed but not worked out.

Figure 1.1

1.2 Extracted Information from Figure

The top-chord joints are A–B–D–G–H and the bottom-chord joints are A–C–E–H. The internal members are BC, CD, DE and EG. The four top-node horizontal panels are each 3500 mm; bottom-chord segments AC and EH are labelled 3751 mm and CE is labelled 6498 mm. The roof slope is 15° and the diagonals CD and DE meet the bottom chord at 30°. Downward nodal loads are F_d at B, D and G, and F_d/2 at A and H.

1.3 Additional Input Data

Characteristic permanent roof loading comprises 0.75 kN/m² roof construction and 0.15 kN/m² services; the characteristic imposed roof load is 0.60 kN/m². (This information is required because the permanent and variable actions are needed to form the ULS and SLS nodal loads consistently.)

The purlin span between trusses is 6 m. (This information is required because the tributary truss spacing is needed to convert roof area loading into nodal forces consistently.)

The maximum permitted vertical deflection is assumed to be span/300. (This information is required because the adopted serviceability criterion is needed to assess the truss deflection consistently.)

For the planar pin-jointed model, provide a pin support at A and a vertical roller support at H, with lateral stability outside the planar model supplied separately. (This information is required because the support idealization is needed to establish a stable axial-force and vertical-deflection model consistently.)

For the member-buckling checks, take the effective buckling length as 1.0 times the joint-to-joint length of each compressed member, with restraint at its end joints in the buckling mode being checked. (This information is required because the member restraint and effective-length assumptions are needed to establish the chord and internal-member buckling resistances consistently.)

2. Reference Solution

2.1 Ultimate limit state actions

According to Reference: BS EN 1991-1-1, Tables 6.9 and 6.10; UK NA.2.10 and Table NA.7; BS EN 1990 UK NA.2.2.3.2, Table NA.A1.2(B), Expression 6.10b,

G_k=0.75+0.15=0.90 kN/m^(2),  Q_k=0.60 kN/m^(2).

γ_G=1.35, γ_Q=1.50, ξ=0.925.

w_Ed=0.9251.350.90+1.500.60=2.02 kN/m^(2).

For 3.5 m between purlins, the loading on a purlin is:

w_p,Ed=2.023.5/cos15^(∘)=7.32 kN/m.

For a 6 m purlin span:

F_d=7.326=43.92 kN.

2.2 Truss analysis

Loads at the five top nodes total 4F_d, giving:

R_A=R_H=2F_d=87.8 kN.

At joint A:

F_ABsin15^(∘)+R_A−F_d/2=0,  F_ABcos15^(∘)+F_AC=0.

F_AB≈−255 kN,  F_AC≈246 kN.

At joint B:

F_BC+F_dcos15^(∘)=0,  F_BD−F_AB−F_dsin15^(∘)=0.

F_BC≈−42 kN,  F_BD≈−243 kN.

At joint C:

F_BCsin75^(∘)+F_CDsin30^(∘)=0.

F_CE−F_AC−F_BCcos75^(∘)+F_CDcos30^(∘)=0.

F_CD≈82 kN,  F_CE≈164 kN.

Negative axial force denotes compression; the remaining half follows by symmetry.

2.3 Partial factors for resistance

According to Reference: BS EN 1993-1-1, 6.1(1), UK NA.2.15,

γ_M0=γ_M1=1.0,  γ_M2=1.25.

2.4 Design of top chords AB, BD, DG and GH

The maximum compression is 255 kN in AB and GH. Try a hot-finished 100 × 100 × 5 SHS in S355.

According to Reference: BS EN 1993-1-1, UK NA.2.4; BS EN 10210-1, Table A.3; SCI P363,

E=210000 N/mm^(2), f_y=355 N/mm^(2), ε=sqrt(235/355)=0.81.

h=b=100 mm, t=5 mm, i_z=38.6 mm, A=1870 mm^(2).

According to Reference: BS EN 1993-1-1, Table 5.2,

c=100−35=85 mm,  c/t=17<42ε≈34.

The section is at least Class 3.

According to Reference: BS EN 1993-1-1, 6.2.4, Equation 6.10,

N_c,Rd=Af_y/γ_M0=1870355/1000=663.85 kN.

N_Ed/N_c,Rd=255/663.85=0.384<1.0.

The compression resistance is adequate.

According to Reference: BS EN 1993-1-1, 6.3.1.3, Equation 6.50,

With the unit effective-length factor declared in Section 1.3:

L_cr=L_AB=3500/cos15^(∘)=3623 mm.

λ_1=πsqrt(E/f_y)=76.4,  λ_z=L_cr/i_z/λ_1=1.23.

According to Reference: BS EN 1993-1-1, Tables 6.1 and 6.2; Equations 6.49 and 6.50,

Use curve a for the hot-finished SHS, with α=0.21:

Φ=0.51+αλ−0.2+λ^(2)≈1.36.

χ=(1)/(Φ+sqrt(Φ^(2)−λ^(2)))≈0.52.

N_b,Rd=χAf_y/γ_M1≈0.521870355/1000=345 kN.

255/345=0.739<1.0.

The 100 × 100 × 5 SHS top chords are satisfactory.

Documentation Note: The source compression-resistance check changes its earlier approximately 663 kN resistance to 633 kN, then reports 0.40. The established product is 663.85 kN and the utilization is 0.384. The subsequent buckling utilization 255/345 is 0.739, not 0.71. Both checks remain satisfactory; the selected sections are unchanged. The variable-action factor is labelled gammaG in the source, corrected here to gammaQ.

2.5 Design of bottom chords AC, CE and EH

Maximum tension is 246 kN in AC and EH. Use the same S355 100 × 100 × 5 SHS. By inspection, the tension resistance equals the cross-section plastic resistance.

According to Reference: BS EN 1993-1-1, 6.2.3, Equation 6.6,

N_pl,Rd=Af_y/γ_M0=663.85 kN>246 kN.

The bottom chords are satisfactory.

2.6 Design of internal members BC, EG, CD and DE

The maximum compression in BC and EG is 42 kN; maximum tension in CD and DE is 82 kN. The maximum compressed-member length is approximately 970 mm. Try S355 70 × 70 × 5 SHS.

According to Reference: SCI P363; BS EN 1993-1-1, 6.2.3 and 6.3.1,

Applying the same member-resistance procedure gives:

N_b,Rd=419 kN L_cr=970 mm,  N_pl,Rd=450 kN.

Both demands are smaller than the corresponding resistances. Select S355 70 × 70 × 5 SHS for all internal members.

2.7 Serviceability limit state

According to Reference: BS EN 1993-1-1 UK NA.2.23,

Suggested deflection limits are provided by the UK National Annex. Check unfactored variable actions, excluding permanent loads:

γ_Q=1.0,  w_SLS=1.00.60=0.60 kN/m^(2).

F_d,SLS=60.603.5/cos15^(∘)=13.044≈13.0 kN.

The assumed allowable deflection is:

δ_lim=14000/300=46.67 mm.

For the stated pin-jointed truss, the elastic apex displacement follows from virtual work:

δ_D=i​(N_in_iL_i)/(EA_i).

Here N_i is the member force under the SLS nodal loads and n_i the member force from a unit downward apex load. Using the drawn geometry and selected sections, the grouped contributions are:

Members | Area mm² | Length mm | SLS force kN | Unit-load force ratio | Total contribution mm

AB, GH | 1870 | 3623.47 | −75.600 | −1.93185 | 2.6952

BD, DG | 1870 | 3623.47 | −72.224 | −1.93185 | 2.5748

AC, EH | 1870 | 3751.29 | 73.024 | 1.86603 | 2.6034

CE | 1870 | 6497.42 | 48.683 | 1.86603 | 1.5030

BC, EG, CD, DE | 1270 | From joint geometry | As equilibrium requires | 0 | 0

δ_D=9.38 mm<46.67 mm.

The deflection is satisfactory.

Documentation Note: The source first establishes Fd,SLS = 13.0 kN but later calls it 13.4 kN, with an unexplained apex displacement of 6.4 mm. The earlier loading controls. A planar pin-jointed stiffness calculation and equivalent unit-load sum, using E = 210000 N/mm², the drawn 15°/30° geometry and selected sections, give 9.38 mm under the unrounded 13.044 kN nodal load, or 9.34 mm under 13.0 kN. The original 6.4 mm is not reproduced by this model and is replaced. The truss still satisfies span/300. This reconstruction supplies the missing displacement derivation rather than treating the original displacement as a prescribed answer.

2.8 Connections

Connection design is not shown, although it is particularly important for hollow-section trusses. Joint resistance depends on joint type, geometry and member forces. Hollow-section joints are unlikely to carry the full member resistance without expensive strengthening, which should be avoided.

Joint resistance should therefore be checked during design so that selected members resist their forces and their joints transfer those forces without strengthening. Hollow-section joint design is covered by BS EN 1993-1-8. No additional worked connection verification is supplied in this example.

