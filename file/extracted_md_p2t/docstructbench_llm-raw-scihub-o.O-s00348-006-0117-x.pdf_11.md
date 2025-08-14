## 2.9 Elimination of secondary structures

Based on the superposition principle, vortices and vortical shear layers from blades passing the measurement window are identified and numerically removed from the image such that the vortex of interest remains almost unaffected. Thereafter, its parameters can be identified without being biased by disturbing structures. Currently, this is performed manually in the measurement plane, and only for the in-plane velocities. The disturbing vortex is identified by a best fit to a Vatistas swirl model and its contribution is then subtracted from the entire velocity field. This can also be done iteratively until no fragments of the disturbing structure remain. In general, both (or more) structures could be identified simultaneously, but this is complicated by different orientation of their vortex axis with respect to the measurement plane and not implemented yet.

An example is given in Fig. 10a where two vortices of opposite sense of rotation are close to each other, and both are affecting the other vortex flow field adversely. In (a) the vortex centre was manually set to the centre of $\lambda_{2}$ the disturbing structure, using the scalar field of -convolution. After elimination of this structure using a best fit to Vatistas swirl model the remaining vortex is clearly unaffected by other structures (b) and its parameters can be identfied. To do even more, the shear layer at the lower left of the image could be eliminated by the same procedure.

## 2.10 Identification of vortex parameters

The identification of the swirl and the axial velocity 海7 hesendsc heonrs cscicnce
l by other
eshear
senediosnestnado cdagc oe n M线S ags aun o cnu b hre bY

Using a best fit of a Vatistas vortex swirl model [26], $V_{s , m a x}$ at the coreradius $r_{c}$ 店店中4N $n$ 
, the shape parameter
bes the distribution of vorticity (and therewith the distribution of $\lambda_{2}$ and $\varrho$ ), and the radial distance from the vortex centre. The development of vortex circulation, and thus the fraction of total circulation at the core radius, is connected to the swirl velocity profile as well. All relations for the Vatistas vortex are given $[ 2 7 ]$ . Note that all variables are made non-dimensional, i.e., the velocities are $R^{2}$ divided by $\varOmega\textrm{} R$ , circulation and kinematic viscosity by $r_{c}$ Yhe core radius by $R$ , and the flow field operators by $\varOmega^{2}$  $\varOmega$ vortcity by $\varOmega$ ManNHSMad5andN :

$$
\begin{aligned} {V_{s}} & {{}=V_{s 0} \frac{r} {\left( 1+r^{2 n} \right)^{1 / n}}} \\ {V_{s 0}} & {{}=V_{s , m a x} 2^{1 / n}=\frac{\Gamma_{v}} {2 \pi r_{c}}} \\ \end{aligned}
$$

![](figures/0-7-FIGURE.jpg)

Fig. 10 Elimination of disturbing structures. BL, pos. 47 of Fig. 1, simple average

业 $\alpha$ 海第中电 $\psi_{v}$ the D $r_{c} ,$ but the radial distri-
车
wiensrn e $V_{s , m a x}$ 馆 ncncdgn ne of an expo-
 $\alpha$ 
to the inclusion of the vortex age Hamel-Oseen [5] model can be used as well.

$$
\begin{aligned} {V_{s}} & {{}=V_{s 0} \frac{1-e^{-z r^{2}}} {r}} \\ {V_{s 0}} & {{}=\frac{V_{s , m a x}} {1-e^{-z}}=\frac{\Gamma_{v}} {2 \pi r_{c}}} \\ \end{aligned}
$$

Vatistas model is used here, since with the shape parameter $n$ a wide range of swirl shapes can be defined, covering the Scully vortex $( n=1 )$ , the Lamb-Oseen vortex $( n {\approx} 2 )$ , or the Rankine vortex $( n=\infty)$ . When the data are cleaned from spurious vectors, mean values of the flow subtracted and rotated into the vortex axis system, the distribution of swirl velocities of all vectors is fitted with the Vatistas model using a least squares error method. The best fit is performed at a radial extension of 2-3 core radii.
