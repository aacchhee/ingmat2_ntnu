::: {.lesson-jumps}
[To koordinater](#several-variables) · [Tillatte verdier](#domain-range) · [Tre målinger](#finite-sets) · [En pil som svar](#linear-maps) · [Endring over tid](#differential-equations)
:::

### Hvor høyt over bunnen? {#several-variables}

Hvor bred er vannflaten når vannet står 4 cm over bunnen av en skål? Svaret avhenger av formen på skålen. Først finner vi ut hvordan vi kan beskrive formen med en formel. I [fane 1.2](#water-level) kan du fylle skålen og undersøke svaret.

På verkstedet skal vi kontrollere innsiden av en skål. En målespiss kan flyttes til høyre og venstre, fram og tilbake, opp og ned. Vi setter spissen i bunnen og nullstiller alle tre målerne.

Vi vil måle 1 cm til høyre og 2 cm fram fra midten. Hvor høyt over bunnen skal spissen være når den treffer innsiden av skålen akkurat der?

På tegningen står det at vi skal kvadrere de to avstandene og legge sammen tallene. Alle målene er oppgitt i centimeter. Vi regner ut $1^2+2^2=1+4=5$. Måleren for høyden skal vise **5 cm**.

Vi gir målene navn. Da kan vi bruke samme regnestykke overalt i skålen.

| Navn | Hva leser vi av? | I forsøket |
|:---|:---|---:|
| $x$ | Hvor langt til høyre? Negativt mot venstre. | $1$ |
| $y$ | Hvor langt fram? Negativt bakover. | $2$ |
| $z$ | Hvor høyt over bunnen? | $5$ |

Paret $(1,2)$ angir stedet sett ovenfra. Det første tallet er alltid $x$, det andre er $y$. Tallene kalles **koordinater**. Med høyden får vi tre koordinater $(1,2,5)$ som angir hvor spissen er i rommet. Nullpunktet $(0,0,0)$ kalles *origo*.

#### To tall inn, ett tall ut

Hvert sted har én høyde. En slik regel kalles en **funksjon**. Vi kaller regelen $f$ og skriver

$$
z=f(x,y)=x^2+y^2.
$$

Les $f(1,2)$ som «høyden når $x$ er 1 og $y$ er 2». Bokstavene $x$ og $y$ kalles *variabler* fordi vi kan endre dem. Tallet vi får ut, her 5, er *funksjonsverdien*.

```{.math-exercise}
#| label: felles-surfaces-probe-height
#| field-labels: Høyde til venstre, Høyde rett fram
#| partial-credit: true
Flytt spissen til venstre for midten. Husk at $(-2)^2=(-2)\cdot(-2)$.
$f(-2,1)=$ _[5] cm.
Skyv deretter spissen inn til $x=0$ uten å endre $y$.
$f(0,1)=$ _[1] cm.
```

#### Fra formel til Python

::::: {.grid}
::: {.g-col-12 .g-col-lg-5}
I Python skriver vi $x^2$ som `x**2`. Hvilke av de tre stedene tror du har samme høyde?

Les én linje om gangen. `def` gir regelen et navn. `return` gir resultatet tilbake. `print` viser det.
:::

::: {.g-col-12 .g-col-lg-7}
```{.pyodide-python}
#| label: felles-surfaces-point-height
def skaal(x, y):
    return x**2 + y**2

for x in [-1, 0, 1]:
    print(x, skaal(x, 2))
```
:::
:::::

Har du ikke kjørt et kodevindu før? Du kan prøve [Python i nettleseren](guide-00-python.qmd#run).

Løkken `for` bruker først $x=-1$, så $0$, så $1$. Den andre kolonnen viser høydene $5$, $4$ og $5$ cm. Bytt ut `2` med `0` i den siste linjen. Hvor mange centimeter lavere kommer spissen i hver av de tre posisjonene? Se på leddet $y^2$ for å forklare svaret.

Rekkefølgen kan være lett å glemme når $f(1,2)=f(2,1)$. Prøv samme bytte i en annen regel, $g(x,y)=x^2+2y$. Nå får vi $g(1,2)=5$, men $g(2,1)=6$.

### Hvor kan vi måle, og hvilke svar kan vi få? {#domain-range}

Formelen $x^2+y^2$ virker for alle tallpar. Den virkelige skålen tar slutt ved kanten. Tenk deg at kanten er en sirkel med radius 3 cm, sett ovenfra. Treffer vi skålen hvis vi går 2 cm til høyre og 2 cm fram?

Tegn en rettvinklet trekant med de to forflytningene som korte sider. Avstanden $r$ fra midten til spissen, målt på tegningen ovenfra, er den lange siden. Pytagoras gir

$$
r^2=x^2+y^2,\qquad r=\sqrt{x^2+y^2}.
$$

Ved $(2,2)$ får vi $r^2=8$. Siden $8<3^2$, er avstanden mindre enn 3 cm. Vi er innenfor kanten. Høyden er 8 cm. Legg merke til at avstanden og høyden har forskjellige tallverdier.

```{.math-exercise}
#| label: felles-surfaces-rim-reach
#| field-labels: Avstand fra midten, Høyde over bunnen
#| partial-credit: true
Ved $(1,2)$ er høyden $1^2+2^2=5$. Skriv for eksempel `sqrt(3)` for $\sqrt{3}$.
Hvor langt fra midten er punktet sett ovenfra? _[sqrt(5)] cm.
Hvor høyt over bunnen ligger selve kanten når radien er 3 cm? _[9] cm.
```

Vi skiller mellom tre mengder. En *mengde* er en samling, for eksempel alle stedene vi kan måle i skålen.

- **Definisjonsmengden** $D_f$ består av alle tillatte tallpar. Her er det hele sirkelskiven, med kanten.
- **Verdimengden** $V_f$ består av alle svarene vi faktisk får. Her får vi alle høyder fra 0 til 9 cm. For å treffe en høyde $h$ i dette intervallet kan vi velge $x=\sqrt h$ og $y=0$.
- **Verdiområdet** forteller hvilken mengde vi har valgt å oppgi svarene i. Vi kan velge alle reelle tall, selv om måleren aldri viser en negativ høyde i skålen.

#### Slik leser du symbolene

Vi bruker $\mathbb R$ om alle reelle tall, altså tallene på tallinja. $\mathbb R^2$ er alle par av slike tall, ett par for hvert punkt i planet. $\mathbb R^3$ er alle talltripler, ett for hvert punkt i rommet.

$$
D_f=\{(x,y)\in\mathbb R^2\mid x^2+y^2\le 9\},
\qquad V_f=[0,9].
$$

Les $\in$ som «tilhører» og streken $\mid$ som «slik at». Her står det «alle tallpar i planet slik at $x^2+y^2$ er høyst 9». De rette klammene i $[0,9]$ betyr at begge endepunktene er med.

Vi skriver $f\colon D_f\to\mathbb R$. Til venstre for pila står definisjonsmengden. Til høyre står verdiområdet. Funksjonen gir ett tall, en *skalar*, for hvert punkt. Vi kaller den derfor en **skalar funksjon**.

En måler inne i et rom kan også trenge avstanden over gulvet. Da kan temperaturen $T(x,y,z)$ i grader celsius avhenge av **tre** variabler. Svaret er fortsatt ett tall.

#### Når selve formelen setter en grense

Prøv å sette $x=4$ og $y=2$ inn i

$$
q(x,y)=\frac{y}{\sqrt{x-y^2}}.
$$

Vi får $\sqrt{4-2^2}=0$ i nevneren. Kvadratroten av null finnes, men vi kan ikke dele på null. Hvis $x$ er mindre enn $y^2$, er tallet under rottegnet negativt og har ingen reell kvadratrot. Vi trenger derfor $x-y^2>0$, altså $x>y^2$.

Tegn kurven $x=y^2$ ved å merke av $(0,0)$, $(1,1)$, $(1,-1)$, $(4,2)$ og $(4,-2)$. Vi får en parabel som åpner seg mot høyre. Definisjonsmengden ligger **til høyre for** kurven. Tegn kurven stiplet for å huske at den er utelatt.

```{.math-exercise}
#| label: felles-surfaces-root-slice
#| vars: x
#| field-labels: Uttrykket under rottegnet, Funksjonsverdien
#| partial-credit: true
Hold $y=-2$ fast i $q(x,y)=y/\sqrt{x-y^2}$.
Hva står under rottegnet etter innsetting? _[x-4]
Gå til $x=5$. Hva blir $q(5,-2)$? _[-2]
```

### Tre målinger og to ulike svar {#finite-sets}

En robot stopper bare ved $x=-1$, $0$ og $1$ langs linjen $y=0$. Det gir en *endelig mengde* med tre steder. Høydene blir $1$, $0$ og $1$. Høyden 1 dukker opp to ganger, men vi tar den bare med én gang i verdimengden $\{0,1\}$.

Kan du bruke høyden alene til å finne stedet? Når du får 0, vet du hvor spissen er. Når du får 1, står du igjen med to muligheter.

::: {.callout-note collapse="true"}
### Fordypning · tre navn på hvordan en funksjon treffer

En funksjon er *injektiv* når ulike inndata alltid gir ulike svar. De to målingene med høyde 1 viser at funksjonen vår ikke er injektiv.

En funksjon er *surjektiv* når den treffer hele det valgte verdiområdet. Velger vi $\{0,1\}$, er funksjonen surjektiv. Velger vi $\{0,1,2\}$, mangler vi et treff på 2.

En *bijektiv* funksjon er både injektiv og surjektiv. Lar vi roboten bare måle ved $x=0$ og $x=1$, og velger $\{0,1\}$ som verdiområde, treffer vi begge høydene nøyaktig én gang. Da kan vi gå begge veier mellom sted og høyde.
:::

Du har nå det du trenger for å [tegne et snitt gjennom skålen](#vertical-sections). De to siste eksemplene her viser andre typer funksjoner vi møter senere.

### Når svaret har to deler {#linear-maps}

Tenk deg at to motorer flytter spissen. Ett trinn med den første flytter den 1 mm til høyre og 1 mm fram. Ett trinn med den andre flytter den 1 mm til høyre og 1 mm bakover. Kjører vi den første 3 trinn og den andre 1 trinn, flytter vi oss $3+1=4$ mm til høyre og $3-1=2$ mm fram.

La $a$ og $b$ være antall trinn for hver motor. Vi kan skrive hele forflytningen i millimeter som et par

$$
L(a,b)=(a+b,a-b).
$$

Et slikt par som forteller hvor langt og i hvilken retning vi flytter oss, kalles en **vektor**. Tenk på en pil fra start til slutt. Pila $(4,2)$ har lengde $\sqrt{4^2+2^2}=\sqrt{20}$ mm, igjen ved Pytagoras. Lengden kalles også vektorens *norm*.

Funksjonen $L$ er *vektorvaluert*. Den gir én pil som svar. Den er også en **lineær avbildning**. Det kan du se på to måter.

- Dobler vi begge motortallene, får vi $(8,4)$ i stedet for $(4,2)$. Pila blir dobbelt så lang. Mer generelt får vi samme resultat enten vi ganger begge motortallene med en faktor først, eller ganger begge tallene i svaret med den samme faktoren etterpå.
- Kjører vi først motorene med innstillingene $(3,1)$ og deretter $(1,1)$, får vi pilene $(4,2)$ og $(2,0)$. Til sammen flytter vi oss $(6,2)$. Vi får samme svar om vi summerer innstillingene først, for $L(4,2)=(6,2)$.

Disse to reglene gjelder for alle innstillinger i modellen, også for brøkdeler av trinn. Et negativt antall trinn betyr at motoren går motsatt vei. Ganger vi begge tallene med $-2$, blir pila dobbelt så lang og peker motsatt vei.

```{.math-exercise}
#| label: felles-surfaces-motor-displacement
#| field-labels: Mot høyre, Framover
#| partial-credit: true
Begge motorene går 2 trinn. Bruk $L(a,b)=(a+b,a-b)$.
Hvor langt flytter spissen seg mot høyre? _[4] mm.
Hvor langt flytter den seg framover? _[0] mm.
```

### Når vi kjenner endringen {#differential-equations}

Vi kan også beskrive en funksjon ved å oppgi hvor vi starter og hvordan verdien endrer seg. Hvis spissen starter 1 cm over bunnen og løftes 2 cm hvert sekund, er den 7 cm over bunnen etter 3 sekunder. Etter $t$ sekunder er høyden $h(t)=1+2t$.

Vi bruker $h'(t)$ som symbol for hvor raskt høyden endrer seg. Dermed kan vi gi den samme beskjeden med to korte uttrykk

$$
h(0)=1,\qquad h'(t)=2.
$$

Det første forteller hvor spissen starter. Det andre er et enkelt eksempel på en *differensialligning*, en ligning som inneholder en funksjons endringsfart. Uten starthøyden ville også $h(t)=5+2t$ passet med farten.

Nå lar vi spissen følge skålens innside. Hva skjer med høyden om vi kjører rett gjennom bunnen fra venstre mot høyre? Hva om vi kjører i en sirkel rundt midten? I [neste fane](#plotting) tegner vi begge banene.
