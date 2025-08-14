10. Proof. We omit $\mathrm{( a )}$ since is standard. For $\mathrm{( b )}$ ,if $u$ attains an interior maximum, then the condlusion follows from strong maximum principle

If not, then for som $\alpha~ x^{0} \in\partial U , u ( x^{0} ) > u ( x ) ~ \forall x \in U .$ Then Hopf's lemma implies $\frac{\partial u} {\partial\nu} ( x^{0} ) \, > \, 0 ,$ 
T
which is a contradiction

Renark 2. A generaiztion of this problem to mixed boundary conditions is recorded in
$$
\mathit{G i l b a r g \_T r u d i n g e r , \mathit{E l l i p t i c} \mathit{P D E s} \mathit{o f s}}
$$
econd order, Problenm 3.1.

$$
1 1 . ~ P r o o f . ~ \mathrm{D e f i n e}
$$

$$
\begin{aligned} {B [ u , v ]} & {{}=\int_{U} \sum_{i , j} a^{i j} u_{x_{i}} v_{x_{j}} \, d x \mathrm{~ f o r ~} u \in H^{1} ( U ) , v \in H_{0}^{1} ( U ) .} \\ \end{aligned}
$$

xer
$$
\mathrm{c i s e ~} 5 . 1 7 , \, \phi( u ) \in H^{1} ( U ) .
$$
1 1
$$
\mathrm{f o r ~ a l l ~} v \in C_{c}^{\infty} ( U ) , \, v \geq0 ,
$$

$$
\begin{aligned} {B [ \phi( u ) , v ]} & {{}=\int_{U} \sum_{i , j} a^{i j} ( \phi( u ) )_{x_{i}} v_{x_{j}} \, d x} \\ {} & {{}=\int_{U} \sum_{i , j} a^{i j} \phi^{\prime} ( u ) u_{x_{i}} v_{x_{j}} \, d x , \ ( \phi^{\prime} ( u ) \ \mathrm{i s ~ b o u n d e d ~ s i n c e ~ u ~ i s ~ b o u n d e d} )} \\ {} & {{}=\int_{U} \sum_{i , j} a^{i j} u_{x_{i}} ( \phi^{\prime} ( u ) v )_{x_{j}}-\sum_{i , j} a_{i j} \phi^{\prime\prime} ( u ) u_{x_{i}} u_{x_{j}} v \, d x} \\ {} & {{} \leq0-\int_{U} \phi^{\prime\prime} ( u ) v | D u |^{2} \, d x \leq0 , \ \mathrm{b y ~ c o n v e x i t y ~ o f ~ \phi~} .} \\ \end{aligned}
$$

We don't know whether the produc of to HI-functions is wealky differentiable. This is why we do not take u $\in H_{0}^{1} . )$ Now we complete the proof with the standard density argument

Prvof. Given $u \in C^{2} ( U ) \cap C ( \bar{U} )$ with $L u \leq0$ in $U$ and $u \leq0$ on OW. Since $U$ and 12. is compact e $C ( \bar{U} ) , \; v \geq c > 0 .$ So u $\ :=\frac{u} {v} \in C^{2} ( U ) \cap C ( \bar{U} ) ,$ Brutal computationgives us

$$
\begin{aligned} {-a^{i j} w_{x_{i} x_{j}}} & {{}=\frac{-a^{i j} u_{x_{i} x_{j}} v+a^{i j} v_{x_{i} x_{j}} u} {v^{2}}+\frac{a^{i j} v_{x_{i}} u_{x_{j}}-a^{i j} u_{x_{i}} v_{x_{j}}} {v^{2}}-a^{i j} \frac{2} {v}_{x_{j}} \frac{v_{x_{i}} u-v u_{x_{i}}} {v^{2}}} \\ {} & {{}=\frac{( L u-b^{i} u_{x_{i}}-c u ) v+(-L v+b^{i} v_{x_{i}}+c v ) u} {v^{2}}+0+a^{i j} \frac{2} {v}_{x_{j}} w_{x_{i}} , \ \mathrm{s i n c} v \ a^{i j}=a^{i j} .} \\ {} & {{}=\frac{L u} {v}-\frac{u L v} {v^{2}}-b^{i} w_{x_{i}}+a^{i j} \frac{2} {v} v_{x_{j}} w_{x_{i}}} \\ \end{aligned}
$$

$$
\mathrm{T h e r e f o r e ,}
$$

$$
M w :=-a^{i j} w_{x_{i} x_{j}}+w_{x_{i}} \big[ b^{i}-a^{i j} \cfrac{2} {v} v_{x_{j}} \big]=\cfrac{L u} {v}-\cfrac{u L v} {v^{2}} \leq0 \ \mathrm{~ o n ~} \{x \in\bar{U} : u > 0 \} \subseteq U
$$

 $\mathrm{I f} \ \{x \in\bar{U} : u > 0 \}$ is not empty, Weak maximum rinciple to the operator $M$ with bounded coefficeints vECl will lead a contradiction that
(since

$$
0 < \underset{\{\overline{{u > 0}} \}} {\operatorname* {m a x}} w=\underset{\partial\{u > 0 \}} {\operatorname* {m a x}} w=\cfrac{0} {v}=0
$$

$$
\mathrm{H e n c e ~} u \leq0 \mathrm{~ i n ~} U .
$$
