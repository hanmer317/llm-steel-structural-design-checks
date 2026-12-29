# C039 Bolted cover plate beam splice

**case origin**

Published

**source**

SCI P398

**source example**

Example D.1

**printed pages**

129-140

**pdf pages**

137-148

**design scenario**

Connection

**design type**

Beam-to-beam connections

**structural object**

Connection

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275

**temperature condition**

Ambient

**code parts**

EN 1993-1-1; EN 1993-1-8

**original source code basis**

BS EN 1993-1-1:2005; BS EN 1993-1-8:2005

**original source national annex**

UK National Annexes to BS EN 1993-1-1 and BS EN 1993-1-8

**study basis**

First-generation Eurocodes with UK National Annexes, as specified for the study

**n required checks**

9

**in matched published subset**

Y

**problem description**

1. Problem Definition
1.1 Problem Description
Verify a fixed bolted cover plate splice connecting two S275 457 × 191 × 67 UKB beams. The splice transfers shear, axial compression and major axis bending and must remain non slip at serviceability as a Category B connection. It is near a restraint and carries no additional strut action moment.
At ULS, V_Ed=150 kN, N_Ed=150 kN compression and M_Ed=200 kNm. At SLS, V_Ed,ser=100 kN, N_Ed,ser=100 kN compression and M_Ed,ser=133 kNm.

Figure 1.1
The selected configuration is shown below. Verify this configuration rather than selecting new plates or fasteners.

Figure 1.2
1.2 Extracted Information from Figure
The splice is symmetric about the beam butt joint. Flange cover plates are 180 mm wide, 12 mm thick and 560 mm long. The flange bolt lines have 60 mm plate end distances and 80 mm longitudinal pitches. Each half has three longitudinal rows of two bolts. Two web cover plates are each 410 mm long, 340 mm deep and 10 mm thick. On each side of the joint there are two vertical bolt lines with three bolts each, at 120 mm vertical pitch and 85 mm horizontal pitch. The nearest web bolt line is 70 mm from the joint centreline. The web plates have 50 mm end and upper and lower edge distances. All selected bolts are M20 class 8.8 preloaded bolts.
1.3 Additional Information
The flange and web cover plates are S275. The flange bolt transverse gauge is 120 mm. (This information is required because the plate material and transverse flange bolt layout are needed to evaluate the fixed flange splice consistently.)
Use normal 22 mm holes and threaded shear planes. The flange bolts act in single shear and the web bolts in double shear. Provide Class A friction surfaces with slip factor 0.5. (This information is required because the hole type, shear planes and surface condition are needed to establish bearing shear and slip resistances consistently.)
Distribute axial force by gross web and flange areas and bending moment by their elastic second moments, retaining the web share of moment. The six web bolts on each half share the web actions elastically about their group centroid. (This information is required because the splice force distribution idealisation is needed to establish the component design actions consistently.)
For the flange plate compression check, take the effective buckling length between the nearest cross joint bolt rows as 0.6 times their spacing. (This information is required because the effective length assumption is needed to assess the fixed compression plate consistently.)
The beam is unnotched, and the web bolt group is centred vertically on the beam depth. The 50 mm top, bottom and longitudinal free edge distances describe the two web cover plates. They are not beam-web edge distances. Retain the 70 mm nearest bolt-line distance from the beam butt face and the specified 85 mm horizontal and 120 mm vertical spacings. (This information is required because the beam web and the cover plates require separate bearing dimensions and thicknesses consistently.)

**metadata notes**



**source file**

C039_Documentation.docx

**source as documented**

SCI P398 Joints in Steel Construction Moment Resisting Joints to Eurocode 3

**source publication title**

Joints in Steel Construction: Moment-resisting Joints to Eurocode 3

**source publisher**

The Steel Construction Institute (SCI)