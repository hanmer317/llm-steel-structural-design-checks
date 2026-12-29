> Figures are omitted from this repository release. For published figures, consult the source specified below. Figure numbers appearing in this text may refer to the prepared case document rather than the original publication. Read the textual geometry, loading and restraint information as part of the problem statement. No claim is made that the original figure numbering has been independently verified.

**Source**

EUR 27346 EN / JRC96658; Example 3; printed pages 46–47; PDF pages 62–63

C086 Documentation

0. Case Information

Case ID: C086 Title: Safety verification of a column member in the case-study building Source: EUR 27346 EN - Design of Steel Structures Worked Example: Section 1.3.3.2, Example 3 - Safety verification of a column member Source pages: Printed pp. 46-47

1. Problem Definition

1.1 Background Information

Example 3 - Safety verification of a column member of the building represented in Figure 1.27.

As the building under analysis is braced in both orthogonal directions, the bending moments in the columns are low, particularly in the inner columns. The inner column E-3 at base level is selected for verification. The member has a length of 4.335 m and is an HEB 340 section in S355 steel. For this column, bending moments and the associated shear force may be neglected. The design axial compression force obtained from the preceding structural analysis is:

N_Ed=3326.0kN

1.2 Figure Extracted Information

None.

Additional Information:

For the member buckling verification, the buckling lengths about both principal axes are conservatively taken as LEy = LEz = 4.335 m, equal to the mid-distance between floors according to the second-order structural analysis used by the source. (This information is required to reproduce the flexural buckling verification consistently with the reference solution.)

2. Reference Solution

2.1 Cross-section Classification

The geometric characteristics of the HEB 340 section are:

A=170.9cm²,b=300mm,h=340mm,t_f=21.5mm,t_w=12mm,r=27mm

I_y=36660cm⁴,i_y=14.65cm,I_z=9690cm⁴,i_z=7.53cm

The mechanical properties of the steel are:

f_y=355MPa,E=210GPa

ε=sqrt((235)/(f_y))=sqrt((235)/(355))≈0.81

According to Reference: BS EN 1993-1-1, Table 5.2.

Web in compression:

(c)/(t_w)=(340−2×21.5−2×27)/(12)=20.25<33ε=26.73; Class 1

Flange in compression:

(c)/(t_f)=(300−12−2×27)/(2×21.5)=5.44<9ε=7.29; Class 1

Hence, the HEB 340 section in S355 is Class 1 in pure compression.

2.2 Cross-section Verification - Class 1 in Pure Compression

According to Reference: BS EN 1993-1-1, 6.2.4.

N_c,Rd=(Af_y)/(γ_M0)=(170.9×10⁻⁴×355×10³)/(1.00)=6067.0kN>N_Ed=3326.0kN

Therefore, the cross-section resistance is adequate.

2.3 Buckling Resistance

According to the second-order structural analysis used by the source, the buckling lengths are conservatively taken as the mid-distance between floors:

L_Ey=L_Ez=4.335m

2.4 Determination of the Slenderness Coefficients

λ_1=πsqrt((E)/(f_y))=πsqrt((210×10³)/(355))=76.41

λ_y=(L_Ey)/(i_y)=(4.335)/(14.65×10⁻²)=29.59

λ̄y=(λ_y)/(λ_1)=(29.59)/(76.41)=0.39

λ_z=(L_Ez)/(i_z)=(4.335)/(7.53×10⁻²)=57.57

λ̄z=(λ_z)/(λ_1)=(57.57)/(76.41)=0.75

2.5 Calculation of the Reduction Factor

According to Reference: EUR 27346 EN, Table 1.19.

Buckling about y-y: curve b, α = 0.34. Buckling about z-z: curve c, α = 0.49. The z-z axis governs.

Φ_z=0.5[1+0.49(0.75−0.2)+0.75^(2)]=0.92

χ_z=(1)/(Φ_z+sqrt(Φ_z^(2)−0.75^(2)))=0.69

Thus, χmin = χz = 0.69.

2.6 Safety Verification

N_b,Rd=(χ_zAf_y)/(γ_M1)=(0.69×170.9×10⁻⁴×355×10³)/(1.00)=4186.2kN>N_Ed=3326.0kN

Therefore, the HEB 340 column is adequate for the design compression force.