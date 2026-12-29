[p578] C079 — Thermal Assessment and Protection Sizing — HEB 340, S355

[p579] 1. Problem Data and Section Properties

[p580] Profile: HEB 340, heated on four sides by ISO 834 standard fire curve.

[p581] Tasks:

[p582] (a) Determine unprotected steel temperature after 30 minutes.

[p583] (b) Determine gypsum-board encasement thickness for R90.

[p584] Critical temperature: theta_cr = 598.5 deg C (given).

[p585] Protection type: hollow gypsum-board encasement, 4-side heating.

[p586] 1a. HEB 340 Section Properties (EN 10034)

[p587] h   = 340 mm        (depth)

[p588] b   = 300 mm        (width)

[p589] tw  = 12.0 mm       (web thickness)

[p590] tf  = 21.5 mm      (flange thickness)

[p591] r   = 27 mm        (root radius)

[p592] A   = 17090 mm2       (cross-section area)

[p593] Mass = 134.0 kg/m

[p594] 1b. Thermal Properties

[p595] Steel (EN 1993-1-2):

[p596] rho_a = 7850 kg/m3

[p597] c_a   = temperature-dependent per EN 1993-1-2, Cl 3.4.1.2 (unprotected calc)

[p598] c_a   = 600 J/(kg K) fixed (protection sizing, as specified)

[p599] Gypsum board (given):

[p600] lambda_p = 0.2 W/(m K)

[p601] c_p      = 1700 J/(kg K)

[p602] rho_p    = 800 kg/m3

[p603] Fire exposure:

[p604] Standard fire curve ISO 834 (EN 1991-1-2, Cl 3.2.1, Eq 3.4)

[p605] Convection coefficient alpha_c = 25 W/(m2 K)  (EN 1991-1-2)

[p606] Surface emissivity epsilon_m = 0.7  (EN 1993-1-2, Cl 2.2)

[p607] Fire emissivity epsilon_f = 1.0  (EN 1991-1-2)

[p608] Stefan-Boltzmann sigma = 5.67e-8 W/(m2 K4)

[p609] 2. Section Factors

[p610] 2a. Contour (Exposed) Perimeter — 4-Side Heating

[p611] Tracing the full exposed surface of the I-section cross-section,

[p612] the contour perimeter comprises (by symmetry, computing full circuit):

[p613] Flange top/bottom faces: 2 x 300 = 600.0 mm

[p614] Flange sides (4 edges): 4 x 21.5 = 86.0 mm

[p615] Flange-to-fillet steps:  4 x [(300-12.0)/2 - 27] = 4 x 117.0 = 468.0 mm

[p616] Web between fillets:     2 x (340 - 2x21.5 - 2x27) = 2 x 243.0 = 486.0 mm

[p617] Fillets (4 x pi/2 x r): 4 x (pi/2 x 27) = 169.6 mm

[p618] P_contour = 600.0 + 86.0 + 468.0 + 486.0 + 169.6

[p619] = 1809.6 mm

[p620] 2b. Box Perimeter — 4-Side Heating

[p621] P_box = 2(h + b) = 2(340 + 300) = 1280 mm

[p622] 2c. Section Factors Am/V

[p623] Am/V = perimeter / cross-section area   (EN 1993-1-2, Table 4.2)

[p624] [Am/V]_contour = 1809.6 / 17090 x 1e3 = 105.9 m-1

[p625] [Am/V]_box     = 1280 / 17090 x 1e3 = 74.9 m-1

[p626] 2d. Shadow Effect (EN 1993-1-2, Cl 4.2.5.1(2))

[p627] For I-section under standard fire exposure:

[p628] k_sh = 0.9 x [Am/V]_box / [Am/V]_contour

[p629] = 0.9 x 74.9 / 105.9

[p630] = 0.6366

[p631] The shadow effect accounts for the reduced radiation heat transfer to

[p632] concave parts of the cross-section (web area between flanges) by relating

[p633] the box profile to the actual exposed contour.

[p634] 3. Unprotected Steel Temperature after 30 Minutes

[p635] 3a. Governing Equations

[p636] EN 1993-1-2, Cl 4.2.5.1, Eq 4.25:

[p637] d_theta_a = k_sh x (Am/V) / (ca x rho_a) x h_net,d x dt

[p638] Net heat flux (EN 1991-1-2, Cl 3.1):

[p639] h_net,d = h_net,c + h_net,r

[p640] h_net,c = alpha_c x (theta_g - theta_a)

[p641] h_net,r = eps_m x eps_f x sigma x [(theta_g+273)^4 - (theta_a+273)^4]

[p642] Standard fire curve (EN 1991-1-2, Eq 3.4):

[p643] theta_g = 20 + 345 x log10(8t + 1)   [t in minutes]

[p644] Steel specific heat (EN 1993-1-2, Cl 3.4.1.2):

[p645] 20  <= theta < 600:  ca = 425 + 7.73e-1 theta - 1.69e-3 theta^2 + 2.22e-6 theta^3

[p646] 600 <= theta < 735:  ca = 666 + 13002 / (738 - theta)

[p647] 735 <= theta < 900:  ca = 545 + 17820 / (theta - 731)

[p648] 900 <= theta <= 1200: ca = 650

[p649] 3b. Numerical Integration

[p650] Method: explicit forward Euler with dt = 0.5 s

[p651] Duration: 30 min = 1800 s

[p652] Section factor used: [Am/V]_contour = 105.9 m-1

[p653] Shadow correction: k_sh = 0.6366

[p654] Temperature development at selected times:

[p655] Time (min)   theta_gas     theta_a           c_a

[p656] (deg C)     (deg C)      (J/kg K)

[p657] 5       576.2       132.0         502.6

[p658] 10       678.3       300.4         564.8

[p659] 15       738.5       462.7         640.6

[p660] 20       781.3       591.2         749.8

[p661] 25       814.6       682.8         901.1

[p662] 30       841.8       732.1        2853.5

[p663] Unprotected steel temperature at 30 min: theta_a = 732.1 deg C

[p664] Time to reach theta_cr = 598.5 deg C (unprotected): ~ 20.3 min

[p665] This confirms the unprotected member fails well before R30,

[p666] let alone R90, making fire protection essential.

[p667] 4. Initial Gypsum-Board Encasement Thickness (R90)

[p668] 4a. Hollow-Encasement Section Factor

[p669] For hollow (box) encasement around the full section:

[p670] Ap/V = inner perimeter of encasement / steel cross-section area

[p671] = P_box / A

[p672] = 1280 / 17090 x 1e3

[p673] = 74.9 m-1

[p674] (EN 1993-1-2, Table 4.3 — box protection, 4-side heating)

[p675] 4b. Protected Member Thermal Model (EN 1993-1-2, Cl 4.2.5.2, Eq 4.22)

[p676] d_theta_a = [lambda_p x Ap/V / (dp x ca x rho_a)] x [1/(1 + phi/3)]

[p677] x (theta_g - theta_a) x dt  -  (e^(phi/10) - 1) x d_theta_g

[p678] where phi = cp x rho_p x dp x Ap/V / (ca x rho_a)

[p679] If d_theta_a < 0, take d_theta_a = 0.

[p680] Using fixed c_a = 600 J/(kg K) for all protection calculations (as specified).

[p681] 4c. Initial Thickness (Without Heat-Storage Correction, phi = 0)

[p682] Setting phi = 0 simplifies Eq 4.22 to:

[p683] d_theta_a = [lambda_p x Ap/V / (dp x ca x rho_a)] x (theta_g - theta_a) x dt

[p684] This gives a conservative (larger) thickness estimate.

[p685] Bisection search for dp where theta_a(90 min) = theta_cr:

[p686] dp =  10.0 mm  ->  theta_a(90 min) =   752.6 deg C  > 598.5 deg C

[p687] dp =  12.0 mm  ->  theta_a(90 min) =   693.4 deg C  > 598.5 deg C

[p688] dp =  14.0 mm  ->  theta_a(90 min) =   641.2 deg C  > 598.5 deg C

[p689] dp =  15.0 mm  ->  theta_a(90 min) =   617.5 deg C  > 598.5 deg C

[p690] dp =  16.0 mm  ->  theta_a(90 min) =   595.3 deg C  <= 598.5 deg C

[p691] dp =  18.0 mm  ->  theta_a(90 min) =   555.2 deg C  <= 598.5 deg C

[p692] dp =  20.0 mm  ->  theta_a(90 min) =   519.8 deg C  <= 598.5 deg C

[p693] Initial protection thickness (phi = 0): dp,0 = 15.9 mm

[p694] 5. Protection Heat-Storage Correction

[p695] 5a. Heat-Capacity Ratio phi

[p696] phi = (cp x rho_p) / (ca x rho_a) x dp x Ap/V

[p697] Evaluating at dp = 16 mm:

[p698] phi = (1700 x 800) / (600 x 7850) x 0.016 x 74.9

[p699] = 0.2887 x 1.1984

[p700] = 0.3460

[p701] The factor 1/(1 + phi/3) = 0.8966

[p702] reduces the direct heat-transfer term.

[p703] The factor (e^(phi/10) - 1) = 0.0352

[p704] introduces a heat-storage subtraction proportional to d_theta_g,

[p705] further delaying the steel temperature rise.

[p706] 5b. Corrected Thickness with Heat Storage

[p707] dp =  10.0 mm  (phi = 0.216)  ->  theta_a(90 min) =   725.2 deg C  > 598.5 deg C

[p708] dp =  12.0 mm  (phi = 0.260)  ->  theta_a(90 min) =   657.9 deg C  > 598.5 deg C

[p709] dp =  14.0 mm  (phi = 0.303)  ->  theta_a(90 min) =   598.3 deg C  <= 598.5 deg C

[p710] dp =  15.0 mm  (phi = 0.324)  ->  theta_a(90 min) =   571.2 deg C  <= 598.5 deg C

[p711] dp =  16.0 mm  (phi = 0.346)  ->  theta_a(90 min) =   545.8 deg C  <= 598.5 deg C

[p712] dp =  18.0 mm  (phi = 0.389)  ->  theta_a(90 min) =   499.7 deg C  <= 598.5 deg C

[p713] dp =  20.0 mm  (phi = 0.433)  ->  theta_a(90 min) =   459.0 deg C  <= 598.5 deg C

[p714] Corrected protection thickness (with heat storage): dp,corr = 14.0 mm

[p715] 5c. Nominal Thickness Selection and Reduction

[p716] Initial thickness (phi = 0):      dp,0    = 15.9 mm

[p717] Corrected thickness (with phi):   dp,corr = 14.0 mm

[p718] Reduction:                         1.9 mm  (11.7%)

[p719] Nominal thickness selection (rounded up to next whole mm):

[p720] Without heat storage: 16 mm -> theta_a(90 min) = 595.3 deg C  ADEQUATE

[p721] With heat storage:    14 mm -> theta_a(90 min) = 598.3 deg C  ADEQUATE

[p722] Selected nominal thickness: dp = 14 mm  (with heat-storage correction)

[p723] Verification: theta_a(90 min) = 598.3 deg C <= 598.5 deg C  -> ADEQUATE

[p724] Reduction from initial nominal (16 mm) to corrected nominal (14 mm):

[p725] = 2 mm  (12.5%)

[p726] 6. Thermal Interpretation

[p727] 6a. Unprotected Member Behaviour

[p728] The unprotected HEB 340 reaches approximately 732 deg C after 30 minutes

[p729] under standard fire exposure. This extremely rapid temperature rise reflects

[p730] the high surface-to-volume ratio of open I-sections: a large exposed contour

[p731] (106 m-1) relative to thermal mass (17090 mm2 steel area).

[p732] The shadow effect provides a modest correction (k_sh = 0.637), because

[p733] while the web-to-flange concavity shields part of the cross-section from

[p734] direct flame radiation, re-radiation between the inner surfaces partially

[p735] compensates. The ratio [Am/V]_box / [Am/V]_contour = 0.707 quantifies

[p736] the geometric reduction before the 0.9 safety margin is applied.

[p737] The heating rate is initially steep (large gas-steel temperature difference)

[p738] and moderates as the steel temperature approaches the gas temperature. The

[p739] fourth-power radiative term dominates at high temperatures, so the net heat

[p740] flux diminishes as the two temperatures converge. A localised retardation

[p741] near 735 deg C corresponds to the alpha-gamma phase transformation peak in

[p742] the specific heat (c_a exceeds 5000 J/kg K briefly), but this transient

[p743] effect is insufficient to provide meaningful fire resistance.

[p744] The unprotected member reaches theta_cr = 598.5 deg C in approximately

[p745] 20 minutes, confirming that unprotected carbon-steel I-sections provide

[p746] negligible fire resistance beyond 15-20 minutes under standard fire exposure.

[p747] 6b. Protected Member Behaviour

[p748] With gypsum-board encasement, the thermal barrier interposes a layer of low

[p749] conductivity (lambda_p = 0.2 W/mK) between the fire and the steel:

[p750] The effective heat flux reaching the steel is reduced by a factor

[p751] proportional to lambda_p / dp. Doubling the protection thickness

[p752] approximately halves the rate of steel temperature rise.

[p753] The steel temperature curve shifts rightward and flattens compared to

[p754] the gas curve: at R90, the gas temperature is approximately

[p755] 1006 deg C while the steel remains below 598.5 deg C.

[p756] During early heating, the gas-steel temperature difference is large,

[p757] driving a net inward heat flow. As the steel warms, the driving

[p758] gradient across the protection diminishes, producing a decelerating

[p759] temperature-time curve for the steel.

[p760] 6c. Heat-Storage Effect

[p761] The protection material possesses its own thermal mass (cp x rho_p x dp).

[p762] As the gas temperature rises, part of the heat conducted inward is absorbed

[p763] by the gypsum board rather than transmitted to the steel. This effect:

[p764] Is captured by the heat-capacity ratio phi in Eq 4.22, which compares

[p765] the protection's thermal capacity to the steel's

[p766] Reduces the required protection thickness by approximately

[p767] 12% (from 15.9 mm to 14.0 mm)

[p768] Becomes more significant for thicker protection (phi increases with dp)

[p769] and for protection materials with high volumetric heat capacity

[p770] Physically, the gypsum board acts as both an insulator (lambda_p/dp term)

[p771] and a thermal capacitor (phi terms). The dual mechanism explains why the

[p772] corrected thickness is always less than the zero-storage estimate: the

[p773] initial calculation ignores the energy absorbed by the protection itself,

[p774] thereby overestimating the heat reaching the steel.

[p775] 7. Summary of Results

[p776] Summary Table

[p777] Item                                                Value          Limit     Status

[p778] Contour perimeter P_cont                       1809.6 mm              --         --

[p779] Box perimeter P_box                              1280 mm              --         --

[p780] [Am/V] contour                                  105.9 m-1             --         --

[p781] [Am/V] box = Ap/V (encasement)                   74.9 m-1             --         --

[p782] Shadow factor k_sh                                 0.6366             --         --

[p783] theta_a unprotected at 30 min                   732.1 C               --         --

[p784] Time to theta_cr (unprotected)                   20.3 min             --         --

[p785] dp initial (no heat storage)                     15.9 mm              --         --

[p786] dp corrected (with heat storage)                 14.0 mm              --         --

[p787] Nominal dp selected                                14 mm              --         --

[p788] theta_a at R90 (selected dp)                    598.3 C        598.5 C     ADEQUATE

[p789] Thickness reduction (heat storage)                1.9 mm              --         --

[p790] References

[p791] EN 1991-1-2:2002, Cl 3.2.1, Eq 3.4    -- Standard fire curve (ISO 834)

[p792] EN 1991-1-2:2002, Cl 3.1, Eq 3.1-3.2   -- Net heat flux (convective + radiative)

[p793] EN 1993-1-2:2005, Cl 2.2               -- Steel surface emissivity (eps_m = 0.7)

[p794] EN 1993-1-2:2005, Cl 3.4.1.2           -- Temperature-dependent specific heat

[p795] EN 1993-1-2:2005, Cl 4.2.5.1, Eq 4.25  -- Unprotected member temperature increment

[p796] EN 1993-1-2:2005, Cl 4.2.5.1(2)        -- Shadow effect correction k_sh

[p797] EN 1993-1-2:2005, Cl 4.2.5.2, Eq 4.22  -- Protected member temperature increment

[p798] EN 1993-1-2:2005, Table 4.2             -- Section factors (unprotected)

[p799] EN 1993-1-2:2005, Table 4.3             -- Section factors (protected)

[p800] 