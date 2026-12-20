::: {.lesson-jumps}
[Funksjoner generelt](#funksjoner-generelt) · [Endelige mengder](#eksempel-1---endelige-mengder) · [Lineære transformasjoner](#eksempel-2---lineære-transformasjoner) · [Differensialligninger](#eksempel-3---løsninger-til-ordinære-differensialligninger) · [Flere variabler](#funksjoner-av-flere-variable)
:::

### Definisjonsmengde og verdimengde {#funksjoner-generelt}

Her kommer en påminnelse av diverse begrep rundt funksjoner som vi lærte i matematikk 1. Mer informasjon om begrepene kan du finne ved å lese [her](https://math.libretexts.org/Bookshelves/Linear_Algebra/Interactive_Linear_Algebra_(Margalit_and_Rabinoff)/03%3A_Linear_Transformations_and_Matrix_Algebra/3.01%3A_Matrix_Transformations).

Vi skriver $f:X\to Y$ når funksjonen $f$ sender hvert element $x\in X$ til nøyaktig ett element $f(x)\in Y$. En funksjon kan for eksempel beskrive en regel, en måling eller en algoritme.

- *Definisjonsmengden* (domenet) er $X$.
- *Verdiområdet* (kodomenet) er $Y$.
- *Verdimengden* (bildet) er $f(X)=\{f(x)\mid x\in X\}$. Den består av verdiene som funksjonen faktisk tar, så $f(X)\subseteq Y$.

I matematikk 1 så vi at funksjoner kan være [injektive, surjektive og bijektive](https://math.libretexts.org/Bookshelves/Linear_Algebra/Interactive_Linear_Algebra_(Margalit_and_Rabinoff)/03%3A_Linear_Transformations_and_Matrix_Algebra/3.02%3A_One-to-one_and_Onto_Transformations).

- En *injektiv* funksjon sender ulike elementer i $X$ til ulike verdier i $Y$.
- En *surjektiv* funksjon treffer alle elementene i $Y$, altså $f(X)=Y$.
- En *bijektiv* funksjon er både injektiv og surjektiv.

#### Eksempel 1 – endelige mengder {#eksempel-1---endelige-mengder}

For eksempel, om domenet er mengden $X = \{1,2,3\}$ og verdiområdet er $Y=\{4,5,6\}$ kan vi lage funksjonene $f:X\to Y$ og $g:X\to Y$ som følger:

1. $f(1)=4$, $f(2)=5$, $f(3)=4$
1. $g(x)=x+3$

Her er $f(X)=\{4,5\}$. Både $1$ og $3$ sendes til $4$, og ingen sendes til $6$. Dermed er $f$ verken injektiv eller surjektiv. Funksjonen $g$ er bijektiv siden hvert element i $Y$ treffes nøyaktig én gang.

Funksjoner definert på endelige mengder er kanskje mest relevant for IMAx2024.

#### Eksempel 2 – lineære transformasjoner {#eksempel-2---lineære-transformasjoner}

I matematikk 1 så vi på lineære transformasjoner (se lenkene over for en påminnelse).

Ta for eksempel matrisetransformasjonen $f(\vec{x}) = A\vec{x}$ på reelle kolonnevektorer, hvor
$$
A = \begin{pmatrix}
1 & 2 & 0 \\
-2 & 1 & -1
\end{pmatrix}.
$$

##### Oppgave om mengder og funksjonsverdier

For funksjonen $f$ over, hva er

1. definisjonsmengden?
2. verdiområdet?
3. verdimengden?

Er transformasjonen $f$ gitt over

4. injektiv?
5. surjektiv?
6. bijektiv?

#### Eksempel 3 – løsninger av en differensialligning {#eksempel-3---løsninger-til-ordinære-differensialligninger}

En differensialligning kan også bestemme en funksjon. Se for eksempel på

$$
x^2y''+xy'+(x^2-1)y=0.
$$

Vi gir startverdiene
$$
y(0)=0,\qquad y'(0)=1.
$$

Her må vi være forsiktige i $x=0$. Hvis vi deler på $x^2$ for å få $y''$ alene, mister vi nettopp punktet der startverdiene er gitt. Vi kan derfor ikke bruke den vanlige entydighetssetningen for førsteordenssystemer direkte i dette punktet.

Løsningen som er deriverbar gjennom origo og oppfyller startverdiene, er $y(x)=2J_1(x)$, der $J_1$ er en *besselfunksjon*. Den er definert for alle reelle $x$ og er begrenset. Så selv om vi skriver $y:\mathbb R\to\mathbb R$, er verdimengden en ekte delmengde av $\mathbb R$.

En annen mulighet er å la en differensialligning beskrive bevegelsen til et punkt i planet. I matematikk 1 så vi på systemer som dette

$$
\frac{d}{dt} \vec{x}(t) = \begin{pmatrix}
0 & 1 \\
-1 & 0
\end{pmatrix}
\vec{x}(t).
$$

Her starter punktet i
$$
\vec{x}(0) = \begin{pmatrix}
1 \\ 0
\end{pmatrix}.
$$
Løsningen er $\vec{x}(t)=(\cos t,-\sin t)^T$. Prøv å sette den inn i systemet. Her er $\vec{x}:\mathbb{R}\to\mathbb{R}^2$, og verdimengden er enhetssirkelen.

##### Oppgave om løsningskurver

Er du ny i Python? Les gjerne siden [Python i nettleseren](guide-00-python.qmd#python-i-nettleseren) og prøv [de første kodevinduene i 1.2](#kurveplott) først. Bruk en ny kodeblokk i 1.2 til å tegne grafene i de tre oppgavene her.

1. Plott løsningen $y(x)=2J_1(x)$ på intervallet $[-2,2]$. Anslå den største verdien på intervallet. Til tegningen kan du bruke tilnærmingen

   $$
   y(x)\approx x-\frac{x^3}{8}+\frac{x^5}{192}-\frac{x^7}{9216}.
   $$

2. Plott banen til $\vec{x}(t)$ for $0\le t\le 2\pi$. Hvilken vei går punktet rundt sirkelen? Hva skjer med verdimengden hvis du stopper ved $t=\pi$?
3. Se på startverdiproblemet
   $$
   y'=y^2+1,\qquad y(0)=0.
   $$
   Sjekk at $y(x)=\tan x$ er en løsning. Finn det største åpne intervallet som inneholder $0$ og der løsningen er definert. Plott grafen med endepunkter et lite stykke innenfor intervallet. Hvorfor går det galt hvis du tar med selve grensene? Hva er verdimengden når vi velger $\mathbb R$ som verdiområde?

### Funksjoner av flere variabler {#funksjoner-av-flere-variable}

I matematikk 2 arbeider vi særlig med *skalare funksjoner* av flere variabler. En slik funksjon $f:D\to\mathbb R$ tar inn et punkt $\vec{x}=(x_1,\ldots,x_n)$ i en mengde $D\subseteq\mathbb R^n$ og gir oss ett tall.

For eksempel kan $D$ være hele planet $\mathbb R^2=\mathbb R\times\mathbb R$ eller den delen av planet som er dekket av et kart. Da kan $f(x,y)$ angi høyden i punktet $(x,y)$.

En funksjon $f:D\to\mathbb R^m$ med $m>1$ er *vektorvaluert*. Slike funksjoner møter vi igjen i matematikk 3. Her skal vi først se på noen skalare funksjoner av to og tre variabler.

#### Eksempel 4 – differansen mellom to tall
La $f:\mathbb{R}^2\to \mathbb{R}$ være gitt ved formelen $$f(x,y)=x-y.$$
Dette er et eksempel på en funksjon av to variable. Her kan vi sette inn et punkt $(x,y)$, som for eksempel $x=1$ og $y=2$, og få ut verdien $$f(1,2)=1-2=-1.$$
Dette er også et eksempel på en lineær transformasjon, da vi kan skrive funksjonen på matriseformen
$$f(x,y)=\begin{pmatrix}
1 & -1
\end{pmatrix}\begin{pmatrix}
x\\  y
\end{pmatrix}.$$

#### Eksempel 5 – cosinus av en sum
Et annet eksempel er funksjonen $g:\mathbb{R}^2\to \mathbb{R}$, som er definert som $$g(x,y)=\cos(x+y).$$ Hvis vi bruker verdiene $x=5\pi$ og $y=3\pi$, så får vi

$$g(5\pi, 3\pi)=\cos(5\pi+3\pi)=\cos(8\pi)=1.$$

Med andre ord gir punktet $(5\pi,3\pi)$ verdien $1$ når vi setter det inn i $g$.

#### Eksempel 6 – tre variabler

Et siste eksempel er funksjonen $h:\mathbb{R}^3\to \mathbb{R}$ definert som $$h(x,y,z)=x^2-y^2+z.$$ Om vi setter inn punktet $(1,2,3)$, så får vi verdien
$$h(1,2,3)=1^2-2^2+3=1-4+3=0.$$

##### Oppgave om funksjonsverdier

- Hva får du om du setter inn punktet $(4,1)$ i funksjonen $f$?
- Hvor mange variable har funksjonene $g$ og $h$ i eksemplene over?
- Hva får du om du setter inn punktet $(2,3,4)$ i funksjonen $h$?
