# C110 Steel rod to plate weld arrangements

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 5.3.1 Example 1

**printed pages**

598-602

**pdf pages**

623-627

**design scenario**

Connection

**design type**

Bracing, truss and tension-rod connections

**structural object**

Bracing, truss and tension-rod connections

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275

**temperature condition**

Ambient

**code parts**

Not established from the case problem statement

**original source code basis**

SS EN 1993-1-8:2010 (2016), first-generation EC3 basis; SS EN 1993-1-1 as referenced

**original source national annex**

Singapore National Annex to SS EN 1993-1-8

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

3

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
Verify two fixed weld arrangements joining a steel tension rod to a steel plate under an applied tensile force of 200 kN. Check the rod gross section and the weld arrangements. Option 1 uses an eccentric flare bevel groove weld arrangement. Option 2 uses a slotted rod with four effective longitudinal fillet weld runs.

Figure 1.1
1.2 Extracted Information from Figure
The tension rod diameter is 50 mm. Option 1 places the round rod against the plate surface and uses flare groove welding. The cross-section annotations are 3R/4 and 3R/8, with R the rod radius. Option 2 places a 25 mm thick plate in a longitudinal slot in the rod and uses fillet welds along both sides of the plate. The applied load acts along the rod axis.
1.3 Additional Information
The rod, plate and matching weld metal are S275. (This information is required because the material specification is needed to determine the rod and weld resistances consistently.)
For the welds, use a design action equal to twice the applied tension. (This information is required because the specified weld action amplification is needed to reproduce both weld checks consistently.)
For Option 1, use GMAW and two effective longitudinal weld runs, each 150 mm long. Take the eccentricity of the amplified action as one rod radius. (This information is required because the welding process, fixed length, number of runs and load eccentricity are needed to establish the effective weld geometry and actions consistently.)
For Option 1, take the angle between the transverse resultant and the effective throat plane as 45 degrees. (This information is required because this geometric idealisation is needed to resolve the directional weld stresses consistently.)
For Option 2, use four effective longitudinal weld runs, each 100 mm long with 5 mm effective throat. Treat the layout as symmetric about the plate. (This information is required because the fixed weld dimensions and symmetry are needed to verify the selected arrangement consistently.)
For the fixed Option 1 detail, credit the conservative effective throat a=3R/8 specified by the worked-example model. This is an assigned minimum effective throat for checking; qualifying a welding procedure to achieve it is outside the task. The specified rod design yield strength is 275 N/mm². (This information is required because the credited effective throat and supplied rod property fix the source model without requiring an unsupported generic AWS inference consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C110_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)