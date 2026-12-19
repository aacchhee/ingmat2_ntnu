### Derivasjon av sammensatte funksjoner

Denne fanen er en fordypning utenfor pensum og kommer ikke på eksamen.

For deriverbare funksjoner av én variabel kjenner vi kjerneregelen

$$
(f\circ g)'(t)=f'(g(t))\,g'(t).
$$

Vi deriverer den ytre funksjonen i punktet $g(t)$ og ganger med den deriverte av den indre funksjonen. I flere dimensjoner kan vi gjøre det samme med matrisemultiplikasjon. Vi forutsetter at funksjonene er deriverbare i punktene der vi bruker regelen.

### Endring langs en kurve

La en partikkel følge banen $\vec{x}(t)=(x(t),y(t))^T$. Hvis $f(x,y)$ er temperaturen i punktet $(x,y)$, blir temperaturen som partikkelen opplever, $F(t)=f(x(t),y(t))$. Hvor fort endrer den seg?

Kjerneregelen gir

$$
\begin{aligned}
F'(t)
&=Df(\vec{x}(t))\,\vec{x}'(t)\\
&=\begin{pmatrix}
\frac{\partial f}{\partial x} & \frac{\partial f}{\partial y}
\end{pmatrix}
\begin{pmatrix}
x'(t)\\
y'(t)
\end{pmatrix}\\
&=\frac{\partial f}{\partial x}x'(t)+\frac{\partial f}{\partial y}y'(t).
\end{aligned}
$$

Her regner vi ut begge de partiellderiverte i punktet $(x(t),y(t))$.

### Eksempel 1 – en sirkelbane

La $x(t) = \cos(t), y(t)=\sin(t)$, og $f(x,y)=2x^2 + y$.

Da har vi
$$
\frac{\partial f}{\partial x} = 4x = 4\cos(t), \quad \frac{\partial f}{\partial y} = 1.
$$

I tillegg har vi
$$
\frac{dx}{dt} = -\sin(t), \quad \frac{dy}{dt} = \cos(t).
$$

Da blir
$$
F'(t)=4\cos(t)\cdot(-\sin(t))+1\cdot\cos(t)
=\cos(t)\big(1-4\sin(t)\big).
$$

Vi kan sjekke svaret ved å sette inn $x(t)$ og $y(t)$ først. Da får vi $F(t)=2\cos^2(t)+\sin(t)$, som vi kan derivere direkte.

### Variabelskifte

La nå $g$ ha to innvariabler og to utvariabler. Vi skriver $(u,v)=g(x,y)$, der $u=g_1(x,y)$ og $v=g_2(x,y)$. Den deriverte av $g$ er en $2\times2$-matrise som kalles *Jacobimatrisen*,

$$
Dg(x,y)=\begin{pmatrix}
\frac{\partial g_1}{\partial x} & \frac{\partial g_1}{\partial y}\\
\frac{\partial g_2}{\partial x} & \frac{\partial g_2}{\partial y}
\end{pmatrix}.
$$

Når $f(u,v)$ er en skalar funksjon, gir kjerneregelen i punktet $p=(x,y)$

$$
\begin{aligned}
D(f\circ g)(p)
&=Df(g(p))\,Dg(p)\\
&=\begin{pmatrix}
\frac{\partial f}{\partial u} & \frac{\partial f}{\partial v}
\end{pmatrix}
\begin{pmatrix}
\frac{\partial g_1}{\partial x} & \frac{\partial g_1}{\partial y}\\
\frac{\partial g_2}{\partial x} & \frac{\partial g_2}{\partial y}
\end{pmatrix}.
\end{aligned}
$$

I den første faktoren setter vi inn $(u,v)=g(p)$ og i den andre setter vi inn $p$.

### Polarkoordinater

Når vi går fra polarkoordinater $(r,\theta)$ til kartesiske koordinater $(x,y)$, bruker vi avbildningen $g$ gitt ved

$$x = r\cos\theta, \quad y=r\sin\theta$$

Vi har altså
$$
\frac{\partial x}{\partial r} = \cos\theta, \quad \frac{\partial x}{\partial \theta} = -r\sin\theta
$$
$$
\frac{\partial y}{\partial r} = \sin\theta, \quad \frac{\partial y}{\partial \theta} = r\cos\theta.
$$
Vi har da
$$
J=Dg(r,\theta)=\begin{pmatrix}
\cos\theta & -r\sin\theta \\
\sin\theta & r\cos\theta
\end{pmatrix}
$$

Hvis $F(r,\theta)=f(r\cos\theta,r\sin\theta)$, gir kjerneregelen

$$
\begin{pmatrix} F_r & F_\theta \end{pmatrix}
=\begin{pmatrix} f_x & f_y \end{pmatrix} J.
$$

For å gå motsatt vei trenger vi den inverse matrisen. Siden $\det J=r$, kan vi for $r>0$ velge vinkelen lokalt og bruke

$$
J^{-1}=\begin{pmatrix}
\cos\theta & \sin\theta\\
-\sin\theta/r & \cos\theta/r
\end{pmatrix}.
$$

### Eksempel 2 – derivasjon i polarkoordinater

La $F(r,\theta)=\cos\theta$ for $r>0$. Vi kjenner funksjonen i polarkoordinater og vil finne de partiellderiverte med hensyn på $x$ og $y$. Siden $F_r=0$ og $F_\theta=-\sin\theta$, får vi

$$
\begin{aligned}
\begin{pmatrix} f_x & f_y \end{pmatrix}
&=\begin{pmatrix}0 & -\sin\theta\end{pmatrix}J^{-1}\\
&=\begin{pmatrix}
\dfrac{\sin^2\theta}{r} & -\dfrac{\sin\theta\cos\theta}{r}
\end{pmatrix}.
\end{aligned}
$$

Vi kan kontrollere svaret ved å skrive $f(x,y)=x/\sqrt{x^2+y^2}$. Direkte derivasjon gir

$$
f_x=\frac{y^2}{(x^2+y^2)^{3/2}},\qquad
f_y=-\frac{xy}{(x^2+y^2)^{3/2}}.
$$

Setter vi inn $x=r\cos\theta$ og $y=r\sin\theta$, får vi de samme uttrykkene som over.
