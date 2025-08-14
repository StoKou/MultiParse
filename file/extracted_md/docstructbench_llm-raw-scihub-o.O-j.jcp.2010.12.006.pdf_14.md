![](images/5630cc7410b6e12d3ec30b57493289fb1bffc083208693a27d865ab3c63b6a89.jpg)  
Fig.4.The dispersion contours with stepsizes $\Delta t = 0 . 0 1$ $\Delta = 0 . 1$ for Maxwel's equations (46) from (a) exact dispersion; (b) boxscheme; (c) symplectic method and (d) Yee's method.The constant contour values are $\omega \in [ 2 , 4 , 6 , . . . , 2 4 ]$

$$
\varphi = \tan ^ { - 1 } \left( \frac { ( \nu _ { g } ) _ { y } } { ( \nu _ { g } ) _ { x } } \right) , \quad | \nu _ { g } | = \sqrt { ( \nu _ { g } ) _ { x } ^ { 2 } + ( \nu _ { g } ) _ { y } ^ { 2 } } .
$$

Substituting into (48)the vectors $\kappa$ and $\upsilon _ { g }$ in polar coordinates (44),and let $a = | \kappa | \Delta$ ,this yields the propagation angle $\varphi$ and the propagation speed $| \nu _ { g } |$ in terms of $a$ and $\theta$

For example, $\varphi$ for the boxscheme is given by

$$
\varphi = \tan ^ { - 1 } \left( { \frac { \sin \left( { \frac { 1 } { 2 } } \sin ( \theta ) a \right) \cos ^ { 3 } \left( { \frac { 1 } { 2 } } \cos ( \theta ) a \right) } { \cos ^ { 3 } \left( { \frac { 1 } { 2 } } \sin ( \theta ) a \right) \sin \left( { \frac { 1 } { 2 } } \cos ( \theta ) a \right) } } \right) .
$$

Taking the Taylor expansion of this expression with respect to $a = 0$ yields,

$$
\varphi \approx \theta - \frac { 1 } { 1 2 } \sin ( 4 \theta ) a ^ { 2 } + O ( a ^ { 3 } ) .
$$

Similarly,the Taylor expansion of $| \nu _ { g } |$ at $a = 0$ yields,

$$
| \nu _ { g } | \approx 1 + \bigg ( \frac { 1 } { 1 6 } \cos ( 4 \theta ) - \frac { r ^ { 2 } } { 4 } + \frac { 3 } { 1 6 } \bigg ) a ^ { 2 } + O ( a ^ { 4 } ) ,
$$