# C112 Stiffened extended fin plate local verification

**case origin**

Published

**source**

BCA-SSSS 2019

**source example**

Section 2.5.1 Example 20

**printed pages**

422-429

**pdf pages**

447-454

**design scenario**

Connection

**design type**

Joints and stiffeners

**structural object**

Joints and stiffeners

**limit state**

ULS

**material type**

Mild steel

**steel grades in problem**

S275; S355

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

4

**in matched published subset**

N

**problem description**

1. Problem Definition
1.1 Problem Description
Check the local effect of a stiffening plate added to an extended fin plate. Assess the fin plate classification, local nominal moment resistance and specified attachment welds for a vertical shear of 100 kN. The required nominal moment criterion is first yield of the elastic L section; report ideal plastic resistance only as supplementary information. Treat this as a fixed detail verification, not a redesign exercise. The bolt group and overall beam resistance are outside this local scope. The fixed revised detail has a 10 mm S275 fin plate and a 12 mm S275 stiffener. The supporting member is an S355 UB 457 × 152 × 67. The fin plate is 290 mm deep with four holes in one vertical line at 60 mm pitch and a 55 mm upper end distance.

Figure 1.1 Revised benchmark nominal section
1.2 Extracted Information from Figure
The nominal L section has a 10 mm thick S275 fin plate and a 12 mm thick S275 stiffener. The stiffener projects 100 mm from the adjacent face of the fin plate. The clear vertical fin-plate leg below the stiffener is 72.4 mm. The two rectangular components meet without overlap.
1.3 Additional Information
The local design shear is 100 kN. Before adding the stiffener, the support to bolt line distance is 137.4 mm. After adding it, the effective support to bolt line distance is 50 mm. (This information is required because the action and support idealisation are needed to classify and load the local fin plate consistently.)
For the nominal moment model, use an L shaped section made of a 100 mm wide stiffener and the adjoining fin plate portion. The clear fin plate leg below the stiffener is 72.4 mm. The rectangles meet without overlap. (This information is required because the local section idealisation and clear dimension are needed to derive its properties consistently.)
Use a 290 mm effective weld between the stiffener and fin plate, and two 100 mm effective attachment welds to the primary beam separated vertically by 446 mm. All have 8 mm leg length, 5.6 mm effective throat and matching S275 weld metal. The internal side weld is inaccessible and is not counted. For the primary attachment model, the two equal runs share the direct shear equally, and the nominal moment arm equals the stiffener projection. (This information is required because the fixed accessible weld geometry is needed to evaluate force transfer consistently.)

**metadata notes**

Code parts require source review. Outside the original 100-case metadata map; fields extracted from the case documentation. Limit state and temperature inferred from documented task content.

**source file**

C112_Documentation.docx

**source as documented**

BCA SSSS Design Guide for Buildable Steel Connections 2019

**source publication title**

Design Guide for Buildable Steel Connections – Bolted and Welded Connections to SS EN 1993-1-8

**source publisher**

Building and Construction Authority (BCA), Singapore + Singapore Structural Steel Society (SSSS)