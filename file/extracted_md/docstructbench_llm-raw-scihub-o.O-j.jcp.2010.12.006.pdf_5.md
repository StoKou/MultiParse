$$
{ \partial _ { t } z _ { i , j , k } ^ { l } } = \frac { { z _ { i , j , k } ^ { l + 1 } - z _ { i , j , k } ^ { l } } } { { \Delta t } } , \quad { \overline { { \partial } } _ { t } z _ { i , j , k } ^ { l } } = \frac { { z _ { i , j , k } ^ { l + 1 } - z _ { i , j , k } ^ { l - 1 } } } { { 2 \Delta t } } , \quad { \partial _ { x _ { 1 } } z _ { i , j , k } ^ { l } } = \frac { { z _ { i + 1 , j , k } ^ { l } - z _ { i , j , k } ^ { l } } } { { \Delta x _ { 1 } } } , \quad { \overline { { \partial } } _ { x _ { 1 } } z _ { i , j , k } ^ { l } } = \frac  { z _ { i + 1 , j , k } ^ { l } - z _ { i - 1 , j , k } ^ { l } } { { 2 \Delta x _ { 1 } } } ,
$$

where the difference operators $\partial _ { t } , \ \overline { { \partial } } _ { t }$ are the discretization of $\textstyle { \frac { \partial } { \partial t } } ,$ and the difference operators $\partial _ { x _ { 1 } } , ~ \overline { { \partial } } _ { x _ { 1 } }$ are the discretization of $\frac { \partial } { \partial x _ { 1 } }$ .Viathese notationsandthepropertiesofthediferenceoperators,wepresentthe statementofthelocal/globalconservation laws for the different numerical methods.

# 3.1.Symplectic method for Maxwell's equations

The following method is constructedbasedonthemethodof lines,ie.discretizingthe Hamiltonian PDEs in space,then applying the symplectic method to theresulting HamiltonianODEs (seeforexample 6,22]).Later,we willshow the method is also multisymplectic in the corresponding statement of multisymplecticity.

For Maxwel's equations in Hamiltonian form,weuse thecentral finite diffrence inspace(which is leapfrog discretization)andimplicit midpointrule(which issymplectic)intime,itiseasytoshowthatthe Hamiltonianformulationsin(5)and (7)for Maxwell's equations reduce to the same discretized system,

$$
\partial _ { t } z _ { i , j , k } ^ { l } + M ^ { - 1 } K _ { 1 } \overline { { \partial } } _ { x _ { 1 } } z _ { i , j , k } ^ { l + \frac { 1 } { 2 } } + M ^ { - 1 } K _ { 2 } \overline { { \partial } } _ { x _ { 2 } } z _ { i , j , k } ^ { l + \frac { 1 } { 2 } } + M ^ { - 1 } K _ { 3 } \overline { { \partial } } _ { x _ { 3 } } z _ { i , j , k } ^ { l + \frac { 1 } { 2 } } = 0 ,
$$

where indices i,j, $k$ denote spatial increments and index l denotes time increment,and matrices M,K,..as in (10).We refer to this particular discretization as the symplectic method,though it is also multisymplectic.

The symplectic method(18)is second-order in space and time,and isunconditionally stable.Furthermore,this discrete systempreservestwodiscretizedglobalconservationlaws:thefirstoneis thediscretequadratic globalconservationlawbased on (8),

$$
\frac { 1 } { 2 } \partial _ { t } \Big [ \mu \mathbf { H } _ { i , j , k } ^ { l } \cdot \mathbf { H } _ { i , j , k } ^ { l } + \varepsilon \mathbf { E } _ { i , j , k } ^ { l } \cdot \mathbf { E } _ { i , j , k } ^ { l } \Big ] = 0 .
$$

The second discretized global conservation lawfor symplectic method is based on the helicity Hamiltonian functional (6)

$$
\partial _ { t } \left[ \frac { 1 } { 2 \varepsilon } \mathbf { H } _ { i , j , k } ^ { l } \cdot \widehat { \nabla } \times \mathbf { H } _ { i , j , k } ^ { l } + \frac { 1 } { 2 \mu } \mathbf { E } _ { i , j , k } ^ { l } \cdot \widehat { \nabla } \times \mathbf { E } _ { i , j , k } ^ { l } \right] = 0 ,
$$

where ${ \widehat { \nabla } } \times = R _ { 1 } \partial _ { x _ { 1 } } + R _ { 2 } \partial _ { x _ { 2 } } + R _ { 3 } \partial _ { x _ { 3 } }$ .Furthermore,the scheme (18)is proved to be multisymplectic,since it preserves the following multisymplectic conservation law

$$
\begin{array} { r l } & { \partial _ { t } \Big [ d \mathbf { E } _ { i , j , k } ^ { l } \wedge d \mathbf { H } _ { i , j , k } ^ { l } \Big ] + \partial _ { x _ { 1 } } [ \frac { 1 } { \varepsilon } d \mathbf { H } _ { i - 1 , j , k } ^ { l + 1 } \wedge R _ { 1 } d \mathbf { H } _ { i , j , k } ^ { l + \frac { 1 } { 2 } } + \frac { 1 } { \mu } d \mathbf { E } _ { i - 1 , j , k } ^ { l + \frac { 1 } { 2 } } \wedge R _ { 1 } d \mathbf { E } _ { i , j , k } ^ { l + \frac { 1 } { 2 } } ] + \partial _ { x _ { 2 } } [ \frac { 1 } { \varepsilon } d \mathbf { H } _ { i - 1 , k } ^ { l + \frac { 1 } { 2 } } \wedge R _ { 2 } d \mathbf { H } _ { i , j , k } ^ { l + \frac { 1 } { 2 } } + \frac { 1 } { \mu } d \mathbf { E } _ { i , j } ^ { l }  } \\ & { \quad +  \partial _ { x _ { 3 } } [ \frac { 1 } { \varepsilon } d \mathbf { H } _ { i , j , k - 1 } ^ { l + \frac { 1 } { 2 } } \wedge R _ { 3 } d \mathbf { H } _ { i , j , k } ^ { l + \frac { 1 } { 2 } } + \frac { 1 } { \mu } d \mathbf { E } _ { i , j , k - 1 } ^ { l + \frac { 1 } { 2 } } \wedge R _ { 3 } d \mathbf { E } _ { i , j , k } ^ { l + \frac { 1 } { 2 } } ] = 0 . } \end{array}
$$

Besides the globalconservationlaws,forthescheme (18)applied to Maxwel's equations,we also have the following local conservation laws based on (13)-(15):

The discrete quadratic conservation law is

$$
\begin{array} { r l } & { \frac { 1 } { 2 } \partial _ { t } [ \mu \mathbf { H } _ { i j , k } ^ { l \bot } \cdot \mathbf { H } _ { i j , k } ^ { l } + \varepsilon \mathbf { E } _ { i j , k } ^ { l } \cdot \mathbf { E } _ { i j , k } ^ { l } ] + \frac { 1 } { 2 } \partial _ { x _ { 1 } } [ \mathbf { H } _ { i j , k } ^ { l \bot } \cdot R _ { 1 } \mathbf { E } _ { i - 1 j , k } ^ { l \bot } + \mathbf { H } _ { i - 1 j , k } ^ { l \bot } \cdot R _ { 1 } \mathbf { E } _ { i j , k } ^ { l \bot } ] + \frac { 1 } { 2 } \partial _ { x _ { 2 } } [ \mathbf { H } _ { i j , k } ^ { l \bot \bot } \cdot R _ { 2 } \mathbf { E } _ { i j - 1 , k } ^ { l \bot } + \mathbf { H } _ { i j - 1 , k } ^ { l \bot \bot }  } \\ & { \quad  + \frac { 1 } { 2 } \partial _ { x _ { 3 } } [ \mathbf { H } _ { i j , k } ^ { l \bot \bot } \cdot R _ { 3 } \mathbf { E } _ { i j , k - 1 } ^ { l \bot } + \mathbf { H } _ { i j , k - 1 } ^ { l \bot } \cdot R _ { 3 } \mathbf { E } _ { i j , k } ^ { l \bot \bot } ] = 0 . } \end{array}
$$

The discrete energy conservation law is

$$
\begin{array} { r l } {  { \partial _ { t } [ \frac { 1 } { 2 \varepsilon } \mathbf { H } _ { i j , k } ^ { l } \cdot \widehat { \nabla } \times \mathbf { H } _ { i j , k } ^ { l } + \frac { 1 } { 2 \mu } \mathbf { E } _ { i j , k } ^ { l } \cdot \widehat { \nabla } \times \mathbf { E } _ { i j , k } ^ { l } ] + \partial _ { x _ { 1 } } [ \frac { 1 } { 2 \varepsilon } \partial _ { t } \mathbf { H } _ { i j , k } ^ { l } \cdot R _ { 1 } \mathbf { H } _ { i - 1 , j , k } ^ { l + 1 } + \frac { 1 } { 2 \mu } \partial _ { t } \mathbf { E } _ { i j , k } ^ { l } \cdot R _ { 1 } \mathbf { E } _ { i - 1 , j , k } ^ { l + 1 } ] } \quad } & { } \\ & { + \partial _ { x _ { 2 } } [ \frac { 1 } { 2 \varepsilon } \partial _ { t } \mathbf { H } _ { i j , k } ^ { l } \cdot R _ { 2 } \mathbf { H } _ { i j - 1 , k } ^ { l + 1 } + \frac { 1 } { 2 \mu } \partial _ { t } \mathbf { E } _ { i j , k } ^ { l } \cdot R _ { 2 } \mathbf { E } _ { i j - 1 , k } ^ { l + 1 } ] + \partial _ { x _ { 3 } } [ \frac { 1 } { 2 \varepsilon } \partial _ { t } \mathbf { H } _ { i j , k } ^ { l } \cdot R _ { 3 } \mathbf { H } _ { i j , k - 1 } ^ { l + 1 } + \frac { 1 } { 2 \mu } \partial _ { t } \mathbf { E } _ { i j , k } ^ { l } \cdot R _ { 3 } \mathbf { E } _ { i j , k - 1 } ^ { l + 1 } ] = } \end{array}
$$

The discrete momentum conservation law is