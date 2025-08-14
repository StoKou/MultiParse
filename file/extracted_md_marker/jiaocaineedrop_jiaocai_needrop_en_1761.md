## 【微信公众号: 墨尘的数学笔记】

$$
\textcircled{14: } \exists \text{11} \#\textcircled{14}, \exists \text{11} \#\textcircled{14} = 2, a_{n+1} = 2\left(1 + \frac{1}{n}\right)^2 a_n, n \in N_+
$$

(1) 水食: 
$$
\frac{d_n}{n^2}
$$
是等比数列, 并求出数列{ $a_n$ }的通폇公式

(2) 
$$
\mathfrak{E} c_n = \frac{n}{a_n}
$$
,  $\mathfrak{F} \mathfrak{F}$ :  $c_1 + c_2 + \dots + c_n < \frac{17}{24}$ 

$$
\text{iff: (1) } a_{n+1} = 2 \left( 1 + \frac{1}{n} \right)^2 a_n = 2 \cdot \frac{\left( n+1 \right)^2}{n^2} a_n
$$

$$
\therefore \frac{a_{n+1}}{\left(n+1\right)^2} = 2 \cdot \frac{a_n}{n^2} \quad \therefore \left\{\frac{a_n}{n^2}\right\} \stackrel{1}{\leq} \bigotimes \mathcal{K} \times \mathcal{H} \quad 2 \text{ in } \mathcal{F} \quad \text{for } \mathcal{F} \quad \text{for } n \geq 1.
$$

$$
\therefore \frac{a_n}{n^2} = \left(\frac{a_1}{1^2}\right) \cdot 2^{n-1} = 2^n
$$

$$
\therefore a_n = n^2 \cdot 2
$$

1,2n, 无法直接求和, 所以考虑放缩成为可求和的通项公式(不等  $=\frac{n}{a_n}$ (2) 思路:  $c_n$ 

号:<),若要放缩为裂项相消的形式,那么需要构造出"顺序同构"的特点。观察分母中 有n,故分子分母通乘以(n-1),再进行放缩调整为裂项相消形式。

$$
\hat{m}: c_n = \frac{n}{a_n} = \frac{1}{n \cdot 2^n} = \frac{n-1}{n(n-1)2^n}
$$
\n
$$
\overline{m} \frac{1}{(n-1)2^{n-1}} - \frac{1}{n \cdot 2^n} = \frac{2n - (n-1)}{n(n-1)2^n} = \frac{n+1}{n(n-1)2^n}
$$
\n
$$
\hat{m} \cup c_n = \frac{n-1}{n(n-1)2^n} < \frac{n+1}{n(n-1)2^n} = \frac{1}{(n-1)2^{n-1}} - \frac{1}{n \cdot 2^n} (n \ge 2)
$$
\n
$$
c_1 + c_2 + \dots + c_n < c_1 + c_2 + c_3 + \left(\frac{1}{3 \cdot 2^3} - \frac{1}{4 \cdot 2^4} + \frac{1}{4 \cdot 2^4} - \frac{1}{5 \cdot 2^5} + \dots + \frac{1}{(n-1)2^{n-1}} - \frac{1}{n \cdot 2^n}\right)
$$
\n
$$
= \frac{1}{2} + \frac{1}{8} + \frac{1}{24} + \frac{1}{24} - \frac{1}{n \cdot 2^n} = \frac{17}{24} - \frac{1}{n \cdot 2^n} < \frac{17}{24} \quad (n > 3)
$$
\n
$$
\therefore c_n > 0 \quad \therefore c_1 < c_1 + c_2 < c_1 + c_2 + c_3 = \frac{16}{24} < \frac{17}{24}
$$

小炼有话说:(1)本题先确定放缩的类型,向裂项相消放缩,从而按"依序同构"的目标进