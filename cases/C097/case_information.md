# C097 Axially loaded column in fire with eccentric loading

**case origin**

Published

**source**

Stainless Manual 3rd ed.

**source example**

Design Example 10

**printed pages**

169–176

**pdf pages**

177–184

**design scenario**

Member

**design type**

Columns

**structural object**

Column

**limit state**

ULS

**material type**

Stainless steel

**steel grades in problem**

1.4401

**temperature condition**

Ambient + Fire

**code parts**

EN 1990; EN 1991-1-2; EN 1993-1-2; EN 1993-1-4

**original source code basis**

Design Manual for Structural Stainless Steel, 3rd ed. (2006); first-generation EC3 basis; applicable EN/prEN Parts as cited in each example

**original source national annex**

Source-specific recommended/assumed values; no single National Annex stated in the example sheets

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

5

**in matched published subset**

Y

**problem description**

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

**metadata notes**



**source file**

C097_Documentation.docx

**source as documented**

Structural Stainless Steel Manual 3rd Ed

**source publication title**

Design Manual for Structural Stainless Steel, 3rd Edition – Part II Design Examples

**source publisher**

Euro Inox / The Steel Construction Institute (SCI)