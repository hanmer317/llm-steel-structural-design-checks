[p653] C093 — Fillet Weld Group Design — C-Shape Welds, Grade 1.4401

[p654] 1. Material and Resistance Basis

[p655] 1a. Parent Metal Properties

[p656] Grade 1.4401 (austenitic stainless steel)

[p657] (Ref: Design Manual for Structural Stainless Steel, 3rd Ed., Table 2.2)

[p658] fy = 220 N/mm² (0.2% proof stress)

[p659] fu = 520 N/mm² (ultimate tensile strength)

[p660] E = 200000 N/mm²

[p661] Weld metal: yield and ultimate tensile strengths exceed those of the parent metal (stated).

[p662] Therefore the parent metal properties govern the weld design.

[p663] 1b. Resistance Factor

[p664] (Ref: Design Manual 3rd Ed., Table 2.4)

[p665] γM2 = 1.25 (for joints, bolts and welds)

[p666] 1c. Simplified Method Resistance

[p667] (Ref: EN 1993-1-8:2005, Clause 4.5.3.3; Design Manual 3rd Ed., Section 8.4.2)

[p668] Correlation factor βw = 1.0 (austenitic stainless steel, Design Manual Table 8.2)

[p669] Design shear strength of weld:

[p670] fvw,d = fu / (√3 × βw × γM2)

[p671] = 520 / (√3 × 1.0 × 1.25)

[p672] = 520 / 2.165

[p673] = 240.18 N/mm²

[p674] 1d. Basic-Strength Method Criteria

[p675] (Ref: EN 1993-1-8:2005, Clause 4.5.3.2; Design Manual 3rd Ed., Section 8.4.1)

[p676] For the basic (directional) method, the acceptance criteria are:

[p677] √(σ⊥² + 3(τ⊥² + τ‖²)) ≤ fu / (βw × γM2)

[p678] σ⊥ ≤ 0.9 × fu / γM2 (conservative limit as specified in problem)

[p679] fu/(βw × γM2) = 520/(1.0 × 1.25) = 416.00 N/mm²

[p680] 0.9 × fu/γM2 = 0.9 × 520/1.25 = 374.40 N/mm²

[p681] 2. Elastic Joint Analysis — Weld Group Properties

[p682] 2a. Weld Group Geometry

[p683] Each weld group is a C-shape in the y-z plane:

[p684] Bottom horizontal run: 175 mm (along y)

[p685] Vertical run: 250 mm (along z)

[p686] Top horizontal run: 175 mm (along y)

[p687] The C-shape opens toward the column (positive y direction).

[p688] The vertical run is at the far end from the column.

[p689] Coordinate system (per weld group):

[p690] y: horizontal, positive away from column

[p691] z: vertical, positive downwards

[p692] Origin: at left end of bottom horizontal (column face)

[p693] Horizontal run length: L_h = 175 mm (×2)

[p694] Vertical run length: L_v = 250 mm

[p695] Total weld length per group: L = 2×175 + 250 = 600 mm

[p696] 2b. Weld Group Centroid

[p697] Using line-element model (per unit throat):

[p698] Segment centroids:

[p699] Bottom horiz: length = 175, centroid at (ȳ, z̄) = (87.5, 0)

[p700] Vertical:     length = 250, centroid at (ȳ, z̄) = (175, 125)

[p701] Top horiz:    length = 175, centroid at (ȳ, z̄) = (87.5, 250)

[p702] ȳG = Σ(Li × ȳi) / ΣLi

[p703] = (175×87.5 + 250×175 + 175×87.5) / 600

[p704] = 74375.0 / 600

[p705] = 123.96 mm (from column face)

[p706] z̄G = Σ(Li × z̄i) / ΣLi

[p707] = (175×0 + 250×125 + 175×250) / 600

[p708] = 75000.0 / 600

[p709] = 125.00 mm (from bottom)

[p710] 2c. Second Moments of Area (per unit throat)

[p711] Iy (about horizontal centroidal axis, z-direction moments):

[p712] Bottom horiz: Iy = 0 + 175 × (0.0 - 125.00)² = 2734375.0 mm³

[p713] Vertical:     Iy = 250³/12 + 250 × (125.0 - 125.00)²

[p714] = 1302083.3 + 0.0 = 1302083.3 mm³

[p715] Top horiz:    Iy = 0 + 175 × (250.0 - 125.00)² = 2734375.0 mm³

[p716] Iy,total = 6770833.3 mm³

[p717] Iz (about vertical centroidal axis, y-direction moments):

[p718] Bottom horiz: Iz = 175³/12 + 175 × (87.5 - 123.96)²

[p719] = 446614.6 + 232611.8 = 679226.3 mm³

[p720] Vertical:     Iz = 0 + 250 × (175.0 - 123.96)² = 651312.9 mm³

[p721] Top horiz:    Iz = 175³/12 + 175 × (87.5 - 123.96)²

[p722] = 446614.6 + 232611.8 = 679226.3 mm³

[p723] Iz,total = 2009765.6 mm³

[p724] Polar second moment: Ip = Iy + Iz = 6770833.3 + 2009765.6 = 8780599.0 mm³

[p725] 2d. Forces Per Weld Group

[p726] Total applied forces:

[p727] Nx = -20 kN (out-of-plane)

[p728] Ny = 30 kN (horizontal, in-plane)

[p729] Nz = 300 kN (vertical, z positive downwards)

[p730] Two identical groups share the loading equally:

[p731] Fx = -20/2 = -10.0 kN (per group)

[p732] Fy = 30/2 = 15.0 kN (per group)

[p733] Fz = 300/2 = 150.0 kN (per group)

[p734] 2e. Eccentricities and Moments

[p735] Load position relative to weld group:

[p736] Column CL is 100 mm behind column face in -y direction

[p737] Load line is 300 mm from column CL in +y direction

[p738] → Load line is 300 - 100 = 200 mm from column face (y = 0)

[p739] Weld group centroid at ȳG = 123.96 mm from column face

[p740] Eccentricity in y: ey = 200 - 123.96 = 76.04 mm

[p741] Load point is 140 mm above weld group centroid

[p742] Eccentricity in z: ez = -140 mm (above centroid)

[p743] In-plane torque about weld-group centroid (per group):

[p744] T = Fz × ey - Fy × ez

[p745] = 150.0 × 76.04 - (15.0) × (-140.0)

[p746] = 11406.2 - (-2100.0)

[p747] = 13506.2 kN·mm

[p748] Out-of-plane loading:

[p749] e_xc = 0 (stated: effective load point is in the plane of each weld group)

[p750] Fx = -10.0 kN acts perpendicular to the weld plane

[p751] This produces only direct stress perpendicular to the weld throat,

[p752] distributed uniformly over the weld group.

[p753] 2f. Weld Force Components at Critical Point

[p754] Direct forces per unit weld length (per unit throat):

[p755] fy,direct = Fy/L = 15.0×10³/600 = 25.00 N/mm

[p756] fz,direct = Fz/L = 150.0×10³/600 = 250.00 N/mm

[p757] fx,direct = Fx/L = -10.0×10³/600 = -16.67 N/mm

[p758] Candidate critical points (corners of C-shape):

[p759] Centroid at (123.96, 125.00)

[p760] bottom-left (column face, bottom): (0, 0), Δy=-123.96, Δz=-125.00, r=176.04 mm

[p761] bottom-right: (175, 0), Δy=51.04, Δz=-125.00, r=135.02 mm

[p762] top-right: (175, 250), Δy=51.04, Δz=125.00, r=135.02 mm

[p763] top-left (column face, top): (0, 250), Δy=-123.96, Δz=125.00, r=176.04 mm

[p764] Maximum radial distance: r_max = 176.04 mm at bottom-left (column face, bottom)

[p765] 2g. Forces at All Corner Points

[p766] Point: bottom-left (column face, bottom) (0, 0)

[p767] Δy = -123.96 mm, Δz = -125.00 mm

[p768] fy,moment = T×(-Δz)/Ip = 13506.2×10³×(125.00)/8780599.0 = 192.27 N/mm

[p769] fz,moment = T×(Δy)/Ip = 13506.2×10³×(-123.96)/8780599.0 = -190.67 N/mm

[p770] fy,total = 25.00 + 192.27 = 217.27 N/mm

[p771] fz,total = 250.00 + -190.67 = 59.33 N/mm

[p772] fx = -16.67 N/mm (direct only)

[p773] f_resultant = √(-16.67² + 217.27² + 59.33²) = 225.84 N/mm

[p774] Point: bottom-right (175, 0)

[p775] Δy = 51.04 mm, Δz = -125.00 mm

[p776] fy,moment = T×(-Δz)/Ip = 13506.2×10³×(125.00)/8780599.0 = 192.27 N/mm

[p777] fz,moment = T×(Δy)/Ip = 13506.2×10³×(51.04)/8780599.0 = 78.51 N/mm

[p778] fy,total = 25.00 + 192.27 = 217.27 N/mm

[p779] fz,total = 250.00 + 78.51 = 328.51 N/mm

[p780] fx = -16.67 N/mm (direct only)

[p781] f_resultant = √(-16.67² + 217.27² + 328.51²) = 394.22 N/mm

[p782] Point: top-right (175, 250)

[p783] Δy = 51.04 mm, Δz = 125.00 mm

[p784] fy,moment = T×(-Δz)/Ip = 13506.2×10³×(-125.00)/8780599.0 = -192.27 N/mm

[p785] fz,moment = T×(Δy)/Ip = 13506.2×10³×(51.04)/8780599.0 = 78.51 N/mm

[p786] fy,total = 25.00 + -192.27 = -167.27 N/mm

[p787] fz,total = 250.00 + 78.51 = 328.51 N/mm

[p788] fx = -16.67 N/mm (direct only)

[p789] f_resultant = √(-16.67² + -167.27² + 328.51²) = 369.02 N/mm

[p790] Point: top-left (column face, top) (0, 250)

[p791] Δy = -123.96 mm, Δz = 125.00 mm

[p792] fy,moment = T×(-Δz)/Ip = 13506.2×10³×(-125.00)/8780599.0 = -192.27 N/mm

[p793] fz,moment = T×(Δy)/Ip = 13506.2×10³×(-123.96)/8780599.0 = -190.67 N/mm

[p794] fy,total = 25.00 + -192.27 = -167.27 N/mm

[p795] fz,total = 250.00 + -190.67 = 59.33 N/mm

[p796] fx = -16.67 N/mm (direct only)

[p797] f_resultant = √(-16.67² + -167.27² + 59.33²) = 178.26 N/mm

[p798] Critical point: bottom-right

[p799] Maximum resultant force per unit length: f_R = 394.22 N/mm (per unit throat)

[p800] 3. Simplified Throat Sizing

[p801] (Ref: EN 1993-1-8:2005, Clause 4.5.3.3; Design Manual 3rd Ed.)

[p802] 3a. Required Throat

[p803] For the simplified method, the resultant force per unit length must not exceed:

[p804] fw,Ed ≤ fvw,d × a

[p805] where a is the throat thickness.

[p806] Rearranging: a ≥ fw,Ed / fvw,d

[p807] a_req = f_R / fvw,d = 394.22 / 240.18 = 1.64 mm

[p808] 3b. Long-Weld Reduction

[p809] (Ref: EN 1993-1-8:2005, Clause 4.11)

[p810] Long-weld reduction factor βLw applies when L > 150a:

[p811] Longest single run: L_v = 250 mm

[p812] For a ≈ 2 mm: 150a = 150×2 = 300 mm

[p813] 250 mm < 300 mm → No long-weld reduction required

[p814] βLw = 1.0

[p815] 3c. Throat Selection (Simplified Method)

[p816] Required throat: a_req = 1.64 mm

[p817] Rounded up: a = 2 mm

[p818] Check: fw,Ed / (fvw,d × a) = 394.22 / (240.18 × 2)

[p819] = 394.22 / 480.36 = 0.821 ≤ 1.0 OK

[p820] For right-angle equal-leg fillet weld: leg = a × √2 = 2 × √2 = 2.8 mm

[p821] Simplified method: a = 2 mm throat (82.1% utilisation)

[p822] 4. Basic-Strength (Directional) Method — Throat Sizing

[p823] (Ref: EN 1993-1-8:2005, Clause 4.5.3.2; Design Manual 3rd Ed., Section 8.4.1)

[p824] 4a. Stress Resolution on Weld Throat

[p825] For a right-angle equal-leg fillet weld, the throat plane is at 45° to the weld legs.

[p826] The weld force components at the critical point (per unit throat per unit length) are:

[p827] fy = 217.27 N/mm (in-plane, along y)

[p828] fz = 328.51 N/mm (in-plane, along z)

[p829] fx = -16.67 N/mm (perpendicular to weld plane)

[p830] At the critical point, resolving onto the weld throat plane:

[p831] For a horizontal weld segment (run along y-axis):

[p832] Force perpendicular to weld axis (in y-z plane): fz component

[p833] Force parallel to weld axis: fy component

[p834] Force perpendicular to weld plane: fx component

[p835] For right-angle fillet weld at 45° throat:

[p836] σ⊥ = (fz × sin45° + fx × sin45°) / a = (fz + fx) / (a√2)

[p837] τ⊥ = (fz × cos45°) / a = fz / (a√2)

[p838] τ‖ = fy / a

[p839] 4b. Trial Throat Size

[p840] Critical point forces (magnitudes):

[p841] |fz| = 328.51 N/mm (perpendicular to horiz weld, in-plane)

[p842] |fy| = 217.27 N/mm (parallel to horiz weld)

[p843] |fx| = 16.67 N/mm (out-of-plane)

[p844] Horizontal weld orientation (governs if weld runs along y):

[p845] Required throat: a = 1.64 mm

[p846] σ⊥ = (328.51 + 16.67) / (1.64 × √2) = 148.71 N/mm²

[p847] τ⊥ = |328.51 - 16.67| / (1.64 × √2) = 134.35 N/mm²

[p848] τ‖ = 217.27 / 1.64 = 132.38 N/mm²

[p849] √(σ⊥² + 3(τ⊥² + τ‖²)) = 358.93 ≤ 416.00 N/mm²

[p850] σ⊥ = 148.71 ≤ 374.40 N/mm² (0.9fu/γM2)

[p851] Vertical weld orientation (governs if weld runs along z):

[p852] Required throat: a = 1.64 mm

[p853] σ⊥ = (217.27 + 16.67) / (1.64 × √2) = 100.78 N/mm²

[p854] τ⊥ = |217.27 - 16.67| / (1.64 × √2) = 86.42 N/mm²

[p855] τ‖ = 328.51 / 1.64 = 200.15 N/mm²

[p856] √(σ⊥² + 3(τ⊥² + τ‖²)) = 390.82 ≤ 416.00 N/mm²

[p857] σ⊥ = 100.78 ≤ 374.40 N/mm² (0.9fu/γM2)

[p858] Governing orientation: horizontal weld

[p859] Required throat (basic-strength): a = 1.64 mm

[p860] 4c. Rounded Selection and Verification

[p861] Rounded up: a = 2 mm

[p862] Verification with a = 2 mm:

[p863] Horizontal weld at critical point:

[p864] σ⊥ = 122.04 N/mm² ≤ 374.40 → OK

[p865] √(σ⊥² + 3(τ⊥² + τ‖²)) = 294.56 ≤ 416.00 → OK

[p866] Vertical weld at critical point:

[p867] σ⊥ = 82.71 N/mm² ≤ 374.40 → OK

[p868] √(σ⊥² + 3(τ⊥² + τ‖²)) = 320.74 ≤ 416.00 → OK

[p869] Simplified method check with a = 2 mm:

[p870] fw,Ed/(fvw,d × a) = 394.22/(240.18×2) = 0.821 ≤ 1.0 OK

[p871] Practical selection: a = 2 mm throat

[p872] Equal-leg fillet weld: leg = a√2 = 2×√2 = 2.8 mm

[p873] Adopt 3 mm leg fillet weld (a = 2 mm throat)

[p874] Simplified method: a = 2 mm throat required (82.1% util. at a=2)

[p875] Basic-strength method: a = 1.64 mm → adopt a = 2 mm throat

[p876] Practical selection: 3 mm leg (2 mm throat) equal-leg fillet weld — ADEQUATE

[p877] Summary Table

[p878] Check                                    Value           Limit           Status

[p879] Material 1.4401 fu                       520 N/mm²       --              DM 3rd Ed

[p880] βw (stainless)                           1.0             --              Table 8.2

[p881] γM2                                      1.25            --              Table 2.4

[p882] fvw,d (simplified)                       240.2 N/mm²     --              Cl 4.5.3.3

[p883] Weld group L per group                   600 mm          --              C-shape

[p884] In-plane torque T                        13506 kN·mm     --              per group

[p885] Max resultant force fR                   394.2 N/mm      --              bottom-right

[p886] Simplified a_req                         1.64 mm         --              --

[p887] Basic-strength a_req                     1.64 mm         --              --

[p888] Adopted throat a                         2 mm            --              ADEQUATE

[p889] References

[p890] EN 1993-1-8:2005, Clause 4.5.3.2 — Directional (basic-strength) method for fillet welds

[p891] EN 1993-1-8:2005, Clause 4.5.3.3 — Simplified method for fillet welds

[p892] EN 1993-1-8:2005, Clause 4.11 — Long-weld reduction factor

[p893] Design Manual for Structural Stainless Steel, 3rd Ed., Section 8.4 — Fillet weld design

[p894] Design Manual for Structural Stainless Steel, 3rd Ed., Table 2.2 — Material properties (1.4401)

[p895] Design Manual for Structural Stainless Steel, 3rd Ed., Table 2.4 — Partial factors (γM2)

[p896] Design Manual for Structural Stainless Steel, 3rd Ed., Table 8.2 — Correlation factor βw