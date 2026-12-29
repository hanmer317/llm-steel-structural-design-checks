[p1] Structural Design Verification Logic Batch 1

[p2] Ten worked solutions in English

[p3] This document contains the first ten worked solutions, ordered by case number across the two supplied Logic Level task files. Each solution identifies the adopted verification route, the numerical calculations and the engineering conclusion. The calculations use first-generation Eurocodes, the relevant UK National Annexes and the SCI guidance identified below.

[p4] Source task files: ACC_24_Logic_Level_Task_Prompts.docx and ACC_26_Logic_Level_Task_Prompts.docx.

[p5] Common calculation basis

[p6] Section properties are taken consistently from SCI P363, 2015 reprint, Tables B-4/B-5 and B-8/B-9 [5]. Dimensions are in millimetres unless stated otherwise. Forces and moments marked as ULS design values are used directly, without applying load factors again.

[p7] The common elastic constants and member resistance factors are [2, 7]:

[p10] Steel strengths follow BS EN 1993-1-1 Section 3.2.1, UK NA.2.4 and BS EN 10025-2 [2, 7]. In particular, the S275 section with a 17.3 mm flange uses , and the S355 section with a 17.5 mm flange uses . The tying-specific factors are stated in C017.

[p11] Classification and shear

[p12] Use BS EN 1993-1-1 Table 5.2 [2], with:

[p14] For a rolled I or H section carrying shear parallel to its web, Sections 6.2.6 and 6.2.8 give:

[p16] The area is not less than , where  and  under the UK NA to BS EN 1993-1-5, NA.2.4. A separate shear-buckling resistance calculation is unnecessary where  [3, 12]. Where , bending resistance need not be reduced for shear.

[p17] Compression buckling

[p18] BS EN 1993-1-1 Sections 6.3.1.1 to 6.3.1.4 and Tables 6.1 and 6.2 [2] are used. For each flexural mode:

[p23] For doubly symmetric sections, the independent torsional mode is checked using:

[p25] The torsional reduction curve is selected in accordance with Section 6.3.1.4. Curve a has , curve b has  and curve c has .

[p26] Lateral torsional buckling

[p27] The adopted elastic critical moment is the SCI P360 Equation (2.13) form [6]:

[p29] The resistance follows BS EN 1993-1-1 Section 6.3.2.3 and UK NA.2.17 [2, 6, 7]:

[p34] Use  for Class 1 and 2 sections, and  for Class 3. The rolled-section parameters are  and . The optional enhancement through the  factor is conservatively omitted. UK NA.2.17 selects curve b for , curve c for  and curve d for .

[p35] Combined compression and bending

[p36] Where used, select Annex B Method 2, permitted by UK NA.2.21 [2]. Both member interaction expressions are checked:

[p39] These are Equations (6.61) and (6.62). Class 1 and 2 sections use plastic moment properties, while Class 3 sections use elastic properties. Each case states its moment factors, restraint interpretation and selected interaction branches.

[p40] C001 Beam restrained at the bottom flange only

[p41] Verification route and interpretation

[p42] Check classification, cross-section resistance and lateral torsional buckling. Use SCI P360 Section 3.3 [6] for positively connected bottom flanges. Treat the suspended-load case as normal loading, conservatively ignoring its stabilizing benefit. The top-flange load is covered by the increased effective length; no additional load-height reduction is applied.

[p43] The section is a 305 × 165 × 46 UKB in S275. The supplied design load of 55 kN already includes the self-weight allowance. The support spacing is 7 m.

[p44] Section properties

[p49] Classification

[p50] Under BS EN 1993-1-1 Table 5.2 [2]:

[p54] The section is Class 1 in major-axis bending.

[p55] Actions and cross section resistance

[p57] Under Sections 6.2.5 and 6.2.6 [2]:

[p61] Since , no bending reduction for shear is required under Section 6.2.8. The shear-buckling screening ratio is .

[p62] Lateral torsional buckling

[p63] Use  for a central point load, from SCI P362 Table 6.4 [7]. Since , use LTB curve b with .

[p64] SCI P360 Section 3.3 gives the following effective lengths for the positive bottom-flange connection [6]:

[p67] Substitution into the common critical-moment and resistance equations gives:

[p68] For example, the first slenderness is , and its resistance is . The second resistance is .

[p69] Conclusion. The beam passes the suspended-load case. The top-flange-load case does not satisfy the adopted buckling verification.

[p70] C005 Fully restrained beam with concentrated and distributed loads

[p71] Verification route

[p72] Use BS EN 1990 Equation (6.10) [1], then check classification, bending, shear, transverse web resistance and variable-action deflection. Equation (6.10) is an accepted conservative alternative to the paired Equations (6.10a) and (6.10b). Treat the dependent variable loads as one simultaneous leading action.

[p73] The section is a 533 × 210 × 92 UKB in S275, fully restrained laterally, spanning 6500 mm.

[p74] Section properties and design actions

[p82] Classification and cross section checks

[p83] Under Table 5.2 [2]:

[p85] The section is Class 1 in bending.

[p90] No bending reduction for shear is required. LTB is prevented by the specified continuous lateral restraint.

[p91] For shear buckling, use  under UK NA.2.4 to BS EN 1993-1-5 [3, 12]:

[p93] Transverse web resistance

[p94] Use BS EN 1993-1-5 Sections 6.2 to 6.6 [3], with the competing loaded-length checks described in SCI P363 explanatory note 9.1 [5]. There are no longitudinal stiffeners.

[p99] Both calculated slendernesses below exceed 0.5, confirming the nonzero  branch.

[p100] End supports

[p101] The specified stiff bearing length is  and end distance is .

[p105] The competing effective loaded lengths are:

[p109] Thus :

[p112] Central point load

[p113] The specified stiff bearing length is . Adopt the conservative long-panel value .

[p118] For transverse force acting with compression-flange bending, Section 7.2 gives:

[p120] The flange-induced web-buckling check in Section 8 also passes:

[p122] Serviceability

[p123] Use only the specified variable actions, consistent with the construction-stage information and the stated limit. BS EN 1993-1-1 UK NA.2.23 and SCI P362 Section 7.2 give the relevant variable-action deflection basis [2, 7].

[p127] Conclusion. The beam passes bending, shear, transverse web resistance and the specified deflection limit.

[p128] C007 Beam restrained at the supports and load points

[p129] Verification route and interpretation

[p130] Use Equation (6.10) [1], verify cross-section resistance, then check each 3 m restraint interval for LTB. Adopt effective fork restraint at the specified restraint locations, free warping and . Treat the secondary-beam web connections as non-destabilizing load introduction.

[p131] The section is a 457 × 191 × 82 UKB in S275. The beam spans 9 m, with B and C at 3 m and 6 m respectively.

[p132] Section properties

[p137] Actions and analysis

[p145] The shear changes from positive to negative at B, so the maximum design moment is 396.45 kNm.

[p146] Classification and cross section checks

[p147] Under Table 5.2 [2]:

[p149] The section is Class 1 in bending.

[p154] No shear reduction of bending resistance is required. Also, , so shear buckling does not govern [3, 12].

[p155] Lateral torsional buckling

[p156] Adopt  conservatively for every segment, as permitted by SCI P360 Section 2.4 [6]. Since , use curve c with .

[p157] For , the common critical-moment equation gives:

[p162] Serviceability

[p163] Superpose the simply supported beam deflections from 60 kN at  and 30 kN at .

[p164] For a point load  at distance  from the left support, with :

[p166] For , use the symmetric expression:

[p168] Between B and C, differentiating the combined deflection gives:

[p170] At this position:

[p172] This is below both  and , the usual UK suggested limits for brittle-finish and other beams respectively [2, UK NA.2.23; 7, Table 7.1]. The finish category is not identified in the prompt.

[p173] Conclusion. The beam passes the member strength checks and both quoted deflection criteria. Local connection resistance requires the connection dimensions, which are not supplied.

[p174] C009 Combined bending and eccentric torsion

[p175] Verification route and interpretation

[p176] Use the prescribed simplified flange-couple model. Distribute the applied torque through opposing lateral forces in the flanges, ignoring St Venant resistance in that distribution. Then apply BS EN 1993-1-1 Section 6.3.3 with  [2]. Retain the supplied torsional end restraints and free warping. A separate rigorous torsional analysis and vertical deflection calculation are outside the stated task.

[p177] The section is a 254 × 254 × 89 UKC in S275, spanning 4 m. The variable point load acts at mid-span, 75 mm from the web centreline, at bottom-flange level.

[p178] Section properties

[p184] Since , use  [2, UK NA.2.4; 7, Table 4.1]. The flange ratio is ; the web is also Class 1 in bending. Adopt Class 1.

[p185] Design actions

[p190] Simplified torsional action

[p191] The flange-centroid spacing is:

[p193] The opposing lateral point force in each flange is:

[p195] The maximum lateral bending moment in each flange is:

[p197] One flange has approximately half the whole-section minor-axis modulus. Therefore the equivalent whole-section flange-bending demand is:

[p199] Cross section and shear checks

[p202] A conservative elastic normal-stress check gives:

[p204] The flange shear associated with the lateral couple is:

[p207] For vertical shear:

[p210] The shear-buckling screening ratio is  [3, 12].

[p211] Member stability

[p212] Use the standard elastic critical-moment calculation for major-axis stability, taking  conservatively and ignoring the stabilizing bottom-flange load height. Since , use curve b.

[p215] For Annex B Method 2, conservatively take all equivalent uniform moment factors as 1.0. With zero axial force:

[p217] Equations (6.61) and (6.62) become:

[p220] Conclusion. The beam passes the prescribed simplified combined bending-and-torsion assessment.

[p221] C011 Pin ended column without intermediate restraint

[p222] Verification route and section properties

[p223] Check classification, cross-section compression, flexural buckling about both axes and torsional buckling [2]. The section is a 356 × 368 × 129 UKC in S355, with a design compression force of 3500 kN and a length of 6000 mm.

[p227] Use  because  [2, UK NA.2.4; 7, Table 4.1].

[p228] Classification and cross section resistance

[p231] The flange is Class 3.

[p233] The web is Class 2. The complete section is therefore Class 3.

[p235] Buckling

[p236] Adopt , with free warping at the pins. Since  and , Table 6.2 gives curve b about y and curve c about z. Use curve c for the torsional check under Section 6.3.1.4.

[p241] Applying the common compression-buckling equations:

[p243] Conclusion. The column is adequate. Minor-axis flexural buckling governs.

[p244] C012 Column with a mid height restraint

[p245] Verification route and restraint interpretation

[p246] Use the specified restraint directions:

[p248] The tie does not reduce the major-axis buckling length. Check classification, cross-section compression and all three independent buckling modes [2].

[p249] The section is a 305 × 305 × 97 UKC in S275, carrying a ULS compression force of 2850 kN.

[p250] Section properties and classification

[p256] The section is Class 2 under Table 5.2 [2].

[p257] Cross section resistance and buckling

[p259] Use curves b and c for major- and minor-axis buckling respectively, and curve c for torsional buckling.

[p265] Conclusion. The column is adequate with the specified tie. Minor-axis flexural buckling governs.

[p266] C013 Column under compression and biaxial bending

[p267] Verification route

[p268] Check the cross-section, both flexural buckling modes, torsional buckling, LTB and both Section 6.3.3 interaction equations. Select Annex B Method 2, permitted by UK NA.2.21 [2].

[p269] The section is a 203 × 203 × 46 UKC in S275. Use the supplied design force of 590 kN, major-axis moment of 30 kNm and minor-axis moment of 1 kNm. Both moments vary linearly from zero to their peak values.

[p270] Section properties

[p276] Classification and cross section check

[p278] The section is Class 1, including under uniform compression.

[p279] A conservative elastic check at the end carrying both peak moments gives:

[p284] The corresponding end-moment shears are only  and ; they do not require a bending-resistance reduction.

[p285] Compression buckling

[p286] Use  for both axes and torsion, with fork restraint and free warping. Adopt curves b, c and c respectively [2, Table 6.2 and Section 6.3.1.4].

[p287] For example:

[p291] Lateral torsional buckling

[p292] For the linear zero-to-maximum moment diagram, SCI P362 Table 6.4 gives  [7]. Use curve b:

[p295] Interaction factors

[p296] Table B.3 gives:

[p299] Use the torsionally susceptible I/H-section branches in Annex B, Tables B.1 and B.2 [2]:

[p304] Member interaction checks

[p307] Conclusion. The column passes. Equation (6.62) governs, with limited reserve under the adopted properties and restraints.

[p308] C014 Beam column with a midpoint restraint

[p309] Verification route and interpretation

[p310] Use elastic section resistance and Annex B Method 2 [2]. Interpret the end pins as fork restraints with free warping. The midpoint restraint divides the minor-axis and LTB lengths into 3 m segments, while the major-axis buckling length remains 6 m.

[p311] The section is a 457 × 191 × 67 UKB in S355. The supplied ULS actions are a 92 kN mid-span point load, 1.8 kN/m over 6 m, and 1100 kN compression.

[p312] Section properties and actions

[p319] Combined action classification

[p322] The flange ratio is , so the flange is Class 1. For the web:

[p324] The plastic compression fraction is:

[p326] The Class 2 limit from Table 5.2 is:

[p328] Therefore plastic section resistance is not adopted. The elastic web-edge stresses are:

[p332] The Class 3 limit is:

[p334] Use Class 3 properties for the combined member verification. Gross area with elastic section moduli is used for the combined Class 3 member check [2, Table 6.7; 13].

[p335] Cross section and shear

[p340] No shear-buckling calculation or bending reduction for shear is required [2, Sections 6.2.6 and 6.2.8; 3, UK NA.2.4].

[p341] Compression buckling

[p343] Since  and , adopt curve a about y, curve b about z, and curve b for torsion [2, Table 6.2 and Section 6.3.1.4].

[p345] Lateral torsional buckling of either half

[p346] Conservatively use ,  and curve c [2, UK NA.2.17; 6, Section 2.4].

[p350] Interaction factors and checks

[p351] Use , a conservative bound for the central-point-load/UDL moment diagram, and  [2, Table B.3].

[p353] For Class 3, Annex B gives:

[p356] The minor-axis moment is zero, so the  and  terms vanish.

[p359] Conclusion. The beam-column passes the stated member verification. Equation (6.62) governs.

[p360] C015 Lower storey column in simple construction

[p361] Verification route

[p362] Determine nominal moments from eccentric beam reactions, distribute them between adjacent storeys, then use the simplified column interaction in NCCI SN048b Section 1 [9] and SCI P362 Section 6.3.4 [7]. Nominal eccentricities and stiffness-based moment distribution follow NCCI SN005a Section 2 [10].

[p363] The section is the same 203 × 203 × 46 UKC in S275 used in C013. It is Class 1, with:

[p366] The column is nominally pinned at level 1 and is continuous through level 2. The lower and upper storey heights are 5 m and 3 m, respectively. The same section is used above and below the joint.

[p367] Axial load

[p368] The supplied ULS forces give:

[p370] Include the current 5 m column’s self-weight, taking steel unit weight as  [7, Table 3.1]:

[p373] This assumes the supplied upper-storey force does not include the lower-storey column’s own weight.

[p374] Nominal moments at level 2

[p375] Take reactions 100 mm from the appropriate column face [7, Section 6.3.4; 10, Section 2]:

[p377] Beam 2 creates major-axis bending:

[p379] The opposing web-face reactions create the net minor-axis moment:

[p381] For the same section above and below the joint:

[p383] Use the actual stiffness proportions rather than an equal split [10, Section 2]:

[p387] The lower-storey diagrams are linear from zero at the pinned base to these values at level 2.

[p388] Cross section check

[p391] Stability resistances

[p392] Use . The independent compression results, with the properties and curves stated in C013, are:

[p393] The triangular major-axis moment diagram gives  [7, Table 6.4]:

[p396] Applicability and simplified interaction

[p397] For the pinned-base case, . The additional applicability condition is [7, Section 6.3.4(2); 9, Section 2.2.5]:

[p399] The rolled section, classification, linear moment diagrams and floor restraints also satisfy the method’s conditions. Hence:

[p402] Conclusion. The specified 203 × 203 × 46 UKC is adequate between levels 1 and 2.

[p403] C017 Partial depth end plate under tying force

[p404] Verification route

[p405] Use SCI P358 Section 4.5, Checks 11 to 14 [8], including all three plate/bolt failure modes, beam-web tension, welds and supporting column-web resistance. This is a tying verification. Following P358 Appendix A, use ultimate strengths and . Check tying separately from normal vertical shear.

[p406] Geometry and material

[p409] There are four rows with two bolts per row, giving eight M20 grade 8.8 bolts. The transverse gauge is 90 mm and the vertical pitch is 70 mm.

[p411] For S275, use . From the section tables:

[p413] For equal-leg 6 mm fillet welds:

[p415] The plate depth satisfies the P358 detailing recommendation:

[p417] The edge distances of 40 and 30 mm and pitches of 70 and 90 mm exceed the relevant minimum values for 22 mm holes under BS EN 1993-1-8 Table 3.3 [4].

[p418] Check 11 End plate and bolts

[p419] With no washers, adopt the minimum M20 head/nut width across points  from ISO bolt dimensional data [11]:

[p421] The T-stub dimensions are [8, Check 11]:

[p424] The effective-length limits are:

[p428] The T-stub bending resistance is:

[p431] Per-bolt tension resistance is:

[p434] The three failure modes are:

[p439] The plate/bolt component resistance is therefore 380.40 kN.

[p440] As an additional punching check, BS EN 1993-1-8 Table 3.4 [4] gives, using :

[p442] Punching does not reduce the adopted bolt resistance.

[p443] Check 12 Supported beam web

[p446] Check 13 Welds

[p447] The P358 full-strength weld-size requirement is satisfied:

[p449] An additional conservative numerical weld check uses ordinary ULS weld factors. BS EN 1993-1-8 Section 4.5.3.3 and Table 4.1 [4] give:

[p451] With two vertical weld runs:

[p454] Check 14 Supporting column web

[p455] Use the P358 yield-line expression [8, Check 14]:

[p457] The column-web bending resistance per unit width is:

[p461] Hence:

[p464] The factor 1.5 is the prescribed P358 allowance within this supporting-web model.

[p465] Governing resistance

[p467] Conclusion. The connection passes the tying-force verification. End-plate yielding, Mode 1, governs.

[p468] References

[p469] [1] BS EN 1990:2002+A1:2005 and UK National Annex. Basis of structural design. Equation (6.10), UK NA.2.2.3.2 and Table NA.A1.2(B). The load-combination treatment is also presented in SCI P362 Section 2.3.3.

[p470] [2] BS EN 1993-1-1:2005 and the relevant first-generation amendments and UK National Annex. Design of steel structures, general rules and rules for buildings. Section 3.2.1; Table 5.2; Sections 6.2.1 to 6.2.9 and 6.3.1 to 6.3.3; Tables 6.1, 6.2 and 6.7; Annex B Tables B.1 to B.3; UK NA.2.4, NA.2.15, NA.2.17, NA.2.18, NA.2.21 and NA.2.23.

[p471] [3] BS EN 1993-1-5:2006 including corrigenda and UK National Annex. Plated structural elements. Sections 5.1, 6.2 to 6.6, 7.2 and 8; UK NA.2.4. Standard text.

[p472] [4] BS EN 1993-1-8:2005 and UK National Annex. Design of joints. Tables 3.3 and 3.4; Section 4.5.3.3 and Table 4.1; Section 6.2.4 and Table 6.2, as adapted by SCI P358 for tying resistance.

[p473] [5] SCI P363, 2015 reprint. Steel building design, design data, in accordance with Eurocodes and the UK National Annexes. Tables B-4/B-5 and B-8/B-9; explanatory note 9.1. Publication.

[p474] [6] SCI P360, 2011. Stability of steel beams and columns, in accordance with Eurocodes and the UK National Annexes. Sections 2.2, 2.4 and 3.3; Equation (2.13). Publication.

[p475] [7] SCI P362, 2009. Steel building design, concise Eurocodes. Sections 2.3.3, 6.2.6, 6.3.2, 6.3.4 and 7.2; Tables 3.1, 4.1, 6.4 to 6.6 and 7.1. Publication.

[p476] [8] SCI P358, 2014 reprint. Joints in steel construction, simple joints to Eurocode 3. Section 4.5, Checks 11 to 14; Appendices A and B. Publication.

[p477] [9] SCI NCCI SN048b EN GB. Verification of columns in simple construction, a simplified interaction criterion. Sections 1 and 2.2.5. Document.

[p478] [10] SCI NCCI SN005a EN EU. Determination of moments on columns in simple construction. Section 2, nominal eccentricity and distribution of nominal moments in proportion to I/L.

[p479] [11] BS EN ISO 4014 dimensional data for M20 hexagon bolts. Minimum width across points, 32.95 mm; associated ISO nut dimensional data as applicable. Manufacturer dimensional data.

[p480] [12] SCI Advisory Desk Note 368, June 2012. Shear-buckling screening, the distinction between clear web depth and flat web depth, and UK use of eta equal to 1.0. Note.

[p481] [13] SCI technical guidance, March 2018. Members subject to combined bending and compression. Guidance on combined-action classification and the use of gross area with elastic moduli for Class 3 member verification. Technical paper.


Table 1


No | Case | Subject

1 | C001 | Beam restrained at the bottom flange only

2 | C005 | Fully restrained beam and transverse web resistance

3 | C007 | Beam restrained at the supports and load points

4 | C009 | Combined bending and eccentric torsion

5 | C011 | Pin ended column without intermediate restraint

6 | C012 | Column with a mid height restraint

7 | C013 | Column under compression and biaxial bending

8 | C014 | Beam column with a midpoint restraint

9 | C015 | Lower storey column in simple construction

10 | C017 | Partial depth end plate under tying force


Table 2


Quantity | Suspended bottom flange load | Top flange load

Effective length in mm | 7613.2 | 9013.2

Elastic critical moment in kNm | 120.714 | 97.797

LTB slenderness | 1.2807 | 1.4229

LTB phi factor | 1.2648 | 1.4331

LTB reduction factor | 0.5340 | 0.4619

Buckling resistance moment in kNm | 105.73 | 91.46

Moment utilization | 0.910 | 1.052


Table 3


Segment | Maximum moment in kNm | Buckling resistance in kNm | Utilization

AB | 396.45 | 420.41 | 0.943

BC | 396.45 | 420.41 | 0.943

CD | 324.45 | 420.41 | 0.772


Table 4


Mode | Alpha | Slenderness | Phi | Chi | Resistance in kN

Major axis flexural | 0.34 | 0.49444 | 0.67229 | 0.88667 | 5016.79

Minor axis flexural | 0.49 | 0.82044 | 0.98857 | 0.64932 | 3673.88

Torsional | 0.49 | 0.72011 | 0.88671 | 0.71220 | 4029.63


Table 5


Mode | Slenderness | Phi | Chi | Resistance in kN

Major axis flexural | 0.51444 | 0.68578 | 0.87776 | 2969.04

Minor axis flexural | 0.44825 | 0.66129 | 0.87149 | 2947.80

Torsional | 0.43286 | 0.65073 | 0.87980 | 2975.93


Table 6


Mode | Critical force in kN | Slenderness | Phi | Chi | Resistance in kN

Major axis | 3788.74 | 0.65274 | 0.79000 | 0.80971 | 1307.08

Minor axis | 1285.02 | 1.12080 | 1.35370 | 0.47330 | 764.02

Torsional | 2861.85 | 0.75104 | 0.91703 | 0.69289 | 1118.49


Table 7


Mode | Critical force in kN | Slenderness | Phi | Chi | Resistance in kN

Major axis | 16926.37 | 0.42346 | 0.61312 | 0.94650 | 2872.87

Minor axis | 3339.22 | 0.95340 | 1.08256 | 0.62681 | 1902.53

Torsional | 5332.48 | 0.75445 | 0.87886 | 0.75209 | 2282.79


Table 8


Mode | Critical force in kN | Slenderness | Chi | Resistance in kN

Major axis | 3788.74 | 0.65274 | 0.80971 | 1307.08

Minor axis | 1285.02 | 1.12080 | 0.47330 | 764.02

Torsional | 2861.85 | 0.75104 | 0.69289 | 1118.49


Table 9


Component | Resistance in kN

End plate and bolts | 380.40

Supported beam web | 1026.86

Welds using the conservative numerical check | 532.18

Supporting column web | 405.39