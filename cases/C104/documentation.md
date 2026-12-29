> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

Steel Building Design: Worked Examples - Open Sections; Example 1; printed pages 3–8; PDF pages 11–16

C104 Documentation

0. Case Information

Case ID: C104

Title: Choosing a steel sub-grade

Source: SCI P364 Steel Building Design Worked Examples Open Sections

Worked Example: Example 1

Source pages: Printed pp. 3–8; PDF pp. 11–16

1. Problem Definition

1.1 Problem Description

An exposed steel structure is proposed with:

S355 steel to BS EN 10025-2:2004;

the beams welded to the column flange, as shown in Figure 1.1;

the elements are hot rolled sections and the thickest parts are 31.4 mm (column flange) and 19.6 mm (beam flange);

the maximum tensile stress in the beam flange of 175 N/mm²;

there is no tensile stress in the column.

Choose appropriate sub-grades to avoid brittle fracture.

References are to BS EN 1993-1-10:2005 including its National Annex unless otherwise stated.

Figure 1.1

BS EN 1993-1-10 presents a table with limiting thicknesses for different steel sub-grades with different stress levels for a range of reference temperatures. Six variables are used in the expression given to determine the required reference temperature that should be considered. The UK National Annex presents a modified table for a single stress level, with an adjustment to reference temperature for actual stress level.

The UK National Annex also refers to Non Contradictory Complimentary Information (NCCI) given in Published Document PD 6695-1-10:2009 for further guidance.

The procedure for determining the maximum thickness values for steelwork in buildings is given in 2.2 of PD 6695-1-10, with reference to Tables 2 and 3 in that document. That guidance is used in this example.

1.2 Extracted Information from Figure

The beam flanges are welded to the column flange. Stiffeners are present in the column at the beam-flange levels. The tensile force N_Ed acts away from the column along the upper beam flange.

1.3 Additional Input Data

The beam is a 457 × 191 × 98 UKB and the column is a 305 × 305 × 198 UKC. (This information is required because the section designations are needed to obtain the member dimensions consistently.)

The fillet-weld leg length is 12 mm. (This information is required because the weld size is needed to determine the attachment dimensions consistently.)

The design stresses are those due to G_k and Q_k1. (This information is required because the stress combination is needed to assess brittle fracture consistently.)

There are no areas of gross stress concentration on the beam flange. (This information is required because the stress-concentration condition is needed to determine the temperature adjustment consistently.)

There is no radiation loss at the joint. (This information is required because the radiation condition is needed to determine the temperature adjustment consistently.)

The strain rate equals the reference strain rate. (This information is required because the strain-rate condition is needed to determine the temperature adjustment consistently.)

There is no cold forming. (This information is required because the forming condition is needed to determine the temperature adjustment consistently.)

2. Reference Solution

2.1 Scope and design procedure

Determine the maximum permitted steel thicknesses using the procedure in 2.2 of PD 6695-1-10 and Tables 2 and 3 of that document.

2.2 Design combination and value of actions

According to Reference: BS EN 1993-1-10, Equation 2.1,

According to BS EN 1993-1-10 the design condition should consider the following combination of actions:

AT_Ed+G_k+ψ_1Q_k1+∑ψ_2,iQ_k,i.

In which T_Ed is the reference temperature. For buildings the value of T_Ed for exposed steelwork is given by the UK National Annex to BS EN 1993-1-1 as −15°C.

According to Reference: BS EN 1993-1-1, NA.2.6 ,

For this example the values of stress in the column and the beam are those due to G_k and Q_k1.

Beam: σ_Ed=±175 N/mm^(2) in the flanges.

Column: σ_Ed is compressive in all parts of the column cross-section.

2.3 Joint details

2.3.1 Section properties

457 × 191 × 98 UKB. From section property tables:

According to Reference: SCI P363,

h=467.2 mm, b=192.8 mm, t_w=11.4 mm, t_f=19.6 mm.

305 × 305 × 198 UKC. From section property tables:

h=339.9 mm, b=314.5 mm, t_w=19.1 mm, t_f=31.4 mm.

For buildings that will be built in the UK, the nominal values of the yield strength (f_y) and the ultimate strength (f_u) for structural steel should be those obtained from the product standard. Where a range is given, the lowest nominal value should be used.

According to Reference: BS EN 1993-1-1, NA.2.4; BS EN 10025-2, Table 7,

For S355 steel and 16 mm<t≤40 mm,

f_y=R_eH=345 N/mm^(2).

2.3.2 Welds

Fillet weld leg length 12 mm.

For the beam flange, the dimensions of the fillet weld to consider are:

Attachment ‘length of weld’: not applicable.

Attachment ‘width of weld’: 192.8 mm (width of beam).

Figure 2.3.1

For the column flange the dimensions of the fillet weld at the edges of the flange that need to be considered are:

Attachment ‘length of weld’: 43.6 mm (beam flange thickness + 2 welds).

Attachment ‘width of weld’: 295 mm.

Figure 2.3.2

Note: The weld dimensions are as defined in Table NA.1, ‘length of weld’ is measured in the direction of the tensile stress and ‘width of weld’ is measured transverse to the direction of the tensile stress.

Documentation Note: The source uses beam flange thickness 19.6 mm in the problem and section-property data but later writes 19.5 mm in the limiting-thickness comparison, and lists 43.5 mm as flange thickness plus two 12 mm weld legs. The earlier valid thickness 19.6 mm is retained, giving attachment length 43.6 mm. Both table-column classifications and the final S355J0 selections are unchanged. The source also calls the separately listed 295 mm column-side attachment width “width of beam”, which conflicts with the beam width 192.8 mm. The incorrect parenthetical label is removed; the explicitly listed attachment width is retained as a distinct source dimension. The column classification below is controlled by the attachment length less than 150 mm.

2.4 Beam sub-grade

Consider the beam flange.

2.4.1 Classify detail

According to Reference: PD 6695-1-10, 2.2(i); BS EN 1993-1-10, UK National Annex, NA.2.1.1.2 and Table NA.1,

The detail should be classified in terms of ΔT_RD following the guidance given in NA.2.1.1.2 of BS EN 1993-1-10.

The dimension of the welded attachment considered here falls outside of the limits given in Table NA.1 as the length is not applicable. Therefore,

ΔT_RD=0^(∘)C.

According to Reference: PD 6695-1-10, Table 3,

For external steelwork and ΔT_RD=0^(∘)C the detail type is ‘welded – moderate’.

2.4.2 Tensile stress level

According to Reference: PD 6695-1-10, 2.2(ii),

The tensile stress level at the detail is:

(σ_Ed)/(f_yt)=(175)/(345)=0.51.

2.4.3 Initial column in table

According to Reference: PD 6695-1-10, Table 3,

For a ‘welded – moderate’ detail and σ_Ed/f_yt=0.51>0.5, the initial column in the table is ‘Comb 7’.

2.4.4 Adjustment to table column selection

Verify whether the initial table-column selection needs to be altered for the criteria given in Note A to Table 3.

Charpy test temperature: NA.2.1.1.4 of the UK National Annex to BS EN 1993-1-10 gives adjustments to the reference temperature based on the difference between the Charpy test temperature and the minimum steel temperature. These adjustments have been accounted for in the Tables given in PD 6695-1-10.

Gross stress concentration factor (ΔT_Rg): there are no areas of gross stress concentration on the beam flange. Therefore the criterion is met, thus ΔT_Rg=0.

Radiation loss (ΔT_r): there is no radiation loss for the joint considered here. Therefore the criterion is met, thus ΔT_r=0.

Strain rate (ΔT_ε): here the strain rate is not different to the reference strain rate given in BS EN 1993-1-10 (ε=4×10^(−4)/sec). Therefore the criterion is met, thus ΔT_ε=0.

Documentation Note: The strain-rate paragraph cites BS EN 1993-1-5. The material-toughness selection and strain-rate temperature adjustment belong to BS EN 1993-1-10, which is the stated reference basis of this example. The cross-reference is corrected to BS EN 1993-1-10. The source reference strain rate and zero adjustment are retained.

Cold forming (ΔT_ε_cf): the sections considered here are hot rolled, therefore no cold forming is present and the criterion is met, thus ΔT_ε_cf=0.

As all four criteria are met, the table-column selection does not need to be adjusted.

According to Reference: PD 6695-1-10, Table 3,

For S355, ‘welded – moderate’ and σ_Ed/f_yt=0.51, the limiting steel thicknesses are:

JR: 12.5 mm.

J0: 37.5 mm.

12.5 mm<19.6 mm<37.5 mm.

Therefore, an appropriate steel grade for the UKB section is S355J0.

2.5 Column sub-grade

Consider the fillet weld at the edges of the column flange.

2.5.1 Classify detail

According to Reference: BS EN 1993-1-10, UK National Annex, Table NA.1 and NA.2.1.1.2,

The dimensions of the welded attachment considered here fall outside of the limits given in Table NA.1 as ‘length of fillet weld’ = 43.6 mm < 150 mm.

Therefore, ΔT_RD=0^(∘)C.

According to Reference: PD 6695-1-10, Table 3,

For external steelwork and ΔT_RD=0^(∘)C, the detail type is ‘welded – moderate’.

2.5.2 Tensile stress level

According to Reference: PD 6695-1-10, 2.2(ii),

The tensile stress level at the detail is zero as the vertical compression present in the UKC due to vertical actions is greater than the localised tension applied by the beam.

Thus σ_Ed/f_yt<0.

2.5.3 Initial column in table

According to Reference: PD 6695-1-10, Table 3,

For a ‘welded – moderate’ detail and σ_Ed/f_yt=0, the initial column in the table is ‘Comb 4’.

2.5.4 Adjustment to table column selection

Verify whether the initial table-column selection needs to be altered for the criteria given in Note A to Table 3.

Charpy test temperature: no adjustment is required, see Section 2.4.4.

Gross stress concentration factor (ΔT_Rg): as stiffeners are present there are no areas of gross stress concentration on the column flange. Therefore the criterion is met, thus ΔT_Rg=0.

Radiation loss (ΔT_r): as for the beam, ΔT_r=0.

Strain rate (ΔT_ε): as for the beam, ΔT_ε=0.

Cold forming (ΔT_ε_cf): the sections considered here are hot rolled, therefore no cold forming is present and the criterion is met, thus ΔT_ε_cf=0.

As all four criteria are met, the table-column selection does not need to be adjusted.

According to Reference: PD 6695-1-10, Table 3,

For S355, ‘welded – moderate’ and σ_Ed/f_yt=0, the limiting steel thicknesses are:

JR: 22.5 mm.

J0: 67.5 mm.

22.5 mm<31.4 mm<67.5 mm.

Therefore, an appropriate steel grade for the UKC section is S355J0.

Note: If the thickness had required the use of M, N, HL or NL sub-grade, it should be noted the f_y and f_u values may differ slightly from those for sub-grades JR, J2 and J0.

