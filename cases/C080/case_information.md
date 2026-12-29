# C080 Column fire resistance

**case origin**

Published

**source**

EUR 27346 EN

**source example**

Section 6.5.4 Example 2

**printed pages**

361–364

**pdf pages**

377–380

**design scenario**

Member

**design type**

Columns

**structural object**

Column

**limit state**

ULS (fire)

**material type**

Mild steel

**steel grades in problem**

S355

**temperature condition**

Fire

**code parts**

EN 1991-1-2; EN 1993-1-2

**original source code basis**

Not separately established

**original source national annex**

Not separately established

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

5

**in matched published subset**

Y

**problem description**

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

**metadata notes**



**source file**

C080_Documentation.docx

**source as documented**

EUR 27346 EN

**source publication title**

EUR 27346 EN

**source publisher**

Not separately established