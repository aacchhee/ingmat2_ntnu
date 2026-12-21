### Derivasjon i koordinatretningene {#coordinate-directions}

De retningsderiverte langs enhetsvektorene i de positive koordinatretningene kalles *partiellderiverte*. Vi skal se på hvordan vi beregner og tolker dem. I 2.3 bruker vi dem til å finne den deriverte i andre retninger for deriverbare funksjoner.

### Grafisk tolkning av partiellderiverte

La $f:\mathbb{R}^2\to \mathbb{R}$ være en funksjon.

Den partiellderiverte $\frac{\partial f}{\partial x} (x, y)$ defineres som den deriverte av $f (x, y)$ når $y$ betraktes som konstant. Der dette uttrykket finnes, er det lik den retningsderiverte i punktet $(x,y)$ i retningen $\vec{e}_x=(1,0)^T$.

Likedan er $\frac{\partial f}{\partial y}(x, y)$ den deriverte når $x$ betraktes som konstant. Den ekvivalente definisjonen i dette tilfellet er da at $\frac{\partial f}{\partial y}(x, y)$ kan betraktes som den retningsderiverte i punktet $(x,y)$ i retningen $\vec{e}_y=(0,1)^T$.

Vi skriver også $f_x$ for $\frac{\partial f}{\partial x}$ og $f_{xx}$ for $\frac{\partial^2 f}{\partial x^2}$. I $f_{xx}$ har vi derivert to ganger med hensyn på $x$. I $f_{xy}$ deriverer vi først med hensyn på $x$ og deretter med hensyn på $y$, slik at $f_{xy}=\frac{\partial}{\partial y}(f_x)=\frac{\partial^2 f}{\partial y\,\partial x}$.

Tenk deg at vi skjærer gjennom grafen $z=f(x,y)$ med det vertikale planet $y=b$. Snittkurven har høyde $f(x,b)$ langs en linje parallell med $x$-aksen i grunnplanet. Stigningstallet ved $x=a$ er $\frac{\partial f}{\partial x}(a,b)$. Snittet $x=a$ gir på samme måte $\frac{\partial f}{\partial y}(a,b)$ ved $y=b$.

### Eksempel 1 – et produkt

Vi ønsker å finne de partiellderiverte til funksjonen $f:\mathbb{R}^2\to \mathbb{R}$ definert som
$f (x, y) = x y$.
Som nevnt over, kan vi beregne de partiellderiverte akkurat som den ordinære deriverte,
da vi holder de variablene som ikke skal deriveres konstant.

Dermed er de partiellderiverte gitt ved
$$\frac{\partial f}{\partial x} (x, y)=\frac{\partial (xy)}{\partial x}=y\frac{\partial x}{\partial x}   = y$$
og
$$\frac{\partial f}{\partial y} (x, y)=\frac{\partial (xy)}{\partial y}=x\frac{\partial y}{\partial y}   = x.$$

### Eksempel 2 – et produkt av potenser

La oss denne gangen ta for oss de partiellderiverte til funksjonen
$g (x, y) = x^3 y^2$.

Da er de partiellderiverte gitt ved
$$\frac{\partial g}{\partial x} (x, y)=\frac{\partial (x^3 y^2)}{\partial x} =y^2\frac{\partial x^3 }{\partial x}  = 3 x^2 y^2$$
og
$$\frac{\partial g}{\partial y} (x, y)=\frac{\partial (x^3 y^2)}{\partial y} =x^3\frac{\partial y^2 }{\partial y}  = 2 x^3 y.$$

### Eksempel 3 – sinus av et produkt
Det siste eksemplet er
$h(x,y) = \sin(xy).$ Vi beregner ved å bruke kjerneregelen at
$$\frac{\partial h}{\partial x}(x,y) =\frac{\partial \sin(xy)}{\partial x}= y\cos(xy).$$
En lignende beregning gir oss at
$$\frac{\partial h}{\partial y}(x,y)=\frac{\partial \sin(xy)}{\partial y} = x\cos(xy).$$
