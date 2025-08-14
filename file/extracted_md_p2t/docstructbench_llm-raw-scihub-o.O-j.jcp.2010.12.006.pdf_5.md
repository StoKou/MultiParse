 $\frac{\partial} {\partial x_{1}}$ 海康业中 $\partial_{t}$ , ${\overline{{\partial}}}_{t}$ coecorcdane $\frac{\partial} {\partial t} ,$ Cea和dg区E区RGEaRE $\partial_{x_{1}}$ , ${\overline{{\partial}}}_{x_{1}}$ MSegdgescde where the are the discretization of and the difference
Via these notations and the statement of the local/global
the different numerical methods.

The following method is constructed based on the method of lines, ie. discretizing the Hamiltonian PDES in space, then CSrunse tnconantonceono o ntho
ODEs (see for
also multisymplectic in the corresponding statement

For Maxwell's equations in Hamiltonian form, we use the central fnte difference in space (which is leapfrog discretiza-tion) and implicit midpoint rule (which is symplectic) in time, it is easy to show that the Hamiltonian formulations in (5) and (7) for Maxwell's equations reduce to the same discretized system,

wpesindes $i , j , k$ denote spatial increments and index $\imath$ denotes time increment, and matrices $M , K_{1} , \ldots$ . as in (10). We refer this particular discretization as the smplectic method, though it is also multisymplectic.

The symplectic method (18) is second-order in space and time, and is unconditionally stable. Furthermore, this discrete system preserves two discretized global conservation laws: the first one is the discrete quadratic global conservation law based on (8),

cseMncncn ndntntondt n os eo where $\widehat{\nabla} \times=R_{1} \partial_{x_{1}}+R_{2} \partial_{x_{2}}+R_{3} \partial_{x_{3}} .$ :

$$
\begin{array} {l} {{\partial_{t} \Big[ d \mathbf{E}_{i j , k}^{l} \wedge d \mathbf{H}_{i j , k}^{l} \Big]+\partial_{x_{1}} \Big[ \frac{1} {\varepsilon} d \mathbf{H}_{i-1 , k}^{l+1} \wedge R_{1} d \mathbf{H}_{i j , k}^{l+1}+\frac{1} {\mu} d \mathbf{E}_{i-1 , j , k}^{l+1} \wedge R_{1} d \mathbf{E}_{i j , k}^{l+1} \Big]+\partial_{x_{2}} \Big[ \frac{1} {\varepsilon} d \mathbf{H}_{i j-1 , k}^{l+1} \wedge R_{2} d \mathbf{H}_{i j , k}^{l+1}+\frac{1} {\mu} d \mathbf{E}_{i j-1 , k}^{l+\frac{1} {2}} \wedge R_{2} d \mathbf{H}_{i j , k}^{l+1} \Big]}} \\ {{\quad+\partial_{x_{3}} \Big[ \frac{1} {\varepsilon} d \mathbf{H}_{i j , k-1}^{l+1} \wedge R_{3} d \mathbf{H}_{i j , k}^{l+1}+\frac{1} {\mu} d \mathbf{E}_{i j , k-1}^{l+1} \wedge R_{3} d \mathbf{E}_{i j , k}^{l+1} \Big]=\mathbf{0} .}} \\ \end{array}
$$

Besides the global conservation laws. for the scheme (18) applied to Maxel's equations.we also have the following local conservation laws based on (13)-(15)

$$
\begin{aligned} {} & {{} \frac{1} {2} \partial_{t} \Big[ \mu\mathbf{H}_{i j , k}^{l} \cdot\mathbf{H}_{i j , k}^{l}+\lambda\mathbf{E}_{i j , k}^{l} \cdot\mathbf{E}_{i j , k}^{l} \Big]+\frac{1} {2} \partial_{t_{1}} \Big[ \mathbf{H}_{i , j , k}^{l+1} \cdot R_{1} \mathbf{E}_{i-1 , j , k}^{l+1}+\mathbf{H}_{i-1 , j , k}^{l+1} \cdot R_{1} \mathbf{E}_{i , j , k}^{l+1} \Big]+\frac{1} {2} \partial_{t_{2}} \Big[ \mathbf{H}_{i , j , k}^{l+1} \cdot R_{2} \mathbf{E}_{i , j-1 , k}^{l+1}+\mathbf{H}_{i , j-1 , k}^{l+\frac{1} {2}} \cdot R_{3} \mathbf{E}_{i , j , k}^{l+1} \Big]} \\ {} & {{} \quad+\frac{1} {2} \partial_{t_{3}} \Big[ \mathbf{H}_{i , j , k}^{l+1} \cdot R_{3} \mathbf{E}_{i , j , k-1}^{l+1}+\mathbf{H}_{i , j , k-1}^{l+1} \cdot R_{3} \mathbf{E}_{i , j , k}^{l+\frac{1} {2}} \Big]=\mathbf{0} .} \\ \end{aligned}
$$

$$
\begin{array} {l} {{\partial_{t} \Big[ \frac{1} {2 \varepsilon} \mathbf{H}_{i j k}^{l} \cdot\widehat{\nabla} \times\mathbf{H}_{i j k}^{l}+\frac{1} {2 \mu} \mathbf{E}_{i j k}^{l} \cdot\widehat{\nabla} \times\mathbf{E}_{i j k}^{l} \Big]+\partial_{x_{1}} \Big[ \frac{1} {2 \varepsilon} \partial_{t} \mathbf{H}_{i j k}^{l} \cdot R_{1} \mathbf{H}_{i-1 j , k}^{l+\frac{1} {2}}+\frac{1} {2 \mu} \partial_{t} \mathbf{E}_{i j , k}^{l} \cdot R_{1} \mathbf{E}_{i-1 , j , k}^{l} \Big]}} \\ {\quad{+\partial_{x_{2}} \Big[ \frac{1} {2 \varepsilon} \partial_{t} \mathbf{H}_{i j , k}^{l} \cdot R_{2} \mathbf{H}_{i j-1 , k}^{l+\frac{1} {2}}+\frac{1} {2 \mu} \partial_{t} \mathbf{E}_{i j , k}^{l} \cdot R_{2} \mathbf{E}_{i j-1 , k}^{l+\frac{1} {2}} \Big]+\partial_{x_{3}} \Big[ \frac{1} {2 \varepsilon} \partial_{t} \mathbf{H}_{i j , k}^{l} \cdot R_{3} \mathbf{H}_{i j , k-1}^{l+\frac{1} {2}}+\frac{1} {2 \mu} \partial_{t} \mathbf{E}_{i j , k}^{l} \cdot R_{3} \mathbf{E}_{i j , k-1}^{l+\frac{1} {2}} \Big]=0 .}} \\ \end{array}
$$

$$
\partial_{t} \mathcal{Z}_{i j k}^{l}=\frac{\mathcal{Z}_{i j k}^{l+1}-\mathcal{Z}_{i j k}^{l}} {\Delta t} , \quad\overline{{\partial}}_{t} \mathcal{Z}_{i j k}^{l}=\frac{\mathcal{Z}_{i j k}^{l+1}-\mathcal{Z}_{i j k}^{l-1}} {2 \Delta t} , \quad\partial_{x_{1}} \mathcal{Z}_{i j k}^{l}=\frac{\mathcal{Z}_{i+1 , j k}^{l}-\mathcal{Z}_{i j k}^{l}} {\Delta x_{1}} , \quad\overline{{\partial}}_{x_{1}} \mathcal{Z}_{i j k}^{l}=\frac{\mathcal{Z}_{i+1 , j , k}^{l}-\mathcal{Z}_{i-1 , j , k}^{l}} {2 \Delta x_{1}} ,
$$

## 3. ynlecicncod o arels aciom

$$
\partial_{t} z_{i j , k}^{l}+M^{-1} K_{1} \, \overline{\partial}_{x_{1}} z_{i j , k}^{l+\frac1 2}+M^{-1} K_{2} \, \overline{\partial}_{x_{2}} z_{i j , k}^{l+\frac1 2}+M^{-1} K_{3} \, \overline{\partial}_{x_{3}} z_{i j , k}^{l+\frac1 2}={\bf0} ,
$$

$$
\frac{1} {2} \partial_{t} \Big[ \mu\mathbf{H}_{i , j , k}^{l} \cdot\mathbf{H}_{i , j , k}^{l}+\varepsilon\mathbf{E}_{i , j , k}^{l} \cdot\mathbf{E}_{i , j , k}^{l} \Big]=\mathbf{0} .
$$

The second discretized glob:

l cnseratn a or smpeti mtnd baed on hlit aionin inctiona -

$$
\partial_{t} \bigg[ \frac{1} {2 \varepsilon} \mathbf{H}_{i j , k}^{l} \cdot\widehat{\nabla} \times\mathbf{H}_{i j , k}^{l}+\frac{1} {2 \mu} \mathbf{E}_{i j , k}^{l} \cdot\widehat{\nabla} \times\mathbf{E}_{i , j , k}^{l} \bigg]=\mathbf{0} ,
$$

rh dscrete quadaiconservation a is

The discrete energy conservation law is

The discrete momentum conservation lawis (18)

(19)

(20)

(21)

(22)

(23)