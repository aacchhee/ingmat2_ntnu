::: {.lesson-jumps}
[Elektrofag](#elektrofag) · [Informatikk](#informatikk) · [Kjemi](#kjemi-og-materialteknologi) · [Logistikk](#logistikk) · [Geomatikk](#geomatikk) · [Termodynamikk](#termodynamikk) · [Fysikk](#fysikk)
:::

Hvordan brukes funksjoner av flere variabler i ingeniørfagene? Her får du en smakebit fra ulike studieprogrammer. Du vil lære mer om de fysiske størrelsene i fagene dine.

I en konstruksjon kan kraft, moment, tetthet og temperatur variere med posisjonen $\vec{x}$. Kraft og moment er vektorer. Et kraftfelt kan derfor beskrives med en funksjon $F:D\to\mathbb R^3$, der $D\subseteq\mathbb R^3$ er området vi undersøker. Tetthet og temperatur er skalarer. Vi kan for eksempel beskrive tettheten med $\rho:D\to\mathbb R$.

I en modell av vind eller havstrømmer nær jordoverflaten kan vi se bort fra høyden og bare ta med bevegelsen i horisontalplanet. Da kan vi bruke et todimensjonalt vektorfelt.

Hva med spenning? Tenk deg at vi skjærer gjennom et materiale i et punkt $\vec{x}$. Kraften per areal på snittflaten avhenger av hvordan vi legger snittet. Vi angir retningen med en enhetsnormal $\vec{n}$. Spenningsvektoren på flaten er

$$
\vec{\tau}(\vec{x},\vec{n})=\sigma(\vec{x})\vec{n}.
$$

Holder vi $\vec{x}$ fast, gir matrisen $\sigma(\vec{x})$ en lineær avbildning fra $\mathbb R^3$ til $\mathbb R^3$. Denne matrisen kalles *spenningstensoren*. I klassisk konstruksjonsmekanikk er den symmetrisk (se Bell, *Konstruksjonsmekanikk*, II.9). Dermed kan vi se på $\sigma$ som en funksjon fra $D$ til rommet av symmetriske $3\times3$-matriser. Tøyning kan beskrives på samme måte (se Bell, II.10).

### Elektrofag {#elektrofag}

Elektriske og magnetiske felt er eksempler på vektorfelt. Det samme gjelder strømtetthet, elektrisk polarisering og magnetisering. Ladningstetthet og elektrisk potensial er eksempler på skalarfelt.

Hvis feltene også varierer med tiden, legger vi til en variabel $t$. Da kan vi skrive det elektriske feltet som $E:\mathbb R^3\times\mathbb R\to\mathbb R^3$ og det elektriske potensialet som $V:\mathbb R^3\times\mathbb R\to\mathbb R$.

I en elektrisk krets gir Ohms lov spenningen som en funksjon av strøm og motstand, $V(I,R)=IR$. I vekselstrømskretser bruker vi ofte komplekse tall og skriver $V(I,Z)=IZ$, der $Z$ er impedansen.

Hva skjer når motstanden varierer med temperaturen? Kjenner vi funksjonen $R(T)$, kan vi skrive $V(I,T)=I\,R(T)$. Nå er de to uavhengige variablene strøm og temperatur.

### Informatikk {#informatikk}

Du møter funksjoner både i diskret matematikk, bildebehandling og maskinlæring.

Et fargebilde kan beskrives med en funksjon $b:D\to\mathbb R^3$, der $D\subseteq\mathbb R^2$ er området bildet dekker. Hvert punkt $(x,y)$ får tre fargeverdier, for eksempel $(x,y)\mapsto(R,G,B)$ for rødt, grønt og blått. Når vi bare lagrer verdier i endelig mange punkter $(x_i,y_i)$, har vi gjort en *diskretisering* av funksjonen.

### Kjemi og materialteknologi {#kjemi-og-materialteknologi}

Materialteknologi bruker mange av de samme funksjonene som mekanikk (spenning, tøyning osv.) og termodynamikk (temperatur, entropi, varmekapasitet osv.).

I tillegg er *konsentrasjonen* av et stoff viktig. Det er typisk et reelt tall. Hvis konsentrasjonen varierer med posisjon, så vil vi ha en funksjon
$\mathbb{R}^3 \rightarrow \mathbb{R}$.

Et annet eksempel på en materialegenskap er [refleksjonsfaktoren](https://snl.no/refleksjonsfaktor). I en enkel modell er den et tall. Mer detaljerte [modeller for refleksjon](https://en.wikipedia.org/wiki/Bidirectional_reflectance_distribution_function) tar hensyn til retningen lyset kommer fra, retningen vi observerer det i og bølgelengden.

### Logistikk {#logistikk}

Vi har skalare funksjoner $f(t)$ når vi sporer lagerføring av en vare på en fabrikk gjennom tiden.

Men hva skjer hvis vi vil følge varene mens de beveger seg langs en vei? Da kan vi beskrive varetettheten som en funksjon $f:X\times\mathbb R\to\mathbb R$. Her angir $x\in X$ posisjonen langs veien og $t$ tiden. For en vei med lengde $L$ kan vi bruke $X=[0,L]$.

### Geomatikk {#geomatikk}

Jordas tyngdepotensial $W$ er en skalar funksjon av posisjonen i rommet. *Geoiden* er en nivåflate der $W$ har en bestemt konstant verdi.

I geomatikk beskriver vi ofte geoidens høyde over en valgt referanseellipsoide. Denne høyden kan vi skrive som en funksjon $N(\varphi,\lambda)$ av breddegrad $\varphi$ og lengdegrad $\lambda$. Vi kan for eksempel bruke $-90^\circ\leq\varphi\leq90^\circ$ og $-180^\circ\leq\lambda<180^\circ$. Ved polene beskriver alle lengdegrader samme punkt.

### Termodynamikk {#termodynamikk}

For et enkelt kompressibelt system i likevekt med fast masse og sammensetning kan vi beskrive tilstanden med to uavhengige tilstandsvariabler. Ofte velger vi to av størrelsene temperatur ($T$), trykk ($p$) og volum ($V$). Vi må sjekke at de er uavhengige. Når væske og damp av et rent stoff er i likevekt, bestemmer for eksempel temperaturen trykket.

Velger vi $T$ og $V$ som uavhengige variabler, kan vi skrive indre energi, entropi og entalpi som funksjoner av $(T,V)$. Hvor mye varme vi tilfører på vei fra én tilstand til en annen, avhenger også av prosessen vi velger.

Vi kan også tegne trykket til vann som en flate over et område i $(T,V)$-planet. Den skotske fysikeren James Clerk Maxwell laget en [fysisk modell av en termodynamisk flate](https://en.wikipedia.org/wiki/Maxwell's_thermodynamic_surface) i gips.

### Fysikk {#fysikk}

I fluidmekanikk trenger vi både hastighetsfeltet $u(\vec{x},t)$ og trykket $p(\vec{x},t)$. Hastigheten er en vektor, mens trykket er en skalar. I en stasjonær strømning avhenger begge bare av posisjonen.

Hvor havner en partikkel som starter i punktet $\vec{x}_0$ ved tiden $t_0$? Vi finner banen ved å løse startverdiproblemet

$$
\dot{\vec{x}}(t)=u\big(\vec{x}(t),t\big),\qquad \vec{x}(t_0)=\vec{x}_0.
$$

Et elektrostatisk felt kan beskrives ved et skalarpotensial. Også i fluidmekanikk kan vi noen ganger bruke en enkelt skalar funksjon for å beskrive et helt vektorfelt. Et glatt, virvelfritt hastighetsfelt på et enkelt sammenhengende område har et *hastighetspotensial* $\phi$ slik at $u=\nabla\phi$. Vi skal se nærmere på gradienten $\nabla\phi$ i kapittel 2.
