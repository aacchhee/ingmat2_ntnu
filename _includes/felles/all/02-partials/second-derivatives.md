### Andrederiverte og hessematrisen

Hva skjer når vi deriverer to ganger? Vi begynner med en funksjon $f$ som har kontinuerlige første- og andreordens partiellderiverte på et åpent område i planet. Det skriver vi som $f\in C^2$.

Først deriverer vi i en fast retning $\vec{n}$ og deretter i en fast retning $\vec{m}$. Da får vi $D_{\vec{m}}(D_{\vec{n}}f)$. Vi leser rekkefølgen fra høyre mot venstre, akkurat som i $f_{xy}=\frac{\partial^2 f}{\partial y\,\partial x}=\frac{\partial}{\partial y}\left(\frac{\partial f}{\partial x}\right)$.

Vi samler de andreordens partiellderiverte i *Hessematrisen*

$$
H =
\left(\begin{array}{cc}
     \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x
     \partial y}\\
     \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial
     y^2}
   \end{array}\right)
$$

For å finne $D_{\vec{m}}(D_{\vec{n}}f)$ kan vi nå bruke matrisemultiplikasjon,

$$
\frac{\partial^2 f}{\partial\vec{m}\,\partial\vec{n}}
=\vec{m}^T H\vec{n}
=\begin{pmatrix}m_x&m_y\end{pmatrix}
H\begin{pmatrix}n_x\\n_y\end{pmatrix}.
$$

Fordi de andreordens partiellderiverte er kontinuerlige, får vi

$$
\frac{\partial^2 f}{\partial y\,\partial x}
=\frac{\partial^2 f}{\partial x\,\partial y}.
$$

Dermed er Hessematrisen symmetrisk, og vi får samme svar hvis vi bytter om rekkefølgen på retningene. I eksempel 3 og 4 ser vi hva som kan skje når forutsetningene mangler.

### Eksempel 1 – en funksjon av to variabler

La $f(x,y) = \exp(-x)\sin{y} + 2x + y^2$.

Da er
$$
\frac{\partial f}{\partial x} = -\exp(-x)\sin{y} + 2, \quad
\frac{\partial f}{\partial y} = \exp(-x)\cos{y} + 2y
$$

Slik at
$$
\frac{\partial^2 f}{\partial x^2} = \frac{\partial}{\partial x} \frac{\partial f}{\partial x}
= \frac{\partial}{\partial x} \big( -\exp(-x)\sin{y} + 2 \big) = \exp(-x)\sin{y}
$$
$$
\frac{\partial^2 f}{\partial y \partial x} = \frac{\partial}{\partial y} \frac{\partial f}{\partial x}
= \frac{\partial}{\partial y} \big( -\exp(-x)\sin{y} + 2 \big) = -\exp(-x)\cos{y}
$$
$$
\frac{\partial^2 f}{\partial x\partial y} = \frac{\partial}{\partial x} \frac{\partial f}{\partial y}
= \frac{\partial}{\partial x} \big( \exp(-x)\cos{y} + 2y \big) = -\exp(-x)\cos{y}
$$
$$
\frac{\partial^2 f}{\partial y^2} = \frac{\partial}{\partial y} \frac{\partial f}{\partial y}
= \frac{\partial}{\partial y} \big( \exp(-x)\cos{y} + 2y \big) = -\exp(-x)\sin{y} + 2
$$

De to blandede deriverte er like, som forventet. Vi får altså Hessematrisen

$$
H(x,y) =
\begin{pmatrix}
\exp(-x)\sin{y} & -\exp(-x)\cos{y} \\
-\exp(-x)\cos{y} & -\exp(-x)\sin{y} + 2
\end{pmatrix}
$$

Vi ønsker å finne den andrederiverte $\frac{\partial^2 f}{\partial \vec{m}\partial \vec{n}}$ i origo ($x=0,y=0$) og i retningene $\vec{m} = \frac{1}{\sqrt{2}}(1,-1)$ og $\vec{n} = \frac{1}{\sqrt{2}}(1,1)$. Vi beregner først

$$
H(0,0) =
\begin{pmatrix}
\exp(-0)\sin{0} & -\exp(-0)\cos{0} \\
-\exp(-0)\cos{0} & -\exp(-0)\sin{0} + 2
\end{pmatrix}
=
\begin{pmatrix}
0 & -1 \\
-1 & 2
\end{pmatrix}
$$

Derfor er
$$
\frac{\partial^2 f}{\partial \vec{m}\partial \vec{n}} =
\frac{1}{\sqrt{2}}(1,-1)
\begin{pmatrix}
0 & -1 \\
-1 & 2
\end{pmatrix}
\frac{1}{\sqrt{2}}
\begin{pmatrix}
1 \\
1
\end{pmatrix}
= \frac{1}{2}(
1\cdot 0 \cdot 1 + 1\cdot -1\cdot 1 + -1\cdot -1\cdot 1 + -1\cdot 2\cdot 1)
= -1
$$

### Hessematrisen i flere dimensjoner

Det fungerer på samme måte for funksjoner med flere enn to variable. For eksempel, for funksjoner med tre variabler får vi Hessematrisen

$$
H =
\left(\begin{array}{ccc}
     \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x
     \partial y} & \frac{\partial^2 f}{\partial x\partial z}\\
     \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial
     y^2} & \frac{\partial^2 f}{\partial y\partial z} \\
      \frac{\partial^2 f}{\partial z \partial x} & \frac{\partial^2 f}{\partial z \partial y} & \frac{\partial^2 f}{\partial z^2}
   \end{array}\right)
$$

Også her er matrisen symmetrisk når $f\in C^2$. Da er $\frac{\partial^2 f}{\partial x_i\partial x_j}=\frac{\partial^2 f}{\partial x_j\partial x_i}$ for alle $i,j$.

### Eksempel 2 – en funksjon av tre variabler

La oss se på $f(x,y,z)=x^2 yz$.

Da er

$$
\frac{\partial f}{\partial x} = 2xyz, \quad
\frac{\partial f}{\partial y} = x^2 z, \quad
\frac{\partial f}{\partial z} = x^2 y
$$

Da har vi

$$
\frac{\partial^2 f}{\partial x^2} = \frac{\partial}{\partial x} 2xyz = 2yz, \quad
\frac{\partial^2 f}{\partial x\partial y} = \frac{\partial}{\partial x} x^2 z = 2xz, \quad
\frac{\partial^2 f}{\partial x\partial z} = \frac{\partial}{\partial x} x^2 y = 2xy
$$

Neste er

$$
\frac{\partial^2 f}{\partial y\partial x} = \frac{\partial}{\partial y} 2xyz = 2xz, \quad
\frac{\partial^2 f}{\partial y^2} = \frac{\partial}{\partial y} x^2 z = 0, \quad
\frac{\partial^2 f}{\partial y\partial z} = \frac{\partial}{\partial y} x^2 y = x^2
$$

Og siste

$$
\frac{\partial^2 f}{\partial z\partial x} = \frac{\partial}{\partial z} 2xyz = 2xy, \quad
\frac{\partial^2 f}{\partial z\partial y} = \frac{\partial}{\partial z} x^2 z = x^2, \quad
\frac{\partial^2 f}{\partial z\partial z} = \frac{\partial}{\partial z} x^2 y = 0
$$

Den andrederiverte (Hessematrisen) er da

$$
H =
\begin{pmatrix}
2yz & 2xz & 2xy \\
2xz & 0 & x^2 \\
2xy & x^2 & 0
\end{pmatrix}
$$

### Fordypning utenfor pensum – blandede deriverte

Når vi slipper kravet om kontinuerlige andrederiverte, kan det hende at bare én av de blandede deriverte finnes. Det kan også hende at begge finnes, men har ulike verdier.

### Eksempel 3 – når en derivert mangler

Se først på funksjonen
$$
f(x,y) =
\begin{cases}
 0 & y \neq 0 \\
 1 & y=0
\end{cases}
$$

Siden $f$ er uavhengig av $x$, er $\frac{\partial f}{\partial x}=0$ overalt. Dermed er også $\frac{\partial^2 f}{\partial y\,\partial x}=0$ overalt.

Holder vi derimot $x$ fast og lar $y$ variere, er funksjonen diskontinuerlig ved $y=0$. Differansekvotienten er $(f(x,h)-f(x,0))/h=-1/h$ for $h\ne 0$. Dermed finnes verken $\frac{\partial f}{\partial y}$ eller $\frac{\partial^2 f}{\partial x\,\partial y}$ på linjen $y=0$.

### Eksempel 4 – rekkefølgen av derivasjonene

Nå ser vi på et eksempel der begge de blandede deriverte finnes i origo.

$$
f(x,y) =
\begin{cases}
 0 & (x,y) = (0,0) \\
\frac{xy(x^2-y^2)}{x^2 + y^2} & (x,y)\neq(0,0)
\end{cases}
$$

Om vi ser bort fra origo, har vi at de partiellderiverte er
$$
\frac{\partial f}{\partial x} = \frac{x^4 y + 4x^2 y^3 - y^5}{(x^2 + y^2)^2}
$$
$$
\frac{\partial f}{\partial y} = \frac{x^5 - 4x^3 y^2 - xy^4}{(x^2 + y^2)^2}.
$$

Siden $f(h,0)=f(0,h)=0$ for alle $h$, gir definisjonen av partiellderivert at $f_x(0,0)=f_y(0,0)=0$. Utenfor origo kan vi sette inn $x=0$ i den første formelen og $y=0$ i den andre. Langs aksene får vi altså

$$
\frac{\partial f}{\partial x}(0,y) = -y, \quad
\frac{\partial f}{\partial y}(x,0) = x
$$

Deriverer vi den første likheten med hensyn på $y$ og den andre med hensyn på $x$, får vi

$$
\frac{\partial^2 f}{\partial y\,\partial x}(0,0)=-1,\qquad
\frac{\partial^2 f}{\partial x\,\partial y}(0,0)=1.
$$

Her har altså rekkefølgen betydning. De **første** partiellderiverte er likevel kontinuerlige i origo. Setter vi $x=r\cos\theta$ og $y=r\sin\theta$ i uttrykkene over, blir hver av dem $r$ ganger et begrenset uttrykk i $\theta$. Begge går derfor mot null når $r\to 0$.
