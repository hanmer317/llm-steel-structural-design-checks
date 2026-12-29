[p1] ACC New24 Generation Level — Batch 3

[p2] English worked solutions · Questions 21–24 · Final four questions

[p3] This document completes the 24-question Generation Level prompt file. It follows the source order and retains its specified actions, geometry, restraints and parameter presets. Calculations use first-generation Eurocodes, with the national basis identified separately for each case. Forces described as design actions are not factored again. Values displayed are rounded; calculations retain additional precision.

[p4] The solutions use general standards, guidance and section-property tables, with independent calculations. References are associated with the relevant equations and selections. Assumptions needed to interpret incomplete analytical information are stated explicitly.

[p5] C003 — Question 21: actions on the roof bracing

[p6] 1 Model and imperfection

[p7] Use BS EN 1993-1-1:2005, 5.3.3, with its UK National Annex. The relevant span is the 9 m span of the bracing system, not the 3 m end-bay length or the 1.5 m restraint spacing. The six roof beams are equally loaded, as specified. Their coexisting design moment is 260 kNm each.

[p8] Equation (5.12) gives the equivalent initial bow:

[p10] For  and  mm:

[p12] This is the collective system imperfection, not six independently added imperfections. The CHS 114 × 5 braces influence the supplied stiffness response; their member resistance is outside this task.

[p13] 2 Compression-flange forces

[p14] SCI P363, UKB dimensions table, gives an actual overall depth  mm for 356 × 171 × 51 UKB. Its other dimensions are , ,  mm. EN 1993-1-1 equation (5.14) expressly uses the overall depth, rather than the distance between flange centroids:

[p17] No external axial compression is supplied for the beams, so no additional axial component is introduced.

[p18] 3 Initial stabilizing and wind actions

[p19] For a first-order bracing analysis, include bracing flexibility through equation (5.13):

[p21] With force in kN,  m and the displacement in mm:

[p23] The initial rigid-bracing value is  kN/m. Apply the stipulated gable tributary model: the roof takes half the wall-height wind action.

[p25] Wind is already a design pressure. No further wind factor is applied. The roof-wind resultant is  kN, half the full gable wind  kN.

[p26] 4 Flexibility update and interpretation of the supplied responses

[p27] The given analysis pairs are retained exactly: 7.92 kN/m gives 0.406 mm, and 8.07 kN/m gives 0.422 mm. They are software responses at those specified loads; they are not relabelled as responses at the independently calculated loads above.

[p28] The tabulated nominal section depth and unrounded imperfection give 7.96667 kN/m initially, differing from 7.92 by 0.04667 kN/m, or 0.59%. Consequently an exact fixed-point solution cannot be claimed merely by attaching either supplied displacement to a different load level.

[p29] First use the given displacement values directly in the Eurocode update:

[p30] The last stabilizing-load change is  kN/m, about 0.113%. This demonstrates that the flexibility correction is small and that the result is close to 6.15 kN/m.

[p31] To make the final action consistent with the two specified response points, adopt a local affine load-displacement approximation, rather than inventing another software result:

[p33] Here  is in mm and  in kN/m. This is a short extrapolation beyond the last supplied point, not a global nonlinear stiffness model. Substitute :

[p35] The feedback multiplier is only , confirming convergence of this local iteration. It gives:

[p37] The difference from the direct 0.422 mm update is only 0.00388 kN/m. Thus 6.15 kN/m is a stable reporting value under the stated interpretation.

[p38] 5 Final action resultants

[p39] Round upward for a convenient design action:

[p41] Keep the combined wind action separate:

[p43] Before upward rounding, the two resultants are 55.383 and 73.383 kN. The stabilizing action is an equivalent imperfection action for bracing design; it is not an additional physical wind pressure.

[p44] If the 1.5 m marked spacing is used to discretize this UDL, equivalent interior station forces are 9.24 kN stabilizing and 12.24 kN combined. Half-width end tributaries give 4.62 and 6.12 kN. This converts the line action into nodal loading; it does not establish individual brace axial forces without a complete nodal model.

[p45] Conclusion. Adopt the stabilizing line action 6.16 kN/m and its 55.44 kN resultant, separately from the combined 8.16 kN/m / 73.44 kN wind-plus-stabilizing action. The treatment of the supplied response mismatch and the local convergence assumption are explicit. Brace-member resistance is not assessed.

[p46] C090 — Question 22: HEB 320 beam-column, Method 2

[p47] 1 Properties, actions and classification

[p48] Use EN 1993-1-1:2005, 6.2.9 and 6.3.3, with Annex B Method 2. This prompt requests EN recommended national choices: adopt . Retain the specified  MPa, ,  MPa. Do not reduce the preset yield strength to a different product-thickness value.

[p49] ArcelorMittal’s HE 320 B section tables give:

[p50] Use  kN,  kNm. The upper moment is the opposite-sense 10.6 kNm value. Shear is negligible by instruction. Both principal effective lengths and the LTB length are  mm, with non-sway end bracing.

[p51] For classification, . The clear flange outstand is  mm, giving . The clear web ratio is . Therefore even uniform compression gives Class 1; the specified combined action is also Class 1 (Table 5.2).

[p52] The elastic extreme stresses are  MPa, both compressive. No Class 4 effective-section shift is needed.

[p53] 2 Cross-section resistance including compression

[p54] Characteristic/design resistances, with unit partial factors, are:

[p58] The conditions for ignoring compression in major-axis bending are not satisfied:  kN and also exceeds  kN, using  mm (6.2.9.1(4)).

[p59] Use the rolled H-section approximation, equation (6.36):

[p62] This is below the plastic moment cap, as required. . As a conservative independent check, . The cross-section passes.

[p63] 3 Flexural and lateral-torsional buckling

[p64] For rolled H-sections with ,  mm, Table 6.2 assigns curve b about y, , and curve c about z, . Use:

[p67] For example,  kN. The weaker-axis axial ratio is .

[p68] Retain the supplied elastic output  kNm for the stated member; it is not reconstructed from another boundary model. Adopt the EN recommended modified LTB method, 6.3.2.3: , , and curve b,  for the rolled section with  (Table 6.5).

[p70] The reduction formula gives a value above unity; cap . For the linear opposite-sense end moments, . EN Table 6.6 gives:

[p73] This uses the EN recommended moment-shape factor, as requested. Since , the result also agrees with the short-segment provision permitting LTB reduction to be omitted.

[p74] 4 Equivalent moments and interaction-factor bounds

[p75] Keep the sign of the end-moment ratio. Annex B Table B.3 gives:

[p77] Take  for the unused minor-axis moment term, since . No sway factor 0.9 is substituted. Define:

[p79] Use the Class 1/2 I-section expressions from Tables B.1/B.2, retaining the open-section torsional-deformation branch conservatively even though .

[p81] Its upper bound is , so it is satisfied. For completeness:

[p83] For Table B.2, , so the additional low-slenderness branch does not apply:

[p85] The lower bound is , which is satisfied. The denominator  is positive.

[p86] 5 Both Method 2 member interactions

[p87] With no minor-axis bending or effective-centroid shifts, equations (6.61)/(6.62) reduce to:

[p90] Numerically:

[p93] Conclusion. The Class 1 cross-section and both member interactions pass for the prescribed non-sway,  model. Minor-axis member interaction governs at 0.456. No moment or force from another storey is assigned to this member.

[p94] C079 — Question 23: unprotected heating and R90 encasement

[p95] 1 Thermal model and section factors

[p96] Use EN 1993-1-2:2005, 3.4.1.2 and 4.2.5.1–4.2.5.2, together with EN 1991-1-2, 3.1 and 3.2.1. This is a thermal task. The critical steel temperature is the prescribed 598.5°C; no mechanical resistance calculation or replacement critical temperature is introduced.

[p97] ArcelorMittal’s HE 340 B tables give , , , ,  mm, area  mm² and full exposed contour  mm. Use the tabulated contour, including the roots, rather than an inconsistent sharp-corner perimeter.

[p100] For an I-section under nominal fire exposure, EN 1993-1-2 equation (4.26a) gives:

[p102] Thus the effective unprotected heating factor is  m⁻¹. The protected hollow-encasement factor is  m⁻¹; do not multiply it by the unprotected shadow factor.

[p103] Where the prompt is silent, select the EN standard-fire assumptions: initial steel temperature 20°C, convection coefficient 25 W/(m²K), steel emissivity 0.7, fire emissivity/configuration factor 1.0, and steel density 7850 kg/m³. Use a 0.5 second explicit step with gas temperature sampled at each step start. These are declared analytical choices; the time step is below the 5 second unprotected limit in 4.2.5.1(4).

[p104] 2 Unprotected temperature at 30 minutes

[p105] The standard gas-temperature curve, with time in minutes, is:

[p107] At 30 minutes, °C. Net heat flux is:

[p109] Use the temperature-dependent carbon-steel heat capacity from 3.4.1.2, in J/(kgK):

[p110] Apply equation (4.25):

[p112] Starting at 20°C and taking 3600 steps to 1800 seconds gives:

[p114] The steel temperature is below the gas temperature and is near the high-heat-capacity range. Constant  is not used for this unprotected calculation.

[p115] 3 Initial hollow-encasement thickness

[p116] Use the specified gypsum properties  W/(mK),  J/(kgK),  kg/m³. For hollow encasement use the bounding-rectangle inside perimeter,  m⁻¹ (4.2.5.2(4), Table 4.3). No extra clearance benefit is credited.

[p117] Establish the initial thermal thickness without protection heat storage, on the prescribed correction/nomogram steel basis  J/(kgK),  kg/m³:

[p119] For example, the coefficient is , with  in m and  in seconds. Integrate to 5400 seconds, then solve °C. The result is:

[p121] This is a numerical evaluation of the heat-balance method underlying the nomogram. No unprovided chart reading or case-specific reference value is assumed.

[p122] 4 Protection heat storage and iteration

[p123] EN 1993-1-2 equation (4.27) defines the protection-to-steel heat-capacity ratio:

[p125] At the initial thickness, . The corrected update is:

[p127] Use  and set negative  to zero while gas temperature rises. Keep the prescribed constant steel heat capacity in this correction calculation.

[p128] For an explicit correction iteration, compute  from the previous thickness, freeze it while solving the thermal equation for a new thickness, and repeat:

[p129] The converged full root is  mm, ,  and . The storage correction therefore reduces the calculated thickness by:

[p131] 5 Nominal thickness and thermal interpretation

[p132] Select 15 mm nominal encasement, above the corrected requirement. Relative to the unrounded initial thickness, this is a 0.8547 mm / 5.39% reduction. If 5 mm increments are applied to both sizing stages, the initial 15.855 mm would round to 20 mm and the corrected selection to 15 mm; that is a 5 mm / 25% nominal reduction under that rounding convention.

[p133] As a separate final thermal check, use the same equation (4.27) and 0.5 second scheme, now with the full temperature-dependent steel , rather than the correction preset. The minimum calculated thickness is 13.9305 mm; the selected 15 mm gives:

[p135] The temperature margin is 23.605°C. This check does not change the prescribed 600 J/(kgK) used in the heat-storage correction; it is an additional evaluation using the physical temperature-dependent steel property.

[p136] Qualitatively, bare steel heats rapidly at first, then lags strongly around the heat-capacity peak near 735°C. The specified steel law reaches about 5000 J/(kgK) there, reducing the rate of temperature rise while the gas continues heating. After that peak, heat capacity falls and heating accelerates relative to the peak region. The gypsum adds thermal resistance, and its stored heat further delays steel heating. The algebraic heat-storage correction is not a substitute for product-specific dehydration or integrity behaviour.

[p137] Conclusion. The independent thermal calculation gives approximately 732.2°C for the unprotected profile at 30 minutes. Select 15 mm hollow gypsum encasement for the prescribed 598.5°C R90 temperature limit, under the supplied constant protection properties and the assumption that the encasement remains intact. Mechanical member resistance and point-by-point reconstruction of plotted curves are outside scope.

[p138] C108 — Question 24: non-bearing column splice

[p139] 1 Actions, properties and component-force model

[p140] Use BS EN 1993-1-8:2005 and its UK NA, with SCI P358, 6.6, non-bearing splice procedures. The 10 mm gap prevents direct end bearing: all axial force, moment and shear must cross through the plates and bolts. Use , and bolt/bearing . For the separate minimum-resistance plate net-section check, P358 specifies the UK member-fracture factor 1.1.

[p141] P363 UKC tables give:

[p142] The 12 mm flange covers and 8 mm web covers have ; the 25 mm S355 packs have . Use  MPa for the plate/column bearing checks (EN 10025-2 thickness bands). M24 8.8 bolts have  mm²,  MPa and 26 mm holes.

[p144] Follow P358 Checks 2/4: allocate axial force by the upper-section flange/web areas, assign the full major-axis moment to the flange pair, and transfer horizontal shear through the web covers. For one upper flange:

[p146] Using the conservative overall upper depth  mm for external flange covers:

[p149] The two covers on the web take  kN each. Check equilibrium:  kN; the flange force difference develops the 15 kNm moment. Under permanent compression alone, the nominal flange-tension expression is  kN, so the stated persistent/transient case does not create net flange tension.

[p150] 2 Detailing and flange-cover compression

[p151] The 690 × 210 × 12 flange plates exceed the P358 recommended upper-section limits , , and  mm. Web cover width 150 >  mm.

[p152] Minimum edge distance is  mm, longitudinal pitch  mm and transverse pitch  mm (EN 1993-1-8 Table 3.3). All specified edges/pitches comply. The 8 mm web plates also satisfy the compression-plate maximum-pitch screen  mm at the 110 mm cross-splice pitch; 80 mm pitches are smaller.

[p153] Packing thickness is retained as the specified 25 mm. The tabulated depth difference would require 25.35 mm per side for exactly flush external faces, so fit-up must accommodate the remaining 0.35 mm per side. No extra pack thickness or beneficial composite action is invented.

[p154] For flange compression, P358 Check 2 recommends curve c with effective buckling length  mm and half-plate width. The radius of gyration for this out-of-plane mode is  mm:

[p156] With , , hence :

[p158] Utilization is 0.857. The shortcut  is not used: , so the buckling calculation is retained.

[p159] 3 Flange bolts: shear, packing, bearing and joint length

[p160] One M24 bolt in single threaded shear has:

[p162] The upper packing is 25 mm >  mm. Apply EN 1993-1-8, 3.6.1(12), and P358 Check 3:

[p165] The lower group has no packing reduction. The 24 mm bolt also exceeds P358’s recommended  mm.

[p166] For bearing, Table 3.4 gives . On the flange plate:

[p169] The upper column side edge is  mm and also gives . Lower side edges are larger. The pack is checked as material in the stack, without crediting it as an additional splice cover.

[p170] For long-joint effects use EN 1993-1-8, 3.8/Figure 3.7: each half of a butt splice has its own force-transfer group. Its first-to-last bolt distance is  mm, below  mm; therefore . The full 590 mm first-upper-to-last-lower distance is not one lap-joint transfer length.

[p171] There are eight bolts per flange per column side. The governing upper-side resistance is:

[p173] The unpacked lower side has  kN. Both pass; packed-side utilization is 0.852.

[p174] 4 Web plates and combined bolt-group forces

[p175] P358 Check 4 gives one web-cover compression resistance  kN > 207.609. The short, closely bolted bridge is assessed under this procedure, with no end-bearing contribution.

[p176] Conservatively include local shear-transfer eccentricity to the gap mid-plane. The upper longitudinal end distance is derived, not guessed:

[p178] The two-row group centroid lies 90 mm from the column end. Take the slightly larger gap-mid-plane lever  mm for the actual shear check:

[p180] Each web plate takes half of this, 0.380 kNm, and 4 kN shear. Its plastic in-plane moment resistance is  kNm. A conservative linear plate interaction is:

[p182] A conservative rectangular shear area  gives  kN per plate, far above 4 kN.

[p183] The web group has four bolts through the column web and both cover plates, giving two shear planes per bolt. Do not count eight independent bolts. With no web packing:

[p185] The 80 × 80 bolt square has  mm². The local moment contributes  N to each force component at the critical corner:

[p188] For cover-plate vertical bearing,  and . Horizontal bearing uses  and :

[p190] Both covers act together. The conservative component-sum check gives:

[p192] The pair’s conservative minimum bearing resistance is  kN, greater than the conservative all-bolts-at-maximum demand  kN. Each half-joint has  mm < 360 mm, so there is no long-joint reduction.

[p193] 5 Upper-column web bearing and resultant resistance

[p194] Retain the given transverse column-web edge distance  mm and derived longitudinal end distance 50 mm. The column web is thinner than the two 8 mm covers combined, so its bearing resistance must be checked separately (P358 Check 5).

[p195] For vertical bearing:

[p199] For horizontal bearing, interchange the relevant longitudinal/transverse edge roles:  and , giving  kN. Check the same critical corner forces:

[p201] This conservative linear interaction checks both force directions; it does not substitute the larger horizontal bearing resistance for the critical axial direction. The conservative isotropic group resistance is:

[p203] The lower 10.3 mm web, using the same conservative edge factors, gives 148.954 kN vertical and 157.891 kN horizontal bearing per bolt, both larger. Thus the upper column web controls the developed web bearing check.

[p204] 6 EN minimum non-bearing-splice resistance

[p205] The ordinary force checks above do not replace the separate minimum stiffness/resistance requirements in EN 1993-1-8, 6.2.7.1(13). Record and check these using P358 Checks 6/7. They are distinct from the 460 kN structural-integrity tie.

[p206] For the weaker upper section,  kN,  kNm and  kNm:

[p208] P358 recommends checking these separate minimum actions without combining them with each other. Major-axis plate couple capacities are 182.803 kNm in compression, 152.819 kNm in tension and 183.878 kNm for the packed bolt group, all above 58.220 kNm.

[p209] For the tension value, the flange plate’s net area is  mm², giving  kN. Its gross yield resistance is 894.6 kN. Following the conservative P358 Check 2 block-tearing expression:

[p212] Net fracture controls:  kNm. This is a minimum-moment component check, not verification of the specified accidental tie.

[p213] The two external plates’ conservative elastic minor-axis bending resistance is  kNm > 27.0688. With eight flange bolts at ,  mm,  mm². Applying half the minimum moment to each flange gives a maximum bolt force:

[p215] The critical components are 19.335 kN horizontally and 8.056 kN vertically. Flange-cover bearing is ,  kN, so . Both shear and bearing pass.

[p216] Minimum major-axis shear is resisted by the two web plates with  kN. Using the P358 column-end-to-centroid lever 90 mm gives group moment  kNm and maximum web-bolt resultant 40.758 kN, below the developed bearing/shear resistances.

[p217] Minimum minor-axis shear is resisted by the flange covers with  kN. Sharing it between flanges, using the 170 mm column-end-to-centroid lever and  mm², gives maximum flange-bolt resultant 12.935 kN, below the packed 109.660 kN resistance. The critical bearing components are 12.471 and 3.431 kN, giving .

[p218] The required minimum actions therefore do not overturn the developed component result.

[p219] 7 Structural integrity and conclusion

[p220] The supplied accidental vertical tying demand is 460 kN. EN 1991-1-7, A.6, and P358 Check 8 require a separate tension/structural-integrity load path. Its numerical verification is expressly outside this task: no tying pass is inferred from compression, bolt shear or the minimum-moment checks.

[p221] Conclusion. The supplied ULS forces and EN minimum non-bearing-splice requirements pass the developed plate, bolt and column-web checks. Overall acceptance still requires the separately excluded 460 kN tying verification and the stated packed fit-up.

[p222] References

[p223] BS EN 1993-1-1:2005 and its UK National Annex where specified. Clause 5.3.3, equations (5.12)–(5.14); Table 5.2; 6.2.9.1; 6.3.1; 6.3.2.3/Tables 6.5–6.6; 6.3.3/Annex B Tables B.1–B.3. General standard text.

[p224] BS EN 1993-1-8:2005 and UK NA. Table 3.3 detailing; Table 3.4 bearing/shear; 3.6.1(12) packing; 3.8/Figure 3.7 long joints; 6.2.7.1(13) non-bearing splice minima. General standard text.

[p225] SCI P363, Steel Building Design: Design Data, 2015 reprint. UKB/UKC dimensions and properties, material-strength and ordinary bolt tables. Publication.

[p226] SCI P358, Joints in Steel Construction: Simple Joints to Eurocode 3. General Section 6.6, Checks 1–8, printed pages 184–196. General procedures only; worked examples are not used. Publication.

[p227] ArcelorMittal Sections and Merchant Bars. HE 320 B and HE 340 B dimension/property tables, including torsion/warping and exposed-contour data. Section tables.

[p228] EN 1993-1-2:2005. Clauses 2.2, 3.4.1.2, 4.2.5.1–4.2.5.2; equations (4.25)–(4.27); Tables 4.2/4.3. General standard text.

[p229] EN 1991-1-2:2002. Clauses 3.1 and 3.2.1: convection/radiation heat flux and the standard temperature-time curve. EN 1991-1-7 with UK NA, Annex A.6: vertical tying provisions.

[p230] EN 10025-2 and relevant British material guidance: thickness-dependent S355 yield strengths and ultimate strengths. Explicit prompt material presets take precedence in C090.


Table 1


Question | Case | Subject | Developed result

21 | C003 | Roof bracing stabilizing actions | Adopt 6.16 kN/m stabilizing action; 8.16 kN/m including wind

22 | C090 | HEB 320 beam-column, Method 2 | Pass; governing member interaction 0.456

23 | C079 | HEB 340 fire heating and protection | Approximately 732.2°C at 30 min; select idealized 15 mm encasement

24 | C108 | Non-bearing column splice | Developed ULS component checks pass; separate tying check excluded


Table 2


Displacement used (mm) | Stabilizing  (kN/m) | Wind plus stabilizing (kN/m)

0 | 5.96667 | 7.96667

0.406 | 6.14288 | 8.14288

0.422 | 6.14982 | 8.14982


Table 3


Property | Value

 (mm) | 320, 300, 11.5, 20.5, 27

Area  (mm²) | 16130

 (mm⁴) | 

 (mm³) | 

 (mm³) | 

 |  mm⁴,  mm⁶


Table 4


Quantity | Major y axis | Minor z axis

 (kN) | 33991.75 | 10189.80

 | 0.410435 | 0.749633

 | 0.620003 | 0.915634

 | 0.921912 | 0.693766

 (kN) | 5279.01 | 3972.61


Table 5


Steel temperature | 

20 to below 600°C | 

600 to below 735°C | 

735 to below 900°C | 

900–1200°C | 650


Table 6


Iteration | Thickness used for  (mm) |  | Updated thickness (mm)

1 | 15.854656 | 0.342880 | 13.781464

2 | 13.781464 | 0.298045 | 14.021841

3 | 14.021841 | 0.303243 | 13.993577

4 | 13.993577 | 0.302632 | 13.996894

5 | 13.996894 | 0.302704 | 13.996505

6 | 13.996505 | 0.302695 | 13.996550


Table 7


Property | Upper 203 × 203 × 60 | Lower 254 × 254 × 89

 (mm) | 209.6, 205.8 | 260.3, 256.3

 (mm) | 9.4, 14.2, 10.2 | 10.3, 17.3, 12.7

 (mm²) | 7640 | 11300

 (mm³) | 656000, 305000 | 1220000, 575000

Minimum section  (MPa) | 355 | 345


Table 8


Ply | Thickness (mm) | Bearing resistance per bolt (kN)

Flange cover plate | 12 | 173.538

Upper column flange | 14.2 | 205.354

Pack, using the same conservative edge factors | 25 | 361.538

Lower column flange | 17.3 | 250.185