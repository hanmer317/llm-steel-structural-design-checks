[p726] C121 — Bracing Attachment in Tension (C-Weld)

[p727] C121 -- Bracing Attachment in Tension

[p728] 

[p729] 1. Reference Data

[p730] 

[p731] Brace: UC 152 × 152 × 30 (S355)

[p732] Column: UC 356 × 368 × 129 (S355)

[p733] 

[p734]   S355: fy = 355.0 MPa, fu = 510.0 MPa

[p735]   γM0 = 1.0, γM2 = 1.25

[p736]   βw = 0.9 (S355)

[p737] 

[p738] Bolts: M20 class 8.8, d0 = 22 mm, As = 245 mm²

[p739]   N_Ed = 200.0 kN (tension)

[p740] 

[p741] Gusset: 16.0mm S355, e1 = 40.0mm, e2 = 71.0mm

[p742] Tab: 12.5mm × 125.0mm S355, e1 = 36.0mm, e2 = 35.0mm

[p743] Bolt layout: 3×2, p1 = 55.0mm, p2 = 55.0mm

[p744] 

[p745] 

[p746] 2. Bolt Group Resistance

[p747] (SS EN 1993-1-8 Table 3.4)

[p748] 

[p749]   Force per bolt = 200.0/6 = 33.33 kN

[p750] 

[p751]   Bolt shear (single threaded plane):

[p752]   Fv,Rd = 0.6 × fub × As / γM2 = 0.6 × 800 × 245 / 1.25

[p753]         = 94.1 kN

[p754]   Utilisation = 33.33 / 94.1 = 35.4%

[p755]   Bolt shear: ADEQUATE (35.4%)

[p756] 

[p757]   Tab plate bearing (t = 12.5mm):

[p758]   αb = min(0.545, 0.583, 1.569, 1.0) = 0.545

[p759]   k1 = min(2.755, 1.800, 2.5) = 1.800

[p760]   Fb,Rd = 100.1 kN

[p761] 

[p762]   Gusset plate bearing (t = 16.0mm):

[p763]   αb = min(0.606, 0.583, 1.569, 1.0) = 0.583

[p764]   k1 = min(7.336, 1.800, 2.5) = 1.800

[p765]   Fb,Rd = 137.1 kN

[p766] 

[p767]   Governing: 100.1 kN

[p768]   Utilisation = 33.33 / 100.1 = 33.3%

[p769]   Bearing: ADEQUATE (33.3%)

[p770] 

[p771] 

[p772] 3. Tab Plate Tension and Block Tearing

[p773] 

[p774]   Gross tension:

[p775]   A_gross = 125.0 × 12.5 = 1562.5 mm²

[p776]   Npl,Rd = 1562.5 × 355.0 / 1.0 / 1000 = 554.7 kN

[p777] 

[p778]   Net tension:

[p779]   A_net = (125.0 - 2×22) × 12.5 = 1012.5 mm²

[p780]   Nu,Rd = 0.9 × 1012.5 × 510.0 / 1.25 = 371.8 kN

[p781] 

[p782]   Governing: min(554.7, 371.8) = 371.8 kN

[p783]   Utilisation = 53.8%

[p784]   Tab tension: ADEQUATE (53.8%)

[p785] 

[p786]   Block tearing:

[p787]   Shear length (per column): e1 + 2p1 = 36.0 + 2×55.0 = 146 mm

[p788]   Net shear length: 146 - 2.5×22 = 91 mm

[p789]   Anv (2 planes) = 2 × 91 × 12.5 = 2275 mm²

[p790]   Ant (net tension) = (125.0 - 2×22) × 12.5 = 1012 mm²

[p791] 

[p792]   Veff,1,Rd = fu×Ant/γM2 + fy×Anv/(√3×γM0)

[p793]            = 510.0×1012/1.25/1000 + 355.0×2275/(√3×1.0)/1000

[p794]            = 413.1 + 466.3

[p795]            = 879.4 kN

[p796] 

[p797]   Utilisation = 200.0 / 879.4 = 22.7%

[p798]   Block tearing: ADEQUATE (22.7%)

[p799] 

[p800] 

[p801] 4. Gusset Plate Tension

[p802] 

[p803]   Spread length: 2 × p1 = 2 × 55.0 = 110 mm

[p804]   Width at first row: p2 + 2×e2 = 55.0 + 2×71.0 = 197 mm

[p805]   30° spread addition: 2 × 110 × tan(30°) = 127.0 mm

[p806]   Effective width at last row: 197 + 127.0 = 324.0 mm

[p807] 

[p808]   Gross tension:

[p809]   A = 324.0 × 16.0 = 5184.3 mm²

[p810]   Npl,Rd = 1840.4 kN

[p811] 

[p812]   Net tension at first bolt row:

[p813]   A_net = (197 - 2×22) × 16.0 = 2448 mm²

[p814]   Nu,Rd = 0.9 × 2448 × 510.0 / 1.25 = 898.9 kN

[p815] 

[p816]   Governing: min(1840.4, 898.9) = 898.9 kN

[p817]   Utilisation = 22.2%

[p818]   Gusset tension: ADEQUATE (22.2%)

[p819] 

[p820] 

[p821] 5. Tab-to-Brace Weld

[p822] (SS EN 1993-1-8 Cl 4.5.3.3 — Simplified method)

[p823] 

[p824]   fvw,d = fu / (√3 × βw × γM2) = 510.0 / (√3 × 0.9 × 1.25)

[p825]         = 261.7 N/mm²

[p826] 

[p827]   Total weld length: 2×190.0 + 125.0 = 505 mm

[p828]   Fw,Rd = fvw,d × a × L = 261.7 × 4.2 × 505 / 1000

[p829]         = 555.1 kN

[p830] 

[p831]   Utilisation = 200.0 / 555.1 = 36.0%

[p832]   Tab weld: ADEQUATE (36.0%)

[p833] 

[p834] 

[p835] 6. Supporting C-Shaped Weld Group

[p836] (Elastic method — direct shear + eccentric moment)

[p837] 

[p838]   C-weld dimensions: b = 169.1mm, d = 444.3mm, n = 8.0mm

[p839]   Vertical segment: 428.3 mm

[p840]   Horizontal segments: 2 × 161.1 = 322.2 mm

[p841]   Total: 750.5 mm

[p842]   Eccentricity: e = 159.63 mm

[p843]   Force angle: θ = 47.0° to horizontal

[p844] 

[p845]   Fx = 200.0×cos47.0° = 136.40 kN

[p846]   Fy = 200.0×sin47.0° = 146.27 kN

[p847] 

[p848]   x_bar (centroid from vertical line):

[p849]     = (Lv×0 + 2×Lh×88.5) / L_total

[p850]     = 28530.8 / 750.5 = 38.02 mm

[p851] 

[p852]   y_bar (centroid from top, y=0):

[p853]     = (Lv×d/2 + Lh×0 + Lh×d) / L_total

[p854]     = (95146.8 + 0 + 71576.7) / 750.5 = 222.15 mm

[p855] 

[p856]   Second moments about centroid:

[p857]     Ix = 22448082 mm³

[p858]     Iy = 2138627 mm³

[p859]     Ip = Ix + Iy = 24586709 mm³

[p860] 

[p861]   M = N × e = 200.0 × 159.63 = 31926.0 kN·mm

[p862] 

[p863]   Direct stresses per mm:

[p864]     fx = 136.40×10³ / 750.5 = 181.75 N/mm

[p865]     fy = 146.27×10³ / 750.5 = 194.90 N/mm

[p866] 

[p867]   Critical point: Top horiz far end

[p868]     fx_total = 470.2 N/mm

[p869]     fy_total = 365.1 N/mm

[p870]     f_R = √(470.2² + 365.1²) = 595.3 N/mm

[p871] 

[p872]   fvw,d = 261.7 N/mm²

[p873]   Fw,Rd = fvw,d × a = 261.7 × 4.2 = 1099.3 N/mm

[p874] 

[p875]   Utilisation = 595.3 / 1099.3 = 54.2%

[p876]   C-shaped weld: ADEQUATE (54.2%)

[p877] 

[p878] 

[p879] 7. Compression Branch Applicability

[p880] 

[p881]   The stated action is tensile (200 kN tension).

[p882]   Compression buckling is outside this task scope.

[p883]   No compression verification applies to the stated action case.

[p884] 

[p885] 

[p886] 8. Verification Conclusion

[p887] 

[p888] SUMMARY TABLE

[p889] Check                                              Value  Status

[p890] • --------------------------------------------  ----------  ---------------

[p891]   Bolt shear                                       35.4%  ADEQUATE

[p892]   Bolt bearing                                     33.3%  ADEQUATE

[p893]   Tab tension                                      53.8%  ADEQUATE

[p894]   Block tearing                                    22.7%  ADEQUATE

[p895]   Gusset tension                                   22.2%  ADEQUATE

[p896]   Tab-to-brace weld                                36.0%  ADEQUATE

[p897]   C-shaped weld                                    54.2%  ADEQUATE

[p898] 

[p899]   ALL CHECKS ADEQUATE (governing: C-shaped weld at 54.2%)

[p900] 

[p901] REFERENCES

[p902] • SS EN 1993-1-1:2005 + Singapore NA: General rules

[p903] • SS EN 1993-1-8:2005 + Singapore NA: Design of joints

[p904] • SS EN 1993-1-8 Table 3.4: Bearing resistance

[p905] • SS EN 1993-1-8 Cl 3.10.2: Block tearing

[p906] • SS EN 1993-1-8 Cl 4.5.3.3: Simplified weld method

[p907] • SS EN 1993-1-1 Cl 6.2.3: Tension resistance