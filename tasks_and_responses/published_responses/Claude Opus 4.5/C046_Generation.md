[p566] C046 — SHS Tension with Tee Connection — 100×100×6.3 SHS, S355

[p567] 1. Actions, Properties and Detailing

[p568] 1a. Design Actions

[p569] ULS tension: NEd = 140 kN

[p570] Brittle fracture combination: NEd = 95 kN

[p571] 1b. Section Properties

[p572] SHS 100×100×6.3 hot-finished (EN 10210)

[p573] b = h = 100 mm, t = 6.3 mm

[p574] re = 2t = 12.6 mm (hot-finished), ri = 6.3 mm

[p575] A = 4×6.3×(100-6.3) - (4-π)×6.3²

[p576] = 2361.2 - 34.1 = 2327 mm² (23.3 cm²)

[p577] S355: fy = 355 MPa, fu = 510 MPa (t ≤ 16mm)

[p578] UKT 127×152×21 (cut from 254×152×44 UKB parent)

[p579] d = 127 mm, b = 152.4 mm, tw = 7.7 mm, tf = 13.3 mm

[p580] r = 7.6 mm (conservatively ignored per problem statement)

[p581] A ≈ (127-13.3)×7.7 + 152.4×13.3

[p582] = 875.5 + 2026.9 = 2902 mm²

[p583] S355: fy = 355 MPa, fu = 510 MPa

[p584] Partial factors (UK NA): γM0 = 1.0, γM1 = 1.0, γM2 = 1.25

[p585] 1c. Connection Details

[p586] Bolts: 2× M20 class 8.8, d0 = 22 mm

[p587] Tee web connection width: 120 mm

[p588] Edge distances: e₂ = 30 mm (transverse)

[p589] End distance: e₁ = 40 mm (force direction)

[p590] Bolt spacing: p₂ = 60 mm (transverse)

[p591] Verify: 2×30 + 60 = 120 mm = 120 mm ✓

[p592] Weld: 6 mm leg fillet all round SHS

[p593] Throat: a = 6/√2 = 4.24 mm

[p594] 1d. Detailing Checks

[p595] e₁,min = 1.2d0 = 26.4 mm ≤ e₁ = 40 mm ✓

[p596] e₂,min = 1.2d0 = 26.4 mm ≤ e₂ = 30 mm ✓

[p597] p₂,min = 2.4d0 = 52.8 mm ≤ p₂ = 60 mm ✓

[p598] 2. Member and Tee Resistance

[p599] 2a. SHS Gross Tension (EN 1993-1-1, Cl. 6.2.3)

[p600] Npl,Rd = A×fy/γM0 = 2327×355/1.0/10³ = 826.1 kN

[p601] NEd/Npl,Rd = 140/826.1 = 0.169 (16.9%)

[p602] SHS gross tension: ADEQUATE

[p603] 2b. SHS Connection Resistance (2.5:1 Load Spread)

[p604] Load spread: 2.5:1 through tee flange (ignoring root radius)

[p605] beff = tw + 2×2.5×tf = 7.7 + 2×2.5×13.3

[p606] = 7.7 + 66.5 = 74.2 mm

[p607] SHS width = 100 mm > beff = 74.2 mm

[p608] → Side walls of SHS (at x = 0 and x = 100) lie outside the

[p609] spread zone (x = 12.9 to 87.1)

[p610] Effective area: Aeff = 2 × beff × t = 2×74.2×6.3 = 935 mm²

[p611] NRd,conn = Aeff×fy/γM0 = 935×355/1.0/10³ = 331.9 kN

[p612] NEd/NRd = 140/331.9 = 0.422 (42.2%)

[p613] SHS connection resistance: ADEQUATE

[p614] 2c. Tee Web — Gross Tension

[p615] Ag = 120 × 7.7 = 924 mm²

[p616] Npl,Rd = 924×355/1.0/10³ = 328.0 kN

[p617] NEd/Npl,Rd = 140/328.0 = 0.427 (42.7%)

[p618] Tee web gross tension: ADEQUATE

[p619] 2d. Tee Web — Net Tension (EN 1993-1-1, Cl. 6.2.3(2))

[p620] Anet = (120 - 2×22)×7.7

[p621] = (120 - 44)×7.7 = 585.2 mm²

[p622] Nu,Rd = 0.9×Anet×fu/γM2 = 0.9×585.2×510/1.25/10³ = 214.9 kN

[p623] NEd/Nu,Rd = 140/214.9 = 0.652 (65.2%)

[p624] Tee web net tension: ADEQUATE

[p625] 2e. Tee Web — Block Tearing (EN 1993-1-8, Cl. 3.10.2)

[p626] Block tearing path — shear to web end + tension between bolts:

[p627] Anv = 2×(e₁ - 0.5d0)×tw = 2×(40 - 11)×7.7 = 446.6 mm²

[p628] Ant = (p₂ - d0)×tw = (60 - 22)×7.7 = 292.6 mm²

[p629] VEff,1,Rd = fu×Ant/γM2 + fy×Anv/(√3×γM0)

[p630] = 510×292.6/1.25 + 355×446.6/(√3×1.0)

[p631] = 119.4 + 91.5 = 210.9 kN

[p632] Block tearing path 2 — shear to side edges + tension to end:

[p633] Anv = 2×(e₂ - 0.5d0)×tw = 2×(30 - 11)×7.7 = 292.6 mm²

[p634] Ant = (e₁ - 0.5d0)×tw = (40 - 11)×7.7 = 223.3 mm²

[p635] VEff,1,Rd = 91.1 + 60.0 = 151.1 kN

[p636] Governing: Path 2 = 151.1 kN

[p637] NEd/VEff,Rd = 140/151.1 = 0.927 (92.7%)

[p638] Block tearing: ADEQUATE

[p639] 3. Bolts

[p640] (Ref: BS EN 1993-1-8:2005, Table 3.4)

[p641] 3a. Bolt Shear Resistance

[p642] Fv,Rd = αv×fub×As/γM2 = 0.6×800×245/1.25/10³ = 94.1 kN per bolt

[p643] Group resistance: 2×94.1 = 188.2 kN

[p644] NEd/VRd = 140/188.2 = 0.744 (74.4%)

[p645] Bolt shear: ADEQUATE

[p646] 3b. Bolt Bearing Resistance

[p647] Bearing on tee web (tw = 7.7 mm):

[p648] Force direction: αd = e₁/(3d0) = 40/(3×22) = 0.606

[p649] αb = min(0.606, 1.569, 1.0) = 0.606

[p650] k₁ = min(2.8×30/22 - 1.7, 2.5) = min(2.12, 2.5) = 2.12

[p651] Fb,Rd = k₁×αb×fu×d×tw/γM2 = 2.12×0.606×510×20×7.7/1.25/10³

[p652] = 80.7 kN per bolt

[p653] Both bolts bear identically (both are end bolts in force direction):

[p654] Group bearing: 2×80.7 = 161.3 kN

[p655] NEd/VRd = 140/161.3 = 0.868 (86.8%)

[p656] Bolt bearing: ADEQUATE

[p657] 4. Weld Verification

[p658] 4a. Weld Geometry

[p659] SHS perimeter weld (6 mm leg fillet all round):

[p660] Flat faces: 4×(100 - 2×12.6) = 4×74.8 = 299.2 mm

[p661] Corners: 4×(π/2×12.6) = 79.2 mm

[p662] Total weld length: Lw = 299.2 + 79.2 = 378.4 mm

[p663] Throat: a = 4.24 mm

[p664] 4b. Simplified Method (EN 1993-1-8, Cl. 4.5.3.3)

[p665] βw = 0.90 (S355, EN 1993-1-8 Table 4.1)

[p666] fvw,d = fu/(√3×βw×γM2) = 510/(√3×0.90×1.25) = 261.7 N/mm²

[p667] Force per unit length: fw = NEd/Lw = 140×10³/378.4 = 370.0 N/mm

[p668] Weld capacity per mm: Fw,Rd = fvw,d × a = 261.7 × 4.24 = 1110.4 N/mm

[p669] Utilisation: 370.0/1110.4 = 0.333 (33.3%)

[p670] Simplified method: ADEQUATE

[p671] 4c. Directional Method (EN 1993-1-8, Cl. 4.5.3.2 — Blue Book approach)

[p672] Weld classification by load direction:

[p673] Longitudinal welds (parallel to force): 2 side walls

[p674] L_long = 2×(100 - 2×12.6) = 149.6 mm

[p675] Transverse welds (perpendicular to force): 2 front/back walls

[p676] L_trans = 2×(100 - 2×12.6) = 149.6 mm

[p677] Directional method resistances per unit length:

[p678] Longitudinal: Fw,Rd,L = a×fu/(√3×βw×γM2) = 4.24×510/(√3×0.90×1.25)

[p679] = 1110.4 N/mm

[p680] Transverse: Fw,Rd,T = a×√2×fu/(2×βw×γM2) = 4.24×√2×510/(2×0.90×1.25)

[p681] = 1360.0 N/mm

[p682] Total weld resistance (directional method):

[p683] Longitudinal: 1110.4 × 149.6 = 166.1 kN

[p684] Transverse: 1360.0 × 149.6 = 203.5 kN

[p685] Corners (as longitudinal): 1110.4 × 79.2 = 87.9 kN

[p686] NRd,weld = 457.5 kN

[p687] NEd/NRd = 140/457.5 = 0.306 (30.6%)

[p688] Directional method: ADEQUATE

[p689] Criterion 2 check: σ⊥ ≤ 0.9fu/γM2

[p690] σ⊥ (if all load on transverse) = 140×10³/(4.24×149.6×√2) = 156.0 N/mm²

[p691] 0.9fu/γM2 = 0.9×510/1.25 = 367.2 N/mm²

[p692] σ⊥ = 156.0 < 367.2 ✓

[p693] Comparison:

[p694] Simplified method NRd = 1110.4 × 378.4/10³ = 420.2 kN

[p695] Directional method NRd = 457.5 kN

[p696] Directional method gives 8.9% more capacity

[p697] 5. SHS Sub-Grade (EN 1993-1-10 / PD 6695-1-10)

[p698] 5a. Temperature and Stress Adjustments

[p699] Reference temperature: Tmd = -5°C (UK, non-exposed)

[p700] Radiation loss adjustment: ΔTR = 0°C (no radiation loss)

[p701] Strain rate adjustment: ΔTε = 0°C (not exceeding reference rate)

[p702] Stress in brittle fracture combination:

[p703] σEd = NEd,bf / A = 95×10³/2327 = 40.8 MPa

[p704] σEd/fy(t) = 40.8/355 = 0.115

[p705] ΔTσ from PD 6695-1-10 Table 4:

[p706] For σEd/fy = 0.115 (interpolating 0.00→+30, 0.25→+20):

[p707] ΔTσ = +25.4°C

[p708] Effective temperature:

[p709] TEd = Tmd + ΔTR + ΔTσ + ΔTε = -5 + 0 + 25.4 + 0

[p710] = +20.4°C

[p711] 5b. Sub-Grade Selection

[p712] Member thickness: t = 6.3 mm

[p713] Steel grade: S355 (EN 10210 hot-finished hollow section)

[p714] From EN 1993-1-10, Table 2.1:

[p715] At TEd = +20.4°C and t = 6.3 mm:

[p716] S355 J0H (Charpy at 0°C): max thickness > 100 mm → t = 6.3 mm OK

[p717] S355 J2H (Charpy at -20°C): max thickness > 100 mm → t = 6.3 mm OK

[p718] Minimum standard sub-grade for hot-finished hollow sections: J0H

[p719] At TEd = +20.4°C, the required Charpy temperature is well above 0°C.

[p720] Adopted sub-grade: S355 J0H (minimum available for hot-finished SHS)

[p721] 6. Blue Book Comparison

[p722] 6a. Member Resistance

[p723] Blue Book SHS 100×100×6.3 S355:

[p724] Npl,Rd = A×fy/γM0 = 2327×355/1.0/10³ = 826.1 kN

[p725] Calculated Npl,Rd = 826.1 kN — matches ✓

[p726] 6b. Bolt Resistance

[p727] Blue Book M20 class 8.8 single shear (threads in shear plane):

[p728] Fv,Rd = αv×fub×As/γM2 = 0.6×800×245/1.25/10³ = 94.1 kN

[p729] Calculated = 94.1 kN — matches ✓

[p730] 6c. Weld Resistance

[p731] Blue Book S355 fillet weld, 6 mm leg (a = 4.24 mm):

[p732] Simplified: fvw,d = 261.7 N/mm², Fw = 1110.4 N/mm

[p733] Directional (longitudinal): Fw,L = 1110.4 N/mm

[p734] Directional (transverse): Fw,T = 1360.0 N/mm (≈ 1.225× longitudinal)

[p735] Transverse/simplified ratio = 1.225 (122.5%)

[p736] The directional method accounts for the higher capacity of transversely

[p737] loaded fillet welds (factor of √2/√3 = 1.155 over simplified for pure transverse).

[p738] 7. Conclusion

[p739] Governing check: Block tearing at 92.7% — ADEQUATE

[p740] Adopted SHS sub-grade: S355 J0H

[p741] Summary Table

[p742] Check                               Demand       Capacity     Util.      Status

[p743] SHS gross tension                   140 kN       826 kN       16.9%      ADEQUATE

[p744] SHS connection (2.5:1 spread)       140 kN       332 kN       42.2%      ADEQUATE

[p745] Tee gross tension                   140 kN       328 kN       42.7%      ADEQUATE

[p746] Tee net tension                     140 kN       215 kN       65.2%      ADEQUATE

[p747] Block tearing                       140 kN       151 kN       92.7%      ADEQUATE

[p748] Bolt shear (group)                  140 kN       188 kN       74.4%      ADEQUATE

[p749] Bolt bearing                        140 kN       161 kN       86.8%      ADEQUATE

[p750] Weld — simplified                   140 kN       420 kN       33.3%      ADEQUATE

[p751] Weld — directional                  140 kN       457 kN       30.6%      ADEQUATE

[p752] References

[p753] BS EN 1993-1-1:2005, Clause 6.2.3 — Tension resistance

[p754] BS EN 1993-1-8:2005, Table 3.4 — Bearing resistance coefficients

[p755] BS EN 1993-1-8:2005, Clause 3.6 — Bolt shear resistance

[p756] BS EN 1993-1-8:2005, Clause 3.10.2 — Block tearing

[p757] BS EN 1993-1-8:2005, Clause 4.5.3.2 — Directional method for fillet welds

[p758] BS EN 1993-1-8:2005, Clause 4.5.3.3 — Simplified method for fillet welds

[p759] BS EN 1993-1-8:2005, Table 4.1 — Correlation factor βw

[p760] BS EN 1993-1-10:2005, Table 2.1 — Maximum element thickness

[p761] PD 6695-1-10:2009, Table 4 — Stress adjustment ΔTσ

[p762] UK NA to BS EN 1993-1-1 — Partial factors γM0 = 1.0, γM2 = 1.25

[p763] SCI P363 — Steel Building Design: Design Data (Blue Book)

[p764] 