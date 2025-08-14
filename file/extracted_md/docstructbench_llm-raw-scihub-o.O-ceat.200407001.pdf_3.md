$$
\begin{array} { r l r } { \Lambda _ { \mathrm { r } } ( { \bf r } ) } & { { } = } & { \lambda _ { \mathrm { b e d } } ( { \bf r } ) + { \bf K } _ { 1 } \mathrm { P e } _ { 0 } \frac { { \bf u } _ { \mathrm { c } } } { \bar { \bf u } _ { 0 } } \mathrm { f } ( { \bf R } - { \bf r } ) \lambda _ { \mathrm { f } } } \end{array}
$$

The damping function $\operatorname { f } ( \operatorname { R - r } )$ remains the same as for the mass transfer (Eq.(11)),while the slope parameter and the damping parameter are slightly modified to,respectively,

$$
\mathbf { K } _ { 1 } = \frac { 1 } { 8 }
$$

$$
\mathbf { K } _ { 2 } \ = \ 0 . 4 4 \ + \ 4 \exp \biggl ( - \frac { \mathbf { R e } _ { 0 } } { 7 0 } \biggr )
$$

The heat release by adsorption,see [19] for $\Delta \mathrm { H } _ { \mathrm { a d } }$ isderived in the last term on the right-hand side of Eq.(14) from the change of solids load with time.This very term couples the energy with the mass balance,so that both have to be solved simultaneously in order to account for thermal effects.Heat transfer resistances to or in the particles are neglected.The terms $\delta _ { \mathrm { b e d } } ( \mathrm { r } )$ and $\lambda _ { \mathrm { b e d } } ( \mathrm { r } )$ in Eqs. (8), (10),(15) and (17) describe the isotropic effective diffusivity and thermal conductivity of the bed without fluid flow.Boundary and initial conditions for Eqs.(7) and (14) are recapitulated in Tab. 1.

On the basis of the above described general model various reductions are possible by neglecting thermal effects, the radial coordinate or gas-to-particle and intraparticle mass transfer resistances.From such reduced versions the following has been considered in more detail in the present work:

1）plug-flow model (1-D） with local equilibrium between the gas and the solids,   
2）plug-flow model (1-D) with mass transfer resistance to the solids,   
3）2-D maldistribution model with local equilibrium,   
4）2-D maldistribution model with mass transfer resistance to the solids.

In our terminology“plug flow”means that every influence of the radial coordinate is neglected, including the influence of the wall on porosity and flow velocity.However,axial dispersion,as expressed by the dispersion coefficient $\mathrm { D } _ { \mathrm { a x } }$ isaccounted for,so that the equation

$$
\bar { \Psi } \frac { \partial \mathbf { Y } } { \partial \mathrm { t } } = \mathbf { D } _ { \mathrm { a x } } \frac { \partial ^ { 2 } \mathbf { Y } } { \partial { \mathbf { z } } ^ { 2 } } - \bar { \mathbf { u } } _ { 0 } \frac { \partial \mathbf { Y } } { \partial \mathbf { z } } - [ 1 - \bar { \Psi } ] \frac { \partial \mathbf { X } } { \partial \mathrm { t } } \frac { \mathbf { \rho } _ { \mathrm { p } } } { \mathbf { \rho } _ { \mathrm { f } } }
$$

applies to the isothermal plug flow models (models 1 and 2). Eq. (2O) is the classical,conventional way to model packed bed adsorbers.Local equilibrium corresponds,in terms of the two-layers model from [19],to the limiting case of $\beta _ { \mathrm { f } }  \infty$ and $\beta _ { \mathrm { p } }  \infty .$ ，At this limit,equilibrium is considered to be sufficient for calculating the response of the solid phase to changes of the concentration in the fluid. Model 4 is our complete,highest order model,as previously outlined and in exact correspondence to [13-18].Mainly this model has been evaluated for both isothermal and non-isothermal conditions.

# 4 Numerical Solution and its Validation

The partial differential equation or equations of the various models have been solved by the method of lines. The numerical calculations were conducted for different mesh densities,and the results accepted when the change of calculated gas moisture content values was lower than $0 . 0 5 \%$ of the maximal difference of gas moisture content appearing in the packed bed.When the error was bigger, the mesh was made denser. Since the width of the concentration front is, in many cases,not much smaller than the length of the bed, equidistant meshes have been used in the axial direction. In the maldistribution models (models 3 and 4 in the previous section) meshes that were denser near the wall than in the center of the tube have been applied.

To check the numerical procedure, respective results have been compared with available analytical solutions.One of sucha solution is attributed to Anzelius [1] and refers to model2 after the classification of section 3,additionally reduced by neglecting axial dispersion $\mathbf { \left( D _ { a x } = 0 \right. }$ ).Furthermore, it is assumed that the sorption equilibrium is throughout linear("Henry's law"),and that the bed is long.The mass transfer resistance is attributed to the fluid phase.Then,axial profiles can be derived to

$$
{ \frac { \mathbf { C } } { \mathbf { C } _ { \mathrm { i n } } } } = { \frac { 1 } { 2 } } \operatorname { e r f c } \left( { \sqrt { \xi } } - { \sqrt { \tau } } \right)
$$

with

$$
\tilde { \boldsymbol { \Xi } } = 6 \frac { \beta _ { \mathrm { f } } } { \mathrm { d } _ { \mathrm { p } } } \frac { z } { \mathrm { u } } \frac { 1 - \Psi } { \Psi }
$$

and

$$
\tau = 6 \frac { \beta _ { \mathrm { f } } } { \mathrm { d _ { \mathrm { p } } K } } \left( \mathrm { t } - \frac { \alpha } { \mathrm { u } } \right)
$$

In Eq. (21） the concentration of adsorbate in the gas phase,C, is used instead of the content,Y,assuming an ini

Table1.Boundary and initial conditions for models.   

<table><tr><td>t&gt;0</td><td>0≤r≤R</td><td>Z=0</td><td></td><td>or u0(Yn-Y)=-D Y=Yin</td><td>T=Tin</td></tr><tr><td></td><td></td><td>z=L</td><td>=0</td><td>=0</td><td>=0</td></tr><tr><td>t&gt;0</td><td>0≤z≤L</td><td>r=0</td><td>=0</td><td>=0</td><td>=0</td></tr><tr><td></td><td></td><td>r=R</td><td>=0</td><td>=0</td><td>T=Tw</td></tr><tr><td>t=0</td><td>0≤r≤R</td><td>0≤z≤L</td><td>X(r,z)= X0</td><td>Y(r,z)= Y0</td><td>T(r,z)= T0</td></tr></table>