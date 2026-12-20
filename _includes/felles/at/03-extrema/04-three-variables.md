### Kritiske punkter i tre dimensjoner

Hvordan finner vi største og minste verdi av en kontinuerlig funksjon på en lukket kube? Vi bruker samme metode som i [3.3 Optimering](#optimisation). I det indre av kuben undersøker vi de kritiske punktene og eventuelle punkter der funksjonen ikke er differensierbar.

På randen får vi seks todimensjonale optimeringsproblemer, ett på hver sideflate. Når vi undersøker randen av hver sideflate, får vi også med de tolv kantene og de åtte hjørnene. Langs hver kant har vi et problem i én variabel.

Her skal vi konsentrere oss om å finne og klassifisere kritiske punkter for en funksjon av tre variabler.

### Eksempel – et produkt med tre variabler

La

$$
f(x,y,z)=(x+y)(xy+z).
$$

Vi bruker produktregelen og får

$$
\begin{aligned}
\frac{\partial f}{\partial x}&=(xy+z)+y(x+y),\\
\frac{\partial f}{\partial y}&=(xy+z)+x(x+y),\\
\frac{\partial f}{\partial z}&=x+y.
\end{aligned}
$$

For å finne de kritiske punktene setter vi alle tre partiellderiverte lik null. Den siste ligningen gir $x+y=0$. Setter vi dette inn i de to første ligningene, får vi $xy+z=0$ i begge. Vi står igjen med

$$
x+y=0,\qquad xy+z=0.
$$

Når $y=-x$, blir $z=-xy=x^2$. De kritiske punktene danner altså en hel kurve. Vi skriver dem som $(t,-t,t^2)$ for $t\in\mathbb R$.

For å finne den blandede andrederiverte med hensyn på $x$ og $y$ skriver vi først $\frac{\partial f}{\partial x}=2xy+y^2+z$. Deriverer vi dette uttrykket med hensyn på $y$, får vi $2x+2y$. Til sammen får vi

$$
\begin{aligned}
\frac{\partial^2 f}{\partial x^2}&=2y,&
f_{xy}=\frac{\partial^2 f}{\partial y\partial x}&=2x+2y,&
\frac{\partial^2 f}{\partial y^2}&=2x,\\
\frac{\partial^2 f}{\partial x\partial z}&=1,&
\frac{\partial^2 f}{\partial y\partial z}&=1,&
\frac{\partial^2 f}{\partial z^2}&=0.
\end{aligned}
$$

Dermed er hessematrisen

$$
H(x,y,z)=
\begin{pmatrix}
2y & 2x+2y & 1 \\
2x+2y & 2x & 1 \\
1 & 1 & 0
\end{pmatrix}.
$$

**Hvordan bruker vi egenverdiene?**

Vi antar at $f$ har kontinuerlige andreordens partiellderiverte i en omegn av det kritiske punktet. Da gjelder følgende regler for hessematrisen i punktet.

- Hvis alle egenverdiene er negative, har vi et lokalt maksimum.
- Hvis alle egenverdiene er positive, har vi et lokalt minimum.
- Hvis minst én egenverdi er positiv og minst én er negativ, har vi et sadelpunkt. Dette gjelder også når den tredje egenverdien er null.

Hvis minst én egenverdi er null og de øvrige ikke har motsatt fortegn, avgjør ikke testen hvilken type punkt vi har.

**Tilbake til eksemplet**

På den kritiske kurven er $x+y=0$, så

$$
H(t,-t,t^2)=\begin{pmatrix}
-2t & 0 & 1 \\
0 & 2t & 1 \\
1 & 1 & 0
\end{pmatrix}.
$$

I origo er $t=0$. Da er egenverdiene $-\sqrt2$, $0$ og $\sqrt2$. Vi har altså et sadelpunkt i origo. Hvordan kan vi se det på et snitt gjennom grafen? Setter vi $y=0$, får vi $f(x,0,z)=xz$. Langs $z=x$ får vi $x^2$, og langs $z=-x$ får vi $-x^2$.

Prøv å endre `t` i koden. Funksjonen `np.linalg.eigh` gir egenverdiene i stigende rekkefølge. Kolonnene i matrisen med egenvektorer følger samme rekkefølge. En egenverdi som er nøyaktig null, kan vises som et svært lite tall på grunn av avrunding. Ser du for eksempel `-6.07e-18` i midten når `t = 0`, er den eksakte egenverdien null. Fortegnet til hver egenvektor kan også variere.

```{.pyodide-python}
#| label: felles-extrema-critical-curve-eigenvalues
import numpy as np

# Velg et punkt på den kritiske kurven.
t = 0
H = np.array([[-2*t, 0, 1], [0, 2*t, 1], [1, 1, 0]])
egenverdier, egenvektorer = np.linalg.eigh(H)

print(f"Egenverdiene er {egenverdier}\n\nEgenvektorene er\n{egenvektorer}")
```

Vi kan også regne ut egenverdiene for alle $t$ samtidig. Vi leter etter tall $\lambda$ slik at $H\vec v=\lambda\vec v$ for en vektor $\vec v\ne\vec 0$. Flytter vi alt til én side, får vi $(\lambda I-H)\vec v=\vec 0$, der $I$ er enhetsmatrisen. Et slikt system har en løsning forskjellig fra null akkurat når determinanten er null. Utvikler vi determinanten langs første rad, får vi

$$
\begin{aligned}
\det(\lambda I-H)
&=(\lambda+2t)\big((\lambda-2t)\lambda-1\big)-(\lambda-2t)\\
&=\lambda(\lambda^2-4t^2-2).
\end{aligned}
$$

Når vi setter dette lik null, får vi egenverdiene $0$ og $\pm\sqrt{4t^2+2}$. For hver verdi av $t$ er én positiv og én negativ. **Alle punktene på den kritiske kurven er sadelpunkter.**
