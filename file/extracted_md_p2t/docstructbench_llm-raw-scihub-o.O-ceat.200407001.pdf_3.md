| t>0 | OSrsR | z=0 z=L | aX =0 dz  | Y = Yin or aY uo(Yin - Y) = -D ax z aY =0 dz  | T = Tin aT =0 z  |
| --- | --- | --- | --- | --- | --- |
| t>0 | 0sz<L | r=0 | aX =0 Or  | aY =0 Or  | aT =0 ar  |
|  | r=R | aX =0 Or  | aY =0 Or  | T= Tw |
| t=0 | OsrsR | OszsL | X(r,z)=X. | Y(r,z)= Yo | T(r,z) = To |

Chen @ 2004 WILEY-VCH Verlag GmbH & Co. KGaA, Weinheim

$$
\Lambda_{\mathrm{r}} ( \mathrm{r} ) \quad=\quad\lambda_{\mathrm{b e d}} ( \mathrm{r} )+\mathrm{K}_{1} \; \; \mathrm{P e}_{0} \; \; {\frac{\mathrm{u}_{c}} {\bar{\mathrm{u}}_{0}}} \; \; \mathrm{f} ( \mathrm{R}-\mathrm{r} ) \; \lambda_{\mathrm{f}} \tag{17}
$$

The damping function f(R-r) remains the same as for the mass transfer (Eq.(11)), while the slope parameter and the damping parameter are slightly mofified to, respectively,

$$
\mathrm{K}_{1}=\frac1 8 \tag{18}
$$

$$
\mathrm{K}_{2} \ =\ 0 . 4 4 \ +\ 4 \ \mathrm{e x p} {\left(-{\frac{\mathrm{R e}_{0}} {7 0}} \right)} \tag{19}
$$

The heat release by adsorption, see [19] for $\Delta\mathrm{H_{a d}} ,$ is derived in the last term on the right-hand side of Eq.(14) from the change of solids load with time. This very term couples the energy with the mass balance, so that both have to be solved simultaneously in order to account for thermal effects. Heat transfer resistances to or in the particles are neglected. The terms $\delta_{\mathrm{b e d}} ( \mathrm{r} )$ and $\lambda_{\mathrm{b e d}} ( \mathbf{r} )$ in Eqs. (8), (10), (15) and (17) describe the isotropic effective diffusivity and thermal conductivity of the bed without fluid flow. Boundary and initial conditions for Eas. (7) and (14) are recapitulated in Tab. 1.

On the basis of the above described general model various reductions are possible by neglecting thermal effects, the ra-Mescrnancs cnc cond onor dial
resistances. From such reduced versions the following has been considered in more detail in the present work:

1) plug-flow model (1-D) with local equilibrium between the gas and the solids
2) plug-flow model (1-D) with mass transfer resistance to the solids,
3) 2-D maldistribution model with local equilibrium,
4) 2-D maldistribution model with mass transfer resistance to the solids.

1) plug-flow model (1-D) with local equilibrium between the gas and the solids

2) plug-flow model (1-D) with mass transfer resistance to the solids,

4) 2-D maldistribution model with mass transfer resistance to the solids.

In our terminology "plug flow'" means that every influence of the radial coordinate is neglected, including the influence of the wall on porosity and flow velocity. However, axial dis persion, as expressed by the $\mathbf{D_{a x} ,}$ is ac-
dispersion coefficient
counted for, so that the equation

$$
{\bar{\psi}} \, {\frac{\partial\mathbf{Y}} {\partial\mathbf{t}}}=\mathbf{D}_{\mathrm{a x}} \, {\frac{\partial^{2} \mathbf{Y}} {\partial\mathbf{z}^{2}}}-{\bar{\mathbf{u}}}_{0} \, {\frac{\partial\mathbf{Y}} {\partial\mathbf{z}}}-[ 1-{\bar{\psi}} ] \, {\frac{\partial\mathbf{X}} {\partial\mathbf{t}}} {\frac{\rho_{\mathrm{p}}} {\rho_{\mathrm{f}}}} \tag{20}
$$

applies to the isthermal plug flow models (models 1 and 2). Eq. (20) is the classical, conventional way to model packed bed adsorbers. Local equilibrium corresponds, in terms of the two-layers model from [19], to the limiting case of $\beta_{\mathrm{f}} \to\infty$ 

ale LBnunan inia condionsformodel

and $\beta_{\mathrm{p}} \to\infty$ 全国海国区上区海联业限区店车限1 sufficient for calculating the response of the solid
changes of the concentration in the fluid. Model $4 ~$ is our complete, highest order model, as previously outlined and in exact correspondence to [13-18]. Mainly this model has been evaluated for both isothermal and non-isothermal conditions.

## 4 Numerial Solution and its Validation

The partial differential equation or equations of the various models have been solved by the method of lines. The numerical calculations were conducted for different mesh densities, and the results accepted when the change of calculated gas moisture content values was lower than 0.05 % of the maximal difference of gas moisture content appearing in the packed bed. When the error was bigger, the mesh was made denser. Since the width of the concentration front is, in many cases, not much smaller than the length of the bed, equidistant meshes have been used in the axial direction. In the maldistribution models (models 3 and $4$ in the previous section) meshes that were denser near the wall than in the center of the tube have been applied.

To check the numerical procedure, respective results have been compared with available analytical solutions. One of such a solution is attributed to Anzelius [1] and refers to model $2 ~$ after the classification of section 3, additionally reduced by neglecting axial dispersion  $\left( \mathbf{D}_{\mathrm{a x}}=0 \right)$ . Furthermore, it is assumed that the sorption equilibrium is throughout linear ("Henry's law"), and that the bed is long. The mass transfer resistance is attributed to the fluid phase. Then, axial profiles can be derived to

$$
\cfrac{\mathrm{C}} {\mathrm{C}_{\mathrm{i n}}}=\cfrac{1} {2} \mathrm{e r f c} \Big( \sqrt{\xi}-\sqrt{\tau} \Big) \tag{21}
$$

$$
\mathrm{w i t h}
$$

$$
\xi=6 \frac{\beta_{\mathrm{f}}} {\mathrm{d_{p}}} \frac{\mathrm{z}} {\mathrm{u}} \frac{1 \!-\! \psi} {\psi} \tag{22}
$$

$$
\mathrm{a n d}
$$

$$
\tau=6 \cfrac{\beta_{\mathrm{f}}} {{\mathrm{d}_{\mathrm{p}}} {\bf K}} \left( {\bf t}-\cfrac{\mathrm{z}} {\mathrm{u}} \right) \tag{23}
$$

In Eq. (21) the concentration of adsorbate in the gas phase, $\mathrm{C} ,$ is used instead of the content, $\Upsilon,$ assuming an ini-