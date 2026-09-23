<!-- Generated from documentation.json. Do not edit this view independently. -->



# C001 — Beam with end restraint to bottom flange only



Source-faithful case documentation. The trailing editorial audit note is omitted at the owner’s request; the archived Word is unchanged. Numerical calculations are transcribed, not independently certified.



**Source:** SCI P360 - Stability of Steel Beams and Columns; Worked Example 1; printed pages 85-87 / PDF pages 101-103.



## Original document heading



C001 Documentation



## 0. Case Information

Case ID: C001
Title: Beam with end restraint to bottom flange only
Source: SCI P360 - Stability of Steel Beams and Columns
Worked Example: 1
Source pages: Printed pp. 85-87; PDF pp. 101-103

## 1. Problem Definition

### 1.1 Problem Description

*Source location: Section 1.1*

This example illustrates the calculation of the design buckling resistance moment for a beam with end restraint to the bottom flange only and considers the effect of destabilizing load. The beam is subject to a central point load and is supported at either end on masonry walls spaced 7 m apart. Two cases are considered:

Case 1: the load is suspended from the bottom flange of the beam.

Case 2: the load is applied at the level of the top flange of the beam.

Positive connection is made between the beam and the walls by bolting the bottom flange of the beam to a plate fixed on the top of the wall, as illustrated below.

The beam is a 305 x 165 x 46 UKB, grade S275, and the design value of the applied load $F_{Ed}$ is 55 kN. (An allowance for the self-weight of the beam has been made in this value.)

![End restraint detail](assets/figure_1_1.png)

*Figure 1.1 – End restraint detail*

### 1.2 Extracted Information from Figure

*Source location: Figure 1.1 - End restraint detail*

1\. The figure confirms that the beam is supported at its end on the top of a masonry wall. 

2\. The restraint is provided at the bottom-flange level only; no corresponding top-flange restraint is shown. 

3\. Vertical fixing elements are shown at the bottom-flange/support interface, consistent with the positive end-restraint arrangement described in the problem statement. 

4\. The figure therefore establishes the support and restraint configuration relevant to the lateral-torsional buckling assessment. 

5\. No additional numerical dimensions, fixing properties, restraint stiffness, or connection resistance are defined by the figure and should not be inferred from it.

### 1.3 Additional Information

No additional case-specific input data are specified.

## 2. Reference Solution

### 2.1 Beam Properties

Required beam properties for 305 x 165 x 46 UKB:

| Property | Symbol | Value |
| --- | --- | --- |
| Overall depth | $h$ | 306.6 mm |
| Flange width | $b$ | 165.7 mm |
| Plastic section modulus | $W_{pl,y}$ | 720 cm³ |
| Minor-axis second moment of area | $I_{z}$ | 896 cm⁴ |
| Warping constant | $I_{w}$ | 0.195 dm⁶ |
| Torsion constant | $I_{T}$ | 22.2 cm⁴ |
| Flange thickness | $t_{f}$ | 11.8 mm |

*Reference: SCI P363.*

For material properties,

$$
t_{f} = 11.8\ \text{mm} \leq 16\ \text{mm}
$$

therefore,

$$
f_{y} = 275\ \text{N/mm}^{2}
$$

*Reference: 3-1-1/3.2.1 and NA.2.4; BS EN 10025-2.*

### 2.2 Design Value of Bending Moment

$$
M_{Ed} = \frac{F_{Ed}L}{4} = \frac{55.0 \times 7}{4} = 96.3\ \text{kNm}
$$

### 2.3 Case 1 - Load suspended from bottom flange

For a beam with end restraints to the bottom flange only, under a normal (i.e. non-destabilizing) load, the effective length is taken as

$$
kL = L + 2h = 7000 + (2 \times 306.6) = 7610\ \text{mm}
$$

*Reference: SCI P360, Section 3.3.*

On the basis of this effective length, the elastic critical moment of the beam, with $C_{1} = 1.35$ for a central point load, may be calculated as

$$
M_{cr} = \frac{1.35\pi}{7610}\sqrt{(210000)\left( 896 \times 10^{4} \right)(81000)\left( 22.2 \times 10^{4} \right)\left\lbrack 1 + \frac{\pi^{2}(210000)\left( 0.195 \times 10^{12} \right)}{7610^{2}(81000)\left( 22.2 \times 10^{4} \right)} \right\rbrack} \times 10^{- 6} = 121\ \text{kNm}
$$

*Reference: SCI P360, Section 2.2.1, Equation (2.13).*

Hence, the non-dimensional slenderness is

$$
{\bar{\lambda}}_{LT} = \sqrt{\frac{W_{pl,y}f_{y}}{M_{cr}}} = \sqrt{\frac{720 \times 10^{3} \times 275}{121 \times 10^{6}}} = 1.28
$$

and

$$
\frac{h}{b} = \frac{306.6}{165.7} = 1.85
$$

For the case of rolled and equivalent welded sections, for I sections with $h/b \leq 2$, use buckling curve ‘b’

$$
\alpha_{LT} = 0.34
$$

For rolled sections,

$$
\beta = 0.75
$$

and

$$
{\bar{\lambda}}_{LT,0} = 0.4
$$

*Reference: NA.2.17.*

Hence,

$$
\Phi_{LT} = 0.5\left\lbrack 1 + \alpha_{LT}\left( {\bar{\lambda}}_{LT} - {\bar{\lambda}}_{LT,0} \right) + \beta{\bar{\lambda}}_{LT}^{2} \right\rbrack = 0.5\left\lbrack 1 + 0.34(1.28 - 0.4) + 0.75(1.28)^{2} \right\rbrack = 1.26
$$

and

$$
\chi_{LT} = \frac{1}{\Phi_{LT} + \sqrt{\Phi_{LT}^{2} - \beta{\bar{\lambda}}_{LT}^{2}}} = \frac{1}{1.26 + \sqrt{{1.26}^{2} - 0.75(1.28)^{2}}} = 0.53
$$

*Reference: 3-1-1/6.3.2.3.*

The design buckling resistance moment is therefore given by

$$
M_{b,Rd} = \frac{\chi_{LT}W_{pl,y}f_{y}}{\gamma_{M1}} = \frac{0.53 \times 720 \times 10^{3} \times 275}{1.0} \times 10^{- 6} = 106\ \text{kNm}
$$

*Reference: 3-1-1/6.3.2.1.*

Since this is greater than

$$
M_{Ed} = 96.3\ \text{kNm}
$$

the beam has sufficient resistance to lateral torsional buckling.

### 2.4 Case 2 - Load applied to top flange

For this design situation, the load is destabilizing and thus the effective length is increased to

$$
kL = 1.2L + 2h = (1.2 \times 7000) + (2 \times 306.6) = 9010\ \text{mm}
$$

*Reference: SCI P360, Section 3.3.*

On the basis of this effective length, the elastic critical moment of the beam, with $C_{1} = 1.35$ for a central point load, may be calculated as

$$
M_{cr} = \frac{1.35\pi}{9010}\sqrt{(210000)\left( 896 \times 10^{4} \right)(81000)\left( 22.2 \times 10^{4} \right)\left\lbrack 1 + \frac{\pi^{2}(210000)\left( 0.195 \times 10^{12} \right)}{9010^{2}(81000)\left( 22.2 \times 10^{4} \right)} \right\rbrack} \times 10^{- 6} = 97.8\ \text{kNm}
$$

*Reference: SCI P360, Section 2.2.1, Equation (2.13).*

Hence, the non-dimensional slenderness is

$$
{\bar{\lambda}}_{LT} = \sqrt{\frac{W_{pl,y}f_{y}}{M_{cr}}} = \sqrt{\frac{720 \times 10^{3} \times 275}{97.8 \times 10^{6}}} = 1.42
$$

As for Case 1, use buckling curve ‘b’ ($\alpha_{LT} = 0.34$), with

$$
\beta = 0.75
$$

and

$$
{\bar{\lambda}}_{LT,0} = 0.4
$$

*Reference: NA.2.17.*

Hence,

$$
\Phi_{LT} = 0.5\left\lbrack 1 + \alpha_{LT}\left( {\bar{\lambda}}_{LT} - {\bar{\lambda}}_{LT,0} \right) + \beta{\bar{\lambda}}_{LT}^{2} \right\rbrack = 0.5\left\lbrack 1 + 0.34(1.42 - 0.4) + 0.75(1.42)^{2} \right\rbrack = 1.43
$$

and

$$
\chi_{LT} = \frac{1}{\Phi_{LT} + \sqrt{\Phi_{LT}^{2} - \beta{\bar{\lambda}}_{LT}^{2}}} = \frac{1}{1.43 + \sqrt{{1.43}^{2} - 0.75(1.42)^{2}}} = 0.46
$$

*Reference: 3-1-1/6.3.2.3.*

The design buckling resistance moment is therefore given by

$$
M_{b,Rd} = \frac{\chi_{LT}W_{pl,y}f_{y}}{\gamma_{M1}} = \frac{0.46 \times 720 \times 10^{3} \times 275}{1.0} \times 10^{- 6} = 91.5\ \text{kNm}
$$

*Reference: 3-1-1/6.3.2.1.*

Due to the destabilizing nature of the load, the design buckling resistance moment has reduced from 106 kNm in Case 1 to 91.5 kNm in Case 2. As this value is lower than

$$
M_{Ed} = 96.3\ \text{kNm}
$$

the section is now inadequate and a larger section must be used.
