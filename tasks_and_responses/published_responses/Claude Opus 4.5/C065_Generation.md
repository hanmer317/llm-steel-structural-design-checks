[p579] C065 — Internal Column, S460M — 356×368×177 UC

[p580] 356x368x177 UC, S460M | Lcr = 4m

[p581] 1. Axial Force and Properties

[p582] Force from above: N_upper = 7775 kN

[p583] Upper beam reactions: 4 x 225 = 900 kN

[p584] Column force between beam levels:

[p585] NEd = 7775 + 4 x 225 = 8675 kN

[p586] (Equal reactions on all four sides: no out-of-balance moments.)

[p587] (Beam reactions applied 100mm from column face per SN048b,

[p588] but balanced reactions produce no moment.)

[p589] Section: 356x368x177 UC

[p590] h = 368.2, bf = 372.6, tw = 14.4, tf = 23.8 mm

[p591] A = 22600 mm2

[p592] Iy = 57200 x 10^4 mm4, Iz = 20500 x 10^4 mm4

[p593] iy = 159.0 mm, iz = 95.3 mm

[p594] S460M (EN 10025-4): tf = 23.8 mm <= 40 -> fy = 460 MPa, fu = 540 MPa

[p595] epsilon = sqrt(235/460) = 0.7148

[p596] NEd = 8675 kN

[p597] 2. Classification

[p598] Flange outstand (Table 5.2, compression):

[p599] c = (bf - tw - 2r)/2 = (372.6 - 14.4 - 2x15.2)/2 = 163.9 mm

[p600] c/tf = 163.9 / 23.8 = 6.89

[p601] Class 1 limit: 9e = 9 x 0.7148 = 6.43

[p602] Class 2 limit: 10e = 10 x 0.7148 = 7.15

[p603] Class 3 limit: 14e = 14 x 0.7148 = 10.01

[p604] c/tf = 6.89 -> Class 2 flange

[p605] Web (Table 5.2, compression):

[p606] d/tw = 290.2 / 14.4 = 20.15

[p607] Class 1 limit: 33e = 33 x 0.7148 = 23.59

[p608] Class 2 limit: 38e = 38 x 0.7148 = 27.16

[p609] Class 3 limit: 42e = 42 x 0.7148 = 30.02

[p610] d/tw = 20.15 -> Class 1 web

[p611] Overall section: Class 2

[p612] 3. Compression Resistance

[p613] BS EN 1993-1-1, 6.2.4:

[p614] Nc,Rd = A x fy / gM0 = 22600 x 460 / 1.0 / 1000 = 10396.0 kN

[p615] NEd = 8675 kN (83.4%) -> OK

[p616] Cross-section compression: 83.4%

[p617] 4. Minor Axis Buckling

[p618] Minor axis governs for UC (iz < iy).

[p619] Lcr = 4000 mm

[p620] lambda_z = Lcr / iz = 4000 / 95.3 = 41.97

[p621] lambda_1 = pi x sqrt(E/fy) = pi x sqrt(210000/460) = 67.12

[p622] lambda_bar_z = 41.97 / 67.12 = 0.6253

[p623] h/b = 368.2/372.6 = 0.99 <= 1.2, tf = 23.8 <= 40

[p624] Table 6.2: Rolled I, h/b <= 1.2, about z-z -> curve c (alpha = 0.49)

[p625] Phi_z = 0.5[1 + 0.49(0.6253 - 0.2) + 0.6253^2]

[p626] = 0.5[1 + 0.2084 + 0.3910] = 0.7997

[p627] chi_z = 1/(0.7997 + sqrt(0.6395 - 0.3910)) = 0.7703

[p628] Nb,Rd = chi_z x A x fy / gM1 = 0.7703 x 22600 x 460 / 1000 = 8007.9 kN

[p629] NEd = 8675 kN (108.3%) -> FAIL

[p630] (Major axis check for completeness:)

[p631] lambda_bar_y = 0.3748, chi_y = 0.9360, Nb,y = 9730.2 kN

[p632] Minor axis governs: Nb,Rd = 8007.9 kN

[p633] Minor axis buckling: Nb,Rd = 8007.9 kN (108.3%)

[p634] 5. Weight Comparison

[p635] S460M section: 356x368x177 UC -> 177 kg/m

[p636] S355 section:  356x406x235 UC -> 235 kg/m

[p637] Mass saving = 235 - 177 = 58 kg/m

[p638] Percentage saving = 58 / 235 x 100 = 24.7%

[p639] Using S460M steel instead of S355 achieves a 24.7% mass saving

[p640] (58 kg/m lighter per storey height).

[p641] Engineering interpretation:

[p642] The higher yield strength of S460M (460 vs 355 MPa, 30%% increase)

[p643] permits a significantly lighter section for the same axial capacity.

[p644] The mass reduction of 24.7% demonstrates the benefit of higher

[p645] strength steel in heavily loaded columns where buckling does not

[p646] govern excessively (buckling reduction factor is less affected by

[p647] steel grade since E is constant).

[p648] 6. Summary and Conclusion

[p649] Summary Table

[p650] Check                                    Capacity        Util    Status

[p651] Classification                            Class 2          --        OK

[p652] Cross-section compression              10396.0 kN       83.4%        OK

[p653] Minor axis buckling                     8007.9 kN      108.3%      FAIL

[p654] Mass saving vs S355                       58 kg/m       24.7%        --

[p655] Governing: Minor axis buckling at 108.3%

[p656] 356x368x177 UC in S460M is INADEQUATE.

[p657] Mass saving of 24.7% compared with 356x406x235 UC in S355.

[p658] References

[p659] BS EN 1993-1-1:2005, Table 5.2 -- Classification

[p660] BS EN 1993-1-1:2005, 6.2.4 -- Compression resistance

[p661] BS EN 1993-1-1:2005, 6.3.1 -- Flexural buckling

[p662] BS EN 1993-1-1:2005, Table 6.2 -- Buckling curves

[p663] BS EN 1993-1-12:2007 -- High strength steels

[p664] EN 10025-4 -- S460M material properties

[p665] UK NA to BS EN 1993-1-1, Table NA.1 -- Partial factors

[p666] NCCI SN048b -- Eccentricity of beam reactions

[p667] SCI P363 -- Steel section properties