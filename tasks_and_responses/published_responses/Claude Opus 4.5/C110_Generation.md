[p614] C110 — Tension Rod Weld Arrangements (Flare Groove + Fillet)

[p615] C110 -- Tension Rod Weld Arrangements Verification

[p616] 

[p617] 1. Material and Rod Resistance

[p618] 

[p619] Tension rod: 50 mm diameter, S275

[p620]   R = d/2 = 25 mm

[p621]   A = πd²/4 = π×50.0²/4 = 1963.5 mm²

[p622]   fy = 275.0 MPa (specified), fu = 430.0 MPa

[p623] 

[p624] Applied tension = 200 kN

[p625] Design weld action = 2 × 200 = 400 kN

[p626] 

[p627] Partial factors (SS EN 1993-1-1 / SS EN 1993-1-8):

[p628]   γM0 = 1.0, γM2 = 1.25

[p629] 

[p630] Rod gross-section tension resistance:

[p631]   Npl,Rd = A × fy / γM0 = 1963.5 × 275.0 / 1.0 / 1000 = 539.96 kN

[p632] 

[p633]   Applied = 200 kN

[p634]   Utilisation = 200 / 539.96 = 37.0%

[p635]   Rod gross section: ADEQUATE (37.0%)

[p636] 

[p637]   Nu,Rd = 0.9 × A × fu / γM2 = 0.9 × 1963.5 × 430.0 / 1.25 / 1000 = 607.90 kN

[p638]   Utilisation = 200 / 607.90 = 32.9%

[p639]   Rod net section: ADEQUATE (32.9%)

[p640] 

[p641] 

[p642] 2. Option 1: Flare Groove Welds

[p643] 

[p644] Configuration:

[p645]   Flare bevel groove weld (GMAW process)

[p646]   Two effective longitudinal weld runs, each 150 mm long

[p647]   Effective throat a = 3R/8 = 3×25/8 = 9.375 mm

[p648]   Eccentricity e = R = 25 mm (one rod radius)

[p649]   Design force F = 400 kN

[p650] 

[p651] **Weld properties:**

[p652]   βw = 0.85 (S275, EN 1993-1-8 Table 4.1)

[p653]   fu = 430.0 MPa (matching weld metal)

[p654] 

[p655] Stress analysis (directional method, EN 1993-1-8 Cl 4.5.3.2):

[p656] 

[p657]   Weld area = 2 × 9.375 × 150.0 = 2812.5 mm²

[p658] 

[p659]   τ∥ = F / Aw = 400.0×10³ / 2812.5 = 142.2 N/mm²

[p660] 

[p661]   Using simplified method (EN 1993-1-8, Cl 4.5.3.3):

[p662]   fvw,d = fu / (√3 × βw × γM2) = 430.0 / (√3 × 0.85 × 1.25)

[p663]         = 430.0 / 1.840 = 233.7 N/mm²

[p664] 

[p665]   Fw,Rd = fvw,d × a = 233.7 × 9.375 = 2190.5 N/mm

[p666] 

[p667]   Total weld resistance = 2 × 2190.5 × 150.0 / 1000 = 657.16 kN

[p668] 

[p669]   Direct force per mm per weld:

[p670]     fd = F/(n×L) = 400.0×10³/(2×150.0) = 1333.3 N/mm

[p671] 

[p672]   Moment from eccentricity: M = F × e = 400.0 × 25.0 = 10000 kN·mm

[p673]   Lever arm between weld runs ≈ d = 50 mm

[p674]   Transverse force per weld from moment:

[p675]     ft = M/(lever×n×L) × 10³ = 10000.0×10³/(50.0×150.0) / 2

[p676]     = 10000/50 = 200.0 kN per weld

[p677]     = 200.0×10³/150.0 = 1333.3 N/mm transverse

[p678] 

[p679]   Resultant per mm per weld:

[p680]     fw = √(fd² + ft²) = √(1333.3² + 1333.3²)

[p681]        = √(1777778 + 1777778)

[p682]        = 1885.6 N/mm

[p683] 

[p684]   Fw,Rd = 2190.5 N/mm

[p685]   Utilisation = 1885.6 / 2190.5 = 86.1%

[p686]   Option 1 flare groove welds: ADEQUATE (86.1%)

[p687] 

[p688] Directional method verification (EN 1993-1-8, Eq 4.1):

[p689]   τ∥ = fd/a = 1333.3/9.375 = 142.2 N/mm²

[p690]   σ⊥ = ft×sin(45°)/a = 1333.3×0.7071/9.375 = 100.6 N/mm²

[p691]   τ⊥ = ft×cos(45°)/a = 1333.3×0.7071/9.375 = 100.6 N/mm²

[p692] 

[p693]   √(σ⊥² + 3(τ⊥² + τ∥²)) = √(100.6² + 3×(100.6² + 142.2²))

[p694]   = √(10114 + 3×(10114 + 20227))

[p695]   = 318.0 N/mm²

[p696]   fu/(βw×γM2) = 430.0/(0.85×1.25) = 404.7 N/mm²

[p697]   Utilisation (Eq 4.1) = 78.6%

[p698] 

[p699]   σ⊥ = 100.6 N/mm² ≤ 0.9fu/γM2 = 309.6 N/mm²

[p700]   Utilisation (Eq 4.2) = 32.5%

[p701] 

[p702]   Option 1 (directional method): ADEQUATE (78.6%)

[p703] 

[p704] 

[p705] 3. Option 2: Symmetric Fillet Welds

[p706] 

[p707] Configuration:

[p708]   Slotted rod with 25 mm plate inserted

[p709]   Four effective longitudinal fillet weld runs

[p710]   Each: L = 100.0 mm, a = 5.0 mm

[p711]   Symmetric about plate → no eccentricity

[p712]   Design force F = 400 kN

[p713] 

[p714]   Weld area = 4 × 5.0 × 100.0 = 2000 mm²

[p715] 

[p716]   τ∥ = F/Aw = 400.0×10³/2000 = 200.0 N/mm²

[p717] 

[p718] Simplified method:

[p719]   fvw,d = 233.7 N/mm² (as before)

[p720]   Fw,Rd per mm per weld = 233.7 × 5.0 = 1168.3 N/mm

[p721]   Total = 4 × 1168.3 × 100.0 / 1000 = 467.31 kN

[p722] 

[p723]   Utilisation = 400 / 467.31 = 85.6%

[p724]   Option 2 symmetric fillet welds: ADEQUATE (85.6%)

[p725] 

[p726] Directional method check:

[p727]   Symmetric layout → σ⊥ = τ⊥ = 0 (longitudinal welds, force parallel to weld axis)

[p728]   τ∥ = 200.0 N/mm²

[p729]   √(σ⊥² + 3(τ⊥² + τ∥²)) = √(3×200.0²) = 346.4 N/mm²

[p730]   fu/(βw×γM2) = 404.7 N/mm²

[p731]   Utilisation (Eq 4.1) = 85.6%

[p732]   Option 2 (directional method): ADEQUATE (85.6%)

[p733] 

[p734] Long joint check:

[p735]   L = 100.0 mm ≤ 150a = 150×5.0 = 750 mm → OK (EN 1993-1-8, Cl 4.11)

[p736] 

[p737] 

[p738] 4. Summary

[p739] 

[p740] SUMMARY TABLE

[p741] Check                                                 Util.  Verdict

[p742] • -------------------------------------------------  --------  ----------

[p743] Rod gross section tension                             37.0%  ADEQUATE

[p744] Rod net section tension                               32.9%  ADEQUATE

[p745] Option 1 flare groove (simplified)                    86.1%  ADEQUATE

[p746] Option 1 flare groove (Eq 4.1 directional)            78.6%  ADEQUATE

[p747] Option 1 flare groove (Eq 4.2 σ⊥ check)               32.5%  ADEQUATE

[p748] Option 2 fillet welds (simplified)                    85.6%  ADEQUATE

[p749] Option 2 fillet welds (Eq 4.1 directional)            85.6%  ADEQUATE

[p750] 

[p751] Governing check: Option 1 flare groove (simplified) at 86.1%

[p752] 

[p753]   OVERALL VERDICT: BOTH WELD OPTIONS ADEQUATE

[p754] 

[p755] REFERENCES

[p756] • SS EN 1993-1-1:2005 + Singapore NA: General rules

[p757] • SS EN 1993-1-8:2005 + Singapore NA: Design of joints

[p758] • SS EN 1993-1-8 Cl 4.5.3.2: Directional method for fillet welds

[p759] • SS EN 1993-1-8 Cl 4.5.3.3: Simplified method for fillet welds

[p760] • SS EN 1993-1-8 Table 4.1: Correlation factor βw

[p761] • SS EN 1993-1-8 Cl 4.5.2.2(3): Effective throat of flare groove welds

[p762] 