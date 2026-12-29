::: {.lesson-jumps}
[Avstand](#three-settings) · [Stasjonære punkter](#critical-curve) · [Egenverdier](#three-eigenvalues) · [Volum](#box-volume)
:::

### Hvor er avstanden minst? {#three-settings}

Så langt har vi valgt to koordinater og fått en høyde. Nå kan vi også velge høyden. Tenk på en sensor som kan flyttes til høyre og venstre, fram og tilbake, og opp og ned. Vi trenger tre tall for å angi posisjonen, $(x,y,z)$.

Sensoren måler avstanden i meter til et merke i $(2,1,3)$. Vi vil finne den minste avstanden. Det er lettere å regne med **kvadratet** av avstanden,

$$
f(x,y,z)=(x-2)^2+(y-1)^2+(z-3)^2.
$$

Når avstanden øker, øker også kvadratet. Begge blir minst på samme sted.

Deriver med hensyn på én koordinat om gangen. De to andre er faste. Vi får

$$
f_x=2(x-2),\qquad f_y=2(y-1),\qquad f_z=2(z-3).
$$

I et stasjonært punkt skal **alle tre** være null. Det gir $x=2$, $y=1$ og $z=3$. Her er $f=0$ kvadratmeter, så avstanden er $0$ meter. Vi har funnet merket.

```{.math-exercise}
#| label: felles-extrema-sensor-distance
#| partial-credit: true
#| field-labels: Kvadrert avstand i kvadratmeter, Avstand i meter
En sensor står i $(5,5,3)$ og et merke i $(2,1,3)$. Alle koordinatene er i meter.
Finn avstanden i rett linje fra sensoren til merket.
Kvadratet av avstanden er _[25] kvadratmeter.
Avstanden er _[5] meter.
```

::: {.reading-step title="Gå i dybden · Sensoren er inne i en kasse"}

Hva om sensoren bare kan bevege seg inne i en lukket kasse? Ligger merket i kassen, kan vi fortsatt få avstand null. Ligger det utenfor kassen, må vi undersøke randen.

På hver av de seks sideflatene er én koordinat fast. Det gir en oppgave i to variabler som vi kan løse med [samme metode som for rektangelet](#quadratic-example). Slik får vi også med de tolv kantene og de åtte hjørnene.
:::

### Kan en hel kurve bestå av stasjonære punkter? {#critical-curve}

For sensoren ga de tre ligningene ett eneste punkt. Hva skjer når flere variabler inngår i samme ledd? Vi undersøker om vi fortsatt får én løsning når vi setter alle de partiellderiverte lik null for funksjonen

$$
f(x,y,z)=(x+y)(xy+z).
$$

Begynn med $z$. Den første faktoren er konstant. Den andre har derivert $1$. Derfor er $f_z=x+y$. Allerede nå vet vi at alle stasjonære punkter må ha $x+y=0$.

Deriver så med hensyn på $x$ og $y$. Her trenger vi produktregelen. For eksempel gir den deriverte av $x+y$ bidraget $1\cdot(xy+z)$ i begge linjene.

$$
\begin{aligned}
f_x&=(xy+z)+(x+y)y,\\
f_y&=(xy+z)+(x+y)x.
\end{aligned}
$$

Sett inn $x+y=0$. Det siste leddet i hver linje forsvinner. Nå sier begge ligningene at $xy+z=0$. Dermed får vi

$$
y=-x,\qquad z=-xy=-x(-x)=x^2.
$$

Vi kan velge $x$ fritt. Kall tallet vi velger for $t$. Punktet er da $(t,-t,t^2)$. For $t=0$ får vi origo, og for $t=1$ får vi $(1,-1,1)$. Hvert valg av $t$ gir et nytt stasjonært punkt på samme kurve.

```{.math-exercise}
#| label: felles-extrema-curve-point
#| partial-credit: true
#| field-labels: y-koordinat, z-koordinat, Funksjonsverdi
De stasjonære punktene til $f(x,y,z)=(x+y)(xy+z)$ ligger på kurven $(x,y,z)=(t,-t,t^2)$, der $t$ er et reelt tall.
Finn punktet på kurven der $x=-2$. Regn så ut funksjonsverdien i dette punktet.
$y=$ _[2] og $z=$ _[4]
$f(x,y,z)=$ _[0]
```

#### Hva slags punkt er origo?

Prøv to korte skritt fra origo. Hold $y=0$ fast. Da er $f(x,0,z)=xz$.

- Gå til $(h,0,h)$. Verdien blir $h^2$.
- Gå til $(h,0,-h)$. Verdien blir $-h^2$.

Så nær origo vi vil, får vi både større og mindre verdier enn $0$. Origo er et sadelpunkt.

### Tre egenverdier i stedet for to {#three-eigenvalues}

Kan vi oppdage sadelen ved hjelp av de andrederiverte? Regelen med $\Delta$ og $a$ i [3.2](#second-derivative-test) gjaldt to variabler. Regelen med [egenverdier](#diagonalisation) virker også for tre.

#### Sett opp hessematrisen

Vi lager én rad for hver av de tre partiellderiverte. I første rad starter vi med $f_x=2xy+y^2+z$.

- Deriver $f_x$ med hensyn på $x$. Vi får $2y$.
- Deriver det samme uttrykket med hensyn på $y$. Vi får $2x+2y$.
- Deriver $f_x$ med hensyn på $z$. Vi får $1$.

Fortsett med $f_y$ og $f_z$ på samme måte. Da får vi hele hessematrisen,

$$
H(x,y,z)=\begin{pmatrix}
2y & 2x+2y & 1\\
2x+2y & 2x & 1\\
1 & 1 & 0
\end{pmatrix}.
$$

Sett inn $(x,y,z)=(t,-t,t^2)$. Summen $2x+2y$ blir null, så vi får

$$
H(t,-t,t^2)=\begin{pmatrix}
-2t & 0 & 1\\
0 & 2t & 1\\
1 & 1 & 0
\end{pmatrix}.
$$

#### Les av fortegnene

Som før forutsetter vi at punktet er stasjonært og at de andrederiverte er kontinuerlige i nærheten.

| Egenverdier | Konklusjon |
|---|---|
| Alle tre positive | Lokalt minimum |
| Alle tre negative | Lokalt maksimum |
| Minst én positiv og minst én negativ | Sadelpunkt, også når den tredje er null |
| Alle andre tilfeller | Testen gir ikke svar |

For $t=0$ vet vi allerede at vi har en sadel. Hvilke fortegn venter du å se? I koden lager vi matrisen rad for rad. `egenverdier[0]` er den minste og `egenverdier[-1]` den største.

```{.pyodide-python}
#| label: felles-extrema-critical-curve-eigenvalues
import numpy as np

t = 0
H = np.array([[-2*t, 0, 1],
              [0, 2*t, 1],
              [1, 1, 0]])
egenverdier, egenvektorer = np.linalg.eigh(H)
print("Punktet:", (t, -t, t**2))
print("Egenverdiene:", egenverdier)
print("Minst:", egenverdier[0])
print("Størst:", egenverdier[-1])
```

I origo er de eksakte egenverdiene $-\sqrt{2}$, $0$ og $\sqrt{2}$. Midterste tall kan vises som for eksempel `-6.07e-18`. Det betyr omtrent $-6{,}07\cdot 10^{-18}$. Her skyldes det lille avviket fra null avrunding i beregningen.

Prøv `t = 1` og `t = -2`. Hva skjer med fortegnene til det minste og det største tallet?

En positiv og en negativ egenverdi er nok til å slå fast at vi har en sadel. For denne funksjonen kan vi også vise det direkte for alle punktene på kurven.

::: {.reading-step title="Gå i dybden · Hvorfor er alle punktene på kurven sadelpunkter?"}

I Python undersøkte vi tre punkter. Vi kan sjekke hele kurven ved å flytte oss fra $(t,-t,t^2)$ langs én akse om gangen. Startverdien er alltid null.

$$
\begin{aligned}
f(t+h,-t,t^2)&=h\big((t+h)(-t)+t^2\big)=-th^2,\\
f(t,-t+h,t^2)&=h\big(t(-t+h)+t^2\big)=th^2.
\end{aligned}
$$

Når $t\ne 0$, har svarene motsatt fortegn for hvert skritt $h\ne 0$. Tilfellet $t=0$ sjekket vi med de to turene gjennom origo. Dermed har vi undersøkt alle punktene.
:::

### En eske med fast diagonal {#box-volume}

Vi har lett etter stasjonære punkter ved å variere én koordinat om gangen. Hva om valget av to lengder bestemmer den tredje?

Du skal lage en rettvinklet eske med størst mulig volum. Avstanden mellom to motsatte hjørner gjennom esken skal være $6\sqrt{3}$ cm. Vi bruker denne opplysningen til å gjøre oppgaven om til [optimering i to variabler](#two-variables).

#### 1. Skriv volumet ved hjelp av to lengder

Kall sidelengdene i centimeter for $x$, $y$ og $z$. Volumet er $V=xyz$. Pytagoras gir først $x^2+y^2$ som kvadratet av diagonalen i bunnen. Tar vi med høyden, får vi

$$
x^2+y^2+z^2=(6\sqrt{3})^2=108.
$$

Vi kjenner dermed $z^2=108-x^2-y^2$. For å slippe kvadratrot maksimerer vi $V^2$. Et større volum har alltid et større kvadrat. Vi står igjen med to variabler,

$$
F(x,y)=V^2=x^2y^2(108-x^2-y^2).
$$

#### 2. Undersøk randen

Tar vi med tilfellene der en side er null, får vi et lukket, begrenset område gitt ved $x\geq0$, $y\geq0$, $x^2+y^2\leq108$. På hele randen er minst én sidelengde null. Der blir volumet null. Et positivt maksimum må derfor ligge inne i området.

#### 3. Finn det stasjonære punktet

Bruk produktregelen på $F$ og trekk ut de felles faktorene.

$$
\begin{aligned}
F_x&=2xy^2(108-x^2-y^2)-2x^3y^2\\
   &=2xy^2(108-2x^2-y^2),\\
F_y&=2x^2y(108-x^2-2y^2).
\end{aligned}
$$

Siden $x$ og $y$ er positive i det indre, må begge parentesene være null. Vi får

$$
2x^2+y^2=108,\qquad x^2+2y^2=108.
$$

Trekk den andre ligningen fra den første. Da står det $x^2-y^2=0$, så $x=y$. Sett inn i den første ligningen. Da er $3x^2=108$, altså $x^2=36$. Vi får $x=y=6$ og $z^2=108-36-36=36$.

Esken med størst volum er en kube. Volumet er $6\cdot6\cdot6=216$ cm³.

#### 4. Prøv en annen høyde

```{.math-exercise}
#| label: felles-extrema-box-volume-loss
#| partial-credit: true
#| field-labels: Grunnflate i kvadratcentimeter, Volum i kubikkcentimeter, Tapt volum i kubikkcentimeter
En kube har volum $216$ cm³ og romdiagonal $6\sqrt{3}$ cm. Vi lager en eske med samme romdiagonal, kvadratisk bunn og høyde $7$ cm.
Sidelengden $x$ i bunnen og høyden $z$ målt i cm oppfyller $2x^2+z^2=108$. Skriv brøk eller bruk punktum i desimaltall.
Arealet av den nye bunnen er _[59/2] cm².
Volumet av esken er _[413/2] cm³.
Hvor mye mindre rommer esken enn kuben? _[19/2] cm³
```

Hva om vi gjør esken én centimeter lavere enn kuben i stedet? I koden finner vi først arealet av bunnen. Så ganger vi med høyden for å få volumet.

```{.pyodide-python}
#| label: felles-extrema-box-volume
for z in [5, 6, 7]:
    areal = (108 - z**2)/2
    volum = areal*z
    print("Høyde i cm:", z, "Volum i cm³:", volum)
```

Sammenlign volumtapet ved høydene $5$ og $7$ cm. Hvordan endrer grunnflaten seg i de to tilfellene?
