10.Proof.We omit (a） since is standard. For (b)，if $u$ attains an interior maximum,then the conclusion follows from strong maximum principle.

If not, then for some $x ^ { 0 } \in \partial U , u ( x ^ { 0 } ) > u ( x ) \ \forall x \in U$ .Then Hopf's lemma implies $\textstyle { \frac { \partial u } { \partial \nu } } ( x ^ { 0 } ) > 0$ ， which is acontradiction.

Remark 2.A generalization of this problem to mixed boundary conditions is recorded in Gilbarg-Trudinger， Elliptic PDEs of second order， Problem 3.1.

11.Proof.Define

$$
B [ u , v ] = \int _ { U } \sum _ { i , j } a ^ { i j } u _ { x _ { i } } v _ { x _ { j } } d x \mathrm { ~ f o r ~ } u \in H ^ { 1 } ( U ) , v \in H _ { 0 } ^ { 1 } ( U )
$$

By Exercise 5.17, $\phi ( u ) \in H ^ { 1 } ( U )$ .Then, for all $v \in C _ { c } ^ { \infty } ( U )$ ， $v \geq 0$ ，

$$
\begin{array} { r l } & { B [ \phi ( u ) , v ] = \displaystyle \int _ { U } \sum _ { i , j } a ^ { i j } ( \phi ( u ) ) _ { x _ { i } } v _ { x _ { j } } d x } \\ & { \qquad = \displaystyle \int _ { U } \sum _ { i , j } a ^ { i j } \phi ^ { \prime } ( u ) u _ { x _ { i } } v _ { x _ { j } } d x , \ ( \phi ^ { \prime } ( u ) \ \mathrm { i s \ b o u n d e d \ s i n c e \ u i s \ b o u n d e d } ) } \\ & { \qquad = \displaystyle \int _ { U } \sum _ { i , j } a ^ { i j } u _ { x _ { i } } ( \phi _ { \langle \Psi | \Psi \rangle \backslash u \rangle } ^ { ( i ) } _ { x _ { j } } - \sum _ { i , j } a _ { i j } \phi ^ { \prime \prime } ( u ) u _ { x _ { i } } u _ { x _ { j } } v d x } \\ & { \qquad \le 0 - \displaystyle \int _ { U } \phi ^ { \prime \prime } ( u ) v | D u | ^ { 2 } d x \le 0 , \ \mathrm { b y \ c o n v e x i t y \ o f } \phi . } \end{array}
$$

(We don’t know whether the product of two $H ^ { 1 }$ functions is weakly differentiable. This is why we do not take $v \in H _ { 0 } ^ { 1 }$ .） Now we complete the proof with the standard density argument.□

12.Proof. Given $u \in C ^ { 2 } ( U ) \cap C ( U )$ with $L u \leq 0$ in $U$ and $u \leq 0$ on $\partial U$ Since $U$ is compact and $v \in C ( U ) , v \geq c > 0$ .So $\begin{array} { r } { w : = \frac { u } { v } \in C ^ { 2 } ( U ) \cap C ( U ) } \end{array}$ . Brutal computation gives us

$$
\begin{array} { l } { { a ^ { i j } w _ { x _ { i } x _ { j } } = \displaystyle \frac { - a ^ { i j } u _ { x _ { i } x _ { j } } v + a ^ { i j } v _ { x _ { i } x _ { j } } u } { v ^ { 2 } } + \frac { ( a ^ { i j } v _ { x _ { i } } u _ { x _ { j } } ) - ( a ^ { i j } u _ { x _ { i } } v _ { x _ { j } } ) } { v ^ { 2 } } - a ^ { i j } \frac { 2 } { v } v _ { x _ { j } } \frac { v _ { x _ { i } } u - v u _ { x _ { i } } } { v ^ { 2 } } } }  \\ { { \displaystyle \ = \displaystyle \frac { ( L u - b ^ { i } u _ { x _ { i } } - c u ) v + ( - L v + b ^ { i } v _ { x _ { i } } + c v ) u } { v ^ { 2 } } + ( \mathbb { I } + a ^ { i j } \frac { 2 } { v } v _ { x _ { j } } w _ { x _ { i } } , \mathrm { ~ s i n c e } \mathbb { a } ^ { i j } = \mathbb { a } ^ { i j } ) \mathbb { I } _ { 2 } } }  \\ { { \displaystyle \ ~ = \displaystyle \frac { L u } { v } - \displaystyle \frac { u L v } { v ^ { 2 } } - b ^ { i } w _ { x _ { i } } + a ^ { i j } \frac { 2 } { v } v _ { x _ { j } } w _ { x _ { i } } } }  \end{array}
$$

Therefore,

$$
M w : = - a ^ { i j } w _ { x _ { i } x _ { j } } + w _ { x _ { i } } \big [ b ^ { i } - a ^ { i j } \frac { 2 } { v } _ { x _ { j } } \big ] = \frac { L u } { v } - \frac { u L v } { v ^ { 2 } } \leq 0 \mathrm { o n } \{ x \in \bar { U } : u > 0 \} \subseteq U
$$

f $\{ x \in U : u > 0 \}$ is not empty, Weak maximum principle to the operator $M$ with bounded coefficeints (since $v \in C ^ { 1 } ( U )$ ）will lead a contradiction that

$$
0 < \operatorname* { m a x } _ { \{ \frac { \pi > 0 } { u > 0 } \} } w = \operatorname* { m a x } _ { \partial \{ u > 0 \} } w = \frac { 0 } { v } = 0
$$

Hence $u \leq 0$ in $U$ ：