Model We are asked to find the magnetic field due toa simple current distribution, so this example isa typical problem for whichthe Biot-Savart law isappropriate.We must find the field contribution from a smallelement of current and then integrate over the current distribution from $\theta _ { 1 }$ to $\theta _ { 2 } ,$ as shown in Figure 29.3b.

AnalyseLet’s start by consideringa length element $d \vec { \mathbf s }$ locateda distance $r$ from $P .$ The direction of the magnetic field at point $P$ due to the current in this element is out of the page because $d \vec { \bf s } \times \hat { \bf r }$ is out of the page.In fact, because all the current elements $I d { \vec { \mathbf { s } } }$ lie in the plane of the page,they all produce a magnetic field directed out of the page at point $P _ { \it \cdot }$ Therefore,the direction of themagnetic fieldat point $P$ is out of the page and we need only find the magnitude of the field.We place the origin at $O$ and let point $P$ be along the positive $y$ axis, with $\hat { \mathbf { k } }$ being a unit vector pointing out of the page.

From the geometry in Figure 29.3a, we can see that the angle between the vectors $\scriptstyle d { \vec { \mathbf { s } } }$ and r is $\left( { \frac { \pi } { 2 } } - \theta \right)$ radians.

![](images/af7a7dfb7d3e48941453fa433ab790cf7862275ba8327c9ae9ea120f54e3c7b3.jpg)

Evaluate the cross product in the Biot-Savart law:

$$
d \vec { \bf s } \times \hat { \bf r } = \left| d \vec { \bf s } \times \hat { \bf r } \right| \hat { \bf k } = \bigg [ d x \mathrm { s i n } \bigg ( \frac { \pi } { 2 } - \theta \bigg ) \bigg ] \hat { \bf k } = ( d x \mathrm { c o s } \theta ) \hat { \bf k }
$$

Substitute into Equation 29.1:

![](images/0ddf8b44eff467eca6c9e16b154e0ec04284f1f1cd249891bf7cc22a165f6b55.jpg)  
Figure 29.3 (Example 29.1) (a) A thin, straight wire carrying a current $I$ (b) Theangles $\theta _ { 1 }$ and $\theta _ { 2 }$ are used for determining the net field.

$$
d \vec { \mathbf { B } } = ( d B ) \hat { \mathbf { k } } = \frac { \mu _ { 0 } I } { 4 \pi } \frac { d x \cos \theta } { r ^ { 2 } } \hat { \mathbf { k } }
$$

From the geometry in Figure 29.3a, express $r$ in terms of $\theta$

$$
r = { \frac { a } { \cos \theta } }
$$

Notice that tan $\theta = - x / a$ from the right triangle in Figure 29.3a (the negative sign is necessary because $d \vec { \mathbf s }$ is located at a negative value of $_ x$ )and solve for $_ x$

$$
x = - a \tan \theta
$$

Find the differential $d x$

$$
d x = - a s e c ^ { 2 } \theta d \theta = - { \frac { a d \theta } { \cos ^ { 2 } \theta } }
$$

Substitute Equations (2) and $( 6 3 )$ into the magnitude of the field from Equation (1):

$$
d B = - { \frac { \mu _ { \scriptscriptstyle 0 } I } { 4 \pi } } { \Biggl ( } { \frac { \alpha d \theta } { \cos ^ { 2 } \theta } } { \Biggr ) } { \Biggl ( } { \frac { \cos ^ { 2 } \theta } { a ^ { 2 } } } { \Biggr ) } \mathrm { c o s } \theta = - { \frac { \mu _ { \scriptscriptstyle 0 } I } { 4 \pi a } } \mathrm { c o s } \theta d \theta
$$

Integrate Equation (4) over allength elements on the wire, where the subtending angles range from $\theta _ { \scriptscriptstyle 1 }$ t0 $\theta _ { 2 }$ as defined in Figure 29.3b:

$$
B = - { \frac { \mu _ { \scriptscriptstyle 0 } I } { 4 \pi a } } \int _ { \theta _ { 1 } } ^ { \theta _ { 2 } } \cos \theta d \theta = { \frac { \mu _ { \scriptscriptstyle 0 } I } { 4 \pi a } } ( \sin \theta _ { 1 } - \sin \theta _ { 2 } )
$$

Check the dimensions, noting that the quantity in brackets is dimensionless:

$$
[ \mathrm { M Q ^ { - 1 } T ^ { - 1 } } ] = [ \mathrm { M L Q ^ { - 2 } } ] [ \mathrm { Q T ^ { - 1 } } ] / [ \mathrm { L } ] = [ \mathrm { M Q ^ { - 1 } T ^ { - 1 } } ] \odot
$$

(B) Find an expression for the field at a point near a very long current-carrying wire.

# Solution

We can use Equation 29.4 to find the magnetic field ofany straight current-carying wire ifwe know the geometry and hence the angles $\theta _ { \scriptscriptstyle 1 }$ and $\theta _ { { } _ { 2 } }$ If the wire inFigure 29.3b becomes infinitely long, we see that $\theta _ { \scriptscriptstyle 1 } = \pi / 2$ and $\theta _ { { \scriptscriptstyle 2 } } = - \pi / 2$ for