[p478] C094 — Bolted Angle Connection, Stainless Steel — 100×100×10, Grade 1.4401

[p479] 100x100x10 Angle, Grade 1.4401, 8 M16 Class 50 Bolts

[p480] 1. Materials and Detailing

[p481] Material: Stainless steel grade 1.4401 (Austenitic)

[p482] (Design Manual for Structural Stainless Steel, 3rd Edition, Table 2.2)

[p483] Angle and gusset plate:

[p484] fy  = 220 MPa   (0.2% proof strength)

[p485] fu  = 520 MPa   (ultimate tensile strength)

[p486] E   = 200000 MPa

[p487] Partial factors (Design Manual 3rd Ed, Section 2.3.1):

[p488] gamma_M0 = 1.1  (cross-section resistance)

[p489] gamma_M1 = 1.1  (member buckling resistance)

[p490] gamma_M2 = 1.25  (connection resistance)

[p491] Bolts: 8 x M16, austenitic property class 50

[p492] (Design Manual 3rd Ed, Table 3.3)

[p493] fub = 500 MPa

[p494] d   = 16 mm, d0 = 18 mm (standard clearance hole)

[p495] As  = 157 mm2 (tensile stress area)

[p496] Angle: 100 x 100 x 10 equal angle

[p497] A_gross = 1920 mm2

[p498] Gusset plate: 10 mm thick, grade 1.4401

[p499] 1a. Bolt layout

[p500] Two staggered rows:

[p501] Upper row (Row 1): e2 = 40 mm from upper edge of connected leg

[p502] Lower row (Row 2): e2 = 25 mm from lower edge

[p503] Transverse spacing p2 = 35 mm between rows

[p504] Longitudinal pitch in same row: p1 = 60 mm

[p505] Stagger offset between rows: 30 mm

[p506] Bolt positions (projected onto load axis, from gusset edge):

[p507] Bolt 1 (upper): 30 mm    Bolt 5 (upper): 150 mm

[p508] Bolt 2 (lower): 60 mm    Bolt 6 (lower): 180 mm

[p509] Bolt 3 (upper): 90 mm    Bolt 7 (upper): 210 mm

[p510] Bolt 4 (lower): 120 mm    Bolt 8 (lower): 240 mm

[p511] Total connection length: 270 mm

[p512] (first bolt at 30 mm + last bolt at 240 mm + end distance 30 mm)

[p513] 1b. Edge and spacing verification (EN 1993-1-8, Table 3.3)

[p514] Minimum end distance:   e1,min = 1.2 d0 = 1.2 x 18 = 21.6 mm

[p515] Minimum edge distance:  e2,min = 1.2 d0 = 21.6 mm

[p516] Minimum pitch (same row): p1,min = 2.2 d0 = 2.2 x 18 = 39.6 mm

[p517] End distances:

[p518] e1 (gusset end) = 30 mm >= 21.6 mm -> OK

[p519] e1 (angle end)  = 30 mm >= 21.6 mm -> OK

[p520] Edge distances:

[p521] e2 (upper edge) = 40 mm >= 21.6 mm -> OK

[p522] e2 (lower edge) = 25 mm >= 21.6 mm -> OK

[p523] Longitudinal pitch (same row):

[p524] p1 = 60 mm >= 39.6 mm -> OK

[p525] Transverse pitch:

[p526] p2 = 35 mm (Note: in staggered arrangement, p2 is the gauge

[p527] between rows; for staggered bolts the spacing requirement

[p528] applies to the diagonal pitch, not to p2 directly)

[p529] 2. Angle Resistance

[p530] 2a. Gross section yielding (Design Manual 3rd Ed, Eq 5.14)

[p531] Npl,Rd = A x fy / gamma_M0

[p532] = 1920 x 220 / 1.1

[p533] = 422400 / 1.1

[p534] = 384000 N = 384.0 kN

[p535] 2b. Net section fracture

[p536] Net area determination (EN 1993-1-1, 6.2.2.2):

[p537] For staggered bolt pattern, check both straight and zigzag paths.

[p538] Stagger (longitudinal offset between rows): s = 30 mm

[p539] Gauge (transverse spacing between rows):    g = 35 mm

[p540] Path 1 -- Straight across one row (1 hole):

[p541] An = A_gross - 1 x d0 x t = 1920 - 1 x 18 x 10

[p542] = 1920 - 180 = 1740 mm2

[p543] Path 2 -- Zigzag across both rows (2 holes):

[p544] An = A_gross - 2.d0.t + s^2/(4g).t

[p545] = 1920 - 2 x 18 x 10 + 30^2/(4x35) x 10

[p546] = 1920 - 360 + 64.3

[p547] = 1624.3 mm2

[p548] Critical path: zigzag with An = 1624.3 mm2

[p549] Single angle connected by one leg -- reduction factor

[p550] (EN 1993-1-8, Table 3.12 / Design Manual 3rd Ed, Table 3.9)

[p551] Number of bolts in connection: 8 (>= 3 bolts)

[p552] -> Use beta_3 reduction factor

[p553] p1 (pitch in direction of load, same row) = 60 mm

[p554] p1/d0 = 60/18 = 3.33

[p555] For >= 3 bolts:

[p556] p1 <= 2.5d0 (45 mm): beta_3 = 0.5

[p557] p1 >= 5.0d0 (90 mm): beta_3 = 0.7

[p558] Interpolation: beta_3 = 0.5 + 0.2 x (p1/d0 - 2.5)/(5.0 - 2.5)

[p559] = 0.5 + 0.2 x (3.33 - 2.5)/2.5

[p560] = 0.567

[p561] Net section fracture resistance:

[p562] Nu,Rd = beta_3 x An x fu / gamma_M2

[p563] = 0.567 x 1624.3 x 520 / 1.25

[p564] = 478623 / 1.25

[p565] = 382898 N = 382.9 kN

[p566] 2c. Block tearing resistance (EN 1993-1-8, Clause 3.10.2)

[p567] For eccentric loading (single angle connected by one leg):

[p568] Veff,2,Rd = 0.5.fu.Ant/gamma_M2 + (1/sqrt(3)).fy.Anv/gamma_M0  (Eq 3.9b)

[p569] Note: Agv (gross shear area) used with fy in the shear term.

[p570] Block tear path 1 -- Upper row shear, upper edge tension:

[p571] Shear: from bolt 1 (x=30) to angle end (x=270)

[p572] Lv,gross = 240 mm, n_holes = 4

[p573] Agv = 240 x 10 = 2400 mm2

[p574] Tension: upper edge to upper bolt row

[p575] Lt = 40 mm, Ant = (40 - 0.5x18) x 10 = 310 mm2

[p576] Veff,2 = 0.5 x 520 x 310/1.25

[p577] + (1/sqrt(3)) x 220 x 2400/1.1

[p578] = 64480 + 277128

[p579] = 341608 N = 341.6 kN

[p580] Block tear path 2 -- Lower row shear, lower edge tension:

[p581] Lv,gross = 210 mm, n_holes = 4

[p582] Agv = 210 x 10 = 2100 mm2

[p583] Ant = (25 - 0.5x18) x 10 = 160 mm2

[p584] Veff,2 = 0.5 x 520 x 160/1.25

[p585] + (1/sqrt(3)) x 220 x 2100/1.1

[p586] = 33280 + 242487

[p587] = 275767 N = 275.8 kN

[p588] Block tear path 3 -- Upper row shear, full depth tension:

[p589] Agv = 2400 mm2

[p590] Ant = (100 - 2x0.5x18) x 10 = 820 mm2

[p591] Veff,2 = 0.5 x 520 x 820/1.25

[p592] + (1/sqrt(3)) x 220 x 2400/1.1

[p593] = 170560 + 277128

[p594] = 447688 N = 447.7 kN

[p595] Governing block tearing: lower row path

[p596] Veff,2,Rd = 275.8 kN

[p597] 2d. Angle resistance summary

[p598] Gross yielding:    Npl,Rd    = 384.0 kN

[p599] Net fracture:      Nu,Rd     = 382.9 kN

[p600] Block tearing:     Veff,2,Rd = 275.8 kN

[p601] -> Angle resistance = min = 275.8 kN (block tearing)

[p602] 3. Gusset Plate Resistance

[p603] 3a. Gross section yielding of gusset plate

[p604] Gusset plate width varies from 100 mm at the connected end

[p605] to 240 mm at the last bolt plane.

[p606] Critical (narrowest) gross section at gusset edge:

[p607] A_gross = 100 x 10 = 1000 mm2

[p608] Npl,Rd = A_gross x fy / gamma_M0

[p609] = 1000 x 220 / 1.1

[p610] = 200000 N = 200.0 kN

[p611] 3b. Net section fracture of gusset plate

[p612] Gusset width varies: W(x) = 100 + (240-100)/240 x = 100 + 0.583x

[p613] Net section at each bolt plane (straight and zigzag paths):

[p614] Bolt 1 (x=30, upper): W=117.5 mm

[p615] Straight (1 hole): An = (117.5-18)x10 = 995 mm2

[p616] Min An = 995 mm2 <-- CRITICAL

[p617] Bolt 2 (x=60, lower): W=135.0 mm

[p618] Straight (1 hole): An = (135.0-18)x10 = 1170 mm2

[p619] Zigzag (2 holes):  An = 1054 mm2

[p620] Min An = 1054 mm2

[p621] Bolt 3 (x=90, upper): W=152.5 mm

[p622] Straight (1 hole): An = (152.5-18)x10 = 1345 mm2

[p623] Zigzag (2 holes):  An = 1229 mm2

[p624] Min An = 1229 mm2

[p625] Bolt 4 (x=120, lower): W=170.0 mm

[p626] Straight (1 hole): An = (170.0-18)x10 = 1520 mm2

[p627] Zigzag (2 holes):  An = 1404 mm2

[p628] Min An = 1404 mm2

[p629] Bolt 5 (x=150, upper): W=187.5 mm

[p630] Straight (1 hole): An = (187.5-18)x10 = 1695 mm2

[p631] Zigzag (2 holes):  An = 1579 mm2

[p632] Min An = 1579 mm2

[p633] Bolt 6 (x=180, lower): W=205.0 mm

[p634] Straight (1 hole): An = (205.0-18)x10 = 1870 mm2

[p635] Zigzag (2 holes):  An = 1754 mm2

[p636] Min An = 1754 mm2

[p637] Bolt 7 (x=210, upper): W=222.5 mm

[p638] Straight (1 hole): An = (222.5-18)x10 = 2045 mm2

[p639] Zigzag (2 holes):  An = 1929 mm2

[p640] Min An = 1929 mm2

[p641] Bolt 8 (x=240, lower): W=240.0 mm

[p642] Straight (1 hole): An = (240.0-18)x10 = 2220 mm2

[p643] Zigzag (2 holes):  An = 2104 mm2

[p644] Min An = 2104 mm2

[p645] Critical net section: Bolt 1 (x=30, upper)

[p646] An,crit = 995 mm2

[p647] Net fracture resistance (no eccentricity reduction for gusset):

[p648] Nu,Rd = fu x An / gamma_M2

[p649] = 520 x 995 / 1.25

[p650] = 517400 / 1.25

[p651] = 413920 N = 413.9 kN

[p652] 3c. Block tearing resistance of gusset plate

[p653] (EN 1993-1-8, Clause 3.10.2, Eq 3.9a -- symmetric loading)

[p654] Block bounded by bolt group with two shear planes and one tension plane.

[p655] Upper row shear (from gusset edge to bolt 7):

[p656] Lv = 210 mm, 4 holes

[p657] Agv = 210 x 10 = 2100 mm2

[p658] Lower row shear (from gusset edge to bolt 8):

[p659] Lv = 240 mm, 4 holes

[p660] Agv = 240 x 10 = 2400 mm2

[p661] Total gross shear area:

[p662] Agv = 2100 + 2400 = 4500 mm2

[p663] Tension between rows at far end:

[p664] Lt = 35 mm (gauge between rows, no holes)

[p665] Ant = 35 x 10 = 350 mm2

[p666] Veff,1,Rd = fu.Ant/gamma_M2 + (1/sqrt(3)).fy.Agv/gamma_M0

[p667] = 520 x 350/1.25

[p668] + (1/sqrt(3)) x 220 x 4500/1.1

[p669] = 145600 + 519615

[p670] = 665215 N = 665.2 kN

[p671] 3d. Gusset plate resistance summary

[p672] Gross yielding:    Npl,Rd    = 200.0 kN

[p673] Net fracture:      Nu,Rd     = 413.9 kN

[p674] Block tearing:     Veff,1,Rd = 665.2 kN

[p675] -> Gusset resistance = min = 200.0 kN (gross yielding)

[p676] 4. Bolts and Bearing

[p677] 4a. Bolt shear resistance

[p678] (Design Manual 3rd Ed, Table 3.4 / EN 1993-1-8, Table 3.4)

[p679] Austenitic bolts, property class 50:

[p680] Shear plane through threaded portion -> alpha_v = 0.5

[p681] Fv,Rd = alpha_v x fub x As / gamma_M2

[p682] = 0.5 x 500 x 157 / 1.25

[p683] = 39250 / 1.25

[p684] = 31400 N = 31.4 kN per bolt

[p685] For 8 bolts in single shear:

[p686] Total shear resistance = 8 x 31.4 = 251.2 kN

[p687] 4b. Bearing resistance

[p688] (EN 1993-1-8, Table 3.4)

[p689] Fb,Rd = k1 x alpha_b x fu x d x t / gamma_M2

[p690] Bearing checked on both plies (t_angle = t_gusset = 10 mm).

[p691] fu = 520 MPa (stainless steel plate), fub/fu = 0.962

[p692] Bolt  Row     x(mm)  e2(mm)  alpha_b    k1     Fb,Rd(kN)

[p693] 1   upper     30     40  0.556  2.500    92.4

[p694] 2   lower     60     25  0.861  2.189    125.5

[p695] 3   upper     90     40  0.861  2.500    143.3

[p696] 4   lower    120     25  0.861  2.189    125.5

[p697] 5   upper    150     40  0.861  2.500    143.3

[p698] 6   lower    180     25  0.861  2.189    125.5

[p699] 7   upper    210     40  0.861  2.500    143.3

[p700] 8   lower    240     25  0.556  2.189    80.9

[p701] Total bearing resistance = sum(Fb,Rd) = 979.6 kN

[p702] Minimum individual bearing = 80.9 kN (bolt 8)

[p703] 4c. Bolt group resistance

[p704] Per bolt: min(Fv,Rd, Fb,Rd) for each bolt

[p705] Fv,Rd per bolt = 31.4 kN

[p706] Bolt  Fv,Rd   Fb,Rd   Governing   Value(kN)

[p707] 1   31.4    92.4    Shear       31.4

[p708] 2   31.4    125.5    Shear       31.4

[p709] 3   31.4    143.3    Shear       31.4

[p710] 4   31.4    125.5    Shear       31.4

[p711] 5   31.4    143.3    Shear       31.4

[p712] 6   31.4    125.5    Shear       31.4

[p713] 7   31.4    143.3    Shear       31.4

[p714] 8   31.4    80.9    Shear       31.4

[p715] Total bolt group resistance = 251.2 kN

[p716] 5. Joint Resistance

[p717] Component resistances:

[p718] Angle gross yielding                    384.0 kN

[p719] Angle net fracture                      382.9 kN

[p720] Angle block tearing                     275.8 kN

[p721] Gusset gross yielding                   200.0 kN <-- GOVERNING

[p722] Gusset net fracture                     413.9 kN

[p723] Gusset block tearing                    665.2 kN

[p724] Bolt group (shear/bearing)              251.2 kN

[p725] Joint design resistance:

[p726] NRd = min(all components) = 200.0 kN

[p727] Governing failure mode: Gusset gross yielding

[p728] Joint resistance: NRd = 200.0 kN

[p729] 6. Summary and Conclusions

[p730] Summary Table

[p731] Check                                         Capacity        Util    Status

[p732] Angle gross yielding (Eq 5.14)              384.0 kN          --        OK

[p733] Angle net fracture (Eq 3.10/3.12)           382.9 kN          --        OK

[p734] Angle block tearing (Eq 3.9b)              275.8 kN          --        OK

[p735] Gusset gross yielding                       200.0 kN          --        OK

[p736] Gusset net fracture                         413.9 kN          --        OK

[p737] Gusset block tearing (Eq 3.9a)             665.2 kN          --        OK

[p738] Bolt group (shear + bearing)               251.2 kN          --        OK

[p739] Joint design resistance: 200.0 kN

[p740] Governing mode: Gusset gross yielding

[p741] The stainless steel bolted angle connection with 8 austenitic M16

[p742] class 50 bolts in a staggered arrangement has a design resistance

[p743] of 200.0 kN, governed by gusset gross yielding.

[p744] The stainless steel grade 1.4401 material properties (fy=220 MPa,

[p745] fu=520 MPa) with partial factor gamma_M2=1.25 for connections

[p746] are used throughout per the Design Manual 3rd Edition.

[p747] OVERALL VERDICT: Joint resistance = 200.0 kN

[p748] References

[p749] Design Manual for Structural Stainless Steel, 3rd Edition, Table 2.2 -- Material properties

[p750] Design Manual for Structural Stainless Steel, 3rd Edition, Section 2.3.1 -- Partial factors

[p751] Design Manual for Structural Stainless Steel, 3rd Edition, Table 3.3 -- Bolt properties

[p752] Design Manual for Structural Stainless Steel, 3rd Edition, Table 3.4 -- Bolt shear and bearing

[p753] EN 1993-1-8:2005, Table 3.3 -- Minimum edge and end distances

[p754] EN 1993-1-8:2005, Table 3.4 -- Design bearing resistance

[p755] EN 1993-1-8:2005, Clause 3.10.2 -- Block tearing (Eq 3.9a, 3.9b)

[p756] EN 1993-1-8:2005, Clause 3.10.3, Table 3.12 -- Angles connected by one leg

[p757] EN 1993-1-1:2005, 6.2.2 -- Net section (staggered holes)

[p758] 