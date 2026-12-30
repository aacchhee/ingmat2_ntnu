::: {.lesson-jumps}
[Fra sted til høyde](#several-variables) · [Tillatte verdier](#domain-range) · [En grense i formelen](#root-domain) · [Forflytning](#linear-maps)
:::

### Fra sted til høyde {#several-variables}

På verkstedet skal vi kontrollere innsiden av en skål. Vi setter målespissen i bunnen og nullstiller målerne. Så løfter vi spissen og flytter den **1 cm til høyre** og **2 cm fram**.

Gjett hvor høyt spissen treffer skålen. Velg **Senk spissen** og se hva høydemåleren viser.

{{< include /_includes/felles/g2024/01-surfaces/probe.html >}}

Etter målingen viser den oransje streken høyden. Den går loddrett fra spissen ned til samme nivå som bunnen. Der skålen skjuler streken, er den stiplet. Drei skålen og se hva som skjer.

Bytt om de to målene med skyveknappene. Blir høyden større, mindre eller den samme når du måler **2 cm til høyre** og **1 cm fram**?

#### Fra måling til regnestykke

For akkurat denne skålen kan vi finne høyden uten å måle. Bruk centimeter, gang hvert av de to tallene med seg selv og legg sammen. For det første stedet får vi $1^2+2^2=5$. Høyden er 5 cm.

Vi gir målene navn. Da kan vi bruke samme regnestykke overalt i skålen.

| Navn | Hva leser vi av? | I forsøket |
|:---|:---|---:|
| $x$ | Hvor langt til høyre? Negativt mot venstre. | $1$ |
| $y$ | Hvor langt fram? Negativt bakover. | $2$ |
| $z$ | Hvor høyt over bunnen? | $5$ |

Paret $(1,2)$ angir stedet sett ovenfra. Det første tallet er alltid $x$, det andre er $y$. Tallene kalles **koordinater**. Med høyden får vi tre koordinater $(1,2,5)$ som angir hvor spissen er i rommet. Nullpunktet $(0,0,0)$ kalles *origo*.

#### To tall inn, ett tall ut

På hvert sted i skålen treffer spissen overflaten i én bestemt høyde. Når hvert tillatt tallpar gir nøyaktig ett svar, har vi en **funksjon** av to variabler. Vi kaller regelen $f$ og skriver

$$
z=f(x,y)=x^2+y^2.
$$

Les $f(1,2)$ som «høyden når $x$ er 1 og $y$ er 2». Bokstavene $x$ og $y$ kalles *variabler* fordi vi kan endre dem. Tallet vi får ut, her 5, er *funksjonsverdien*.

```{.math-exercise}
#| label: felles-surfaces-probe-height
#| field-labels: Høyde til venstre, Høyde rett fram
#| partial-credit: true
Høyden i skålen er $f(x,y)=x^2+y^2$. Alle mål er i cm. Flytt spissen 2 cm til venstre og 1 cm fram fra midten.
$f(-2,1)=$ _[5] cm.
Skyv deretter spissen inn til $x=0$ uten å endre $y$.
$f(0,1)=$ _[1] cm.
```

#### Tre steder langs en rett linje

Du kan kjøre koden her på siden. Se [Python i nettleseren](guide-00-python.qmd#run) hvis du trenger hjelp til å komme i gang.

Hold $y=2$ fast. Hvilke av stedene med $x=-1$, $0$ og $1$ tror du har samme høyde?

I Python skriver vi $x^2$ som `x**2`.

Les én linje om gangen. `def` gir regelen et navn. `return` gir resultatet tilbake. `print` viser det.

```{.pyodide-python}
#| label: felles-surfaces-point-height
def skaal(x, y):
    return x**2 + y**2

for x in [-1, 0, 1]:
    print(x, skaal(x, 2))
```

Løkken `for` bruker én $x$-verdi om gangen. Les av $x$ i første kolonne og høyden i den andre. Bytt ut `2` med `0` i den siste linjen. Sammenlign utskriftene.

```{.math-exercise}
#| label: felles-surfaces-height-drop
#| field-labels: Fall i høyde
I skålen er høyden $z=x^2+y^2$, målt i cm. Hold $x$ fast og flytt spissen fra $y=2$ til $y=0$.
Hvor mange centimeter lavere kommer spissen? _[4] cm.
```

Hvordan ser du av formelen at fallet blir det samme for alle tre verdiene av $x$?

Husker du de to målingene i skålen? Vi får $f(1,2)=f(2,1)$ fordi vi kvadrerer begge tallene. Kan vi alltid bytte om koordinatene? Prøv med $g(x,y)=x^2+2y$. Hvilket tall skal kvadreres i $g(1,2)$, og hvilket i $g(2,1)$?

### Fra bunnen til kanten {#domain-range}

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
I en skål er høyden $z=x^2+y^2$. Alle mål er i cm. Spissen er i $(1,2)$ sett ovenfra. Skriv for eksempel `sqrt(3)` for $\sqrt{3}$.
Hvor langt fra midten $(0,0)$ ligger spissen på kartet? _[sqrt(5)] cm.
En annen skål følger samme formel og har radius 4 cm. Hvor høyt over bunnen ligger kanten på denne skålen? _[16] cm.
```

#### Definisjonsmengde og verdimengde

En *mengde* er en samling. Når vi skal beskrive en funksjon, trenger vi å skille mellom stedene vi kan velge og svarene vi kan få.

- **Definisjonsmengden** $D_f$ består av alle tillatte tallpar. Her er det hele sirkelskiven, med kanten.
- **Verdimengden** $V_f$ består av alle svarene vi faktisk får. Her får vi alle høyder fra 0 til 9 cm. For å treffe en høyde $h$ i dette intervallet kan vi velge $x=\sqrt h$ og $y=0$.
- **Verdiområdet** forteller hvilken mengde vi har valgt å oppgi svarene i. Vi kan velge alle reelle tall, selv om måleren aldri viser en negativ høyde i skålen.

Vi bruker $\mathbb R$ om alle reelle tall, altså tallene på tallinja. $\mathbb R^2$ er alle par av slike tall, ett par for hvert punkt i planet. $\mathbb R^3$ er alle talltripler, ett for hvert punkt i rommet.

$$
D_f=\{(x,y)\in\mathbb R^2\mid x^2+y^2\le 9\},
\qquad V_f=[0,9].
$$

Les $\in$ som «tilhører» og streken $\mid$ som «slik at». Her står det «alle tallpar i planet slik at $x^2+y^2$ er høyst 9». De rette klammene i $[0,9]$ betyr at begge endepunktene er med.

Vi skriver $f\colon D_f\to\mathbb R$. Til venstre for pila står definisjonsmengden. Til høyre står verdiområdet. Funksjonen gir ett tall, en *skalar*, for hvert punkt. Vi kaller den derfor en **skalar funksjon**.

Hva om vi løfter målespissen fra skålen og måler lufttemperaturen rundt den? Da trenger vi også høyden for å angi stedet. Temperaturen $T(x,y,z)$ er fortsatt ett tall, målt i grader celsius.

#### Tre målinger og to ulike svar {#finite-sets}

Tilbake i skålen måler vi nå høyden bare på de tre stedene fra kodevinduet med $y=2$. Nå består definisjonsmengden av $(-1,2)$, $(0,2)$ og $(1,2)$. Det er en *endelig mengde*. Høydene blir $5$, $4$ og $5$ cm. Siden vi tar med hver verdi bare én gang, er verdimengden $\{4,5\}$.

Kan du bruke høyden alene til å finne stedet? Når måleren viser 4 cm, vet du hvor spissen er. Når den viser 5 cm, står du igjen med to muligheter.

::: {.reading-step title="Gå i dybden · Tre navn på hvordan en funksjon treffer"}

En funksjon er *injektiv* når ulike inndata alltid gir ulike svar. De to målingene med høyde 5 viser at funksjonen vår ikke er injektiv.

En funksjon er *surjektiv* når den treffer hele det valgte verdiområdet. Velger vi $\{4,5\}$, er funksjonen surjektiv. Velger vi $\{4,5,6\}$, mangler vi et treff på 6.

En *bijektiv* funksjon er både injektiv og surjektiv. Måler vi bare ved $x=0$ og $x=1$ med $y=2$, og velger $\{4,5\}$ som verdiområde, treffer vi begge høydene nøyaktig én gang. Da kan vi gå begge veier mellom sted og høyde.
:::

### Når formelen setter en grense {#root-domain}

I skålen avgjorde kanten hvilke steder vi kunne velge. I andre oppgaver kan vi lese av begrensningene i selve formelen. Prøv å sette $x=4$ og $y=2$ inn i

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

Hva endrer seg når kvadratroten er selve høyden og ikke står i en nevner?

```{.math-exercise}
#| label: felles-surfaces-roof-domain
#| field-labels: Under roten i første punkt, Under roten i andre punkt
#| partial-credit: true
Høyden på et kuppeltak er $z=\sqrt{4-x^2-y^2}$. Regn ut tallet **under rottegnet**, også når tallet er negativt.
Ved $(1,1)$ får du _[2].
Ved $(2,1)$ får du _[-1].
```

::: {.reading-step title="Gå i dybden · Hvor slutter flaten?"}

Tenk deg et kuppeltak med høyde $z=\sqrt{4-x^2-y^2}$. Hvorfor mangler det tak over hjørnene på kartet? Prøv først $(1,1)$ og deretter $(2,1)$ med **Sett punkt** under kartet. Sammenlign det du ser med det du får når du setter inn koordinatene i formelen.

```{.jsxgraph #surface-dome scene="explorer" expression="sqrt(4-x^2-y^2)" x="1" y="1" fallback="En halvkule og kartet over den på området fra −2 til 2 langs begge aksene. Undersøk hvor kvadratroten av 4 − x² − y² er definert."}
```

Prøv også $(2,0)$. Kan høyden være null her? Hva er forskjellen på denne roten og roten i nevneren i $q$ ovenfor?

Du kan tegne egne flater i [matematikkverkstedet](guide-00-python.qmd#surface-explorer).
:::

### Fra et sted til en forflytning {#linear-maps}

Til nå har vi valgt hvor vi vil måle. Hvordan får vi spissen dit? På verkstedet flytter to motorer spissen på skrå. Se bevegelsen ovenfra. Nå måler vi i **millimeter**.

- Motor 1 flytter spissen 1 mm til høyre og 1 mm fram per trinn.
- Motor 2 flytter spissen 1 mm til høyre og 1 mm bakover per trinn.

Kjør motor 1 tre trinn. Før du kjører motor 2 ett trinn, gjett hva som skjer med avstanden framover. Følg pilene og se hvilke tall som endrer seg.

{{< include /_includes/felles/g2024/01-surfaces/motors.html >}}

Les av forflytningen i figuren. Begge motorene har flyttet spissen mot høyre, til sammen $3+1=4$ mm. Det siste trinnet gikk samtidig 1 mm bakover. Da står vi $3-1=2$ mm foran startpunktet.

La $a$ være antall trinn med motor 1 og $b$ antall trinn med motor 2.

- **Mot høyre** bidrar begge motorene med 1 mm per trinn. Vi legger sammen og får $a+b$.
- **Framover** virker motorene hver sin vei. Vi trekker fra trinnene som går bakover og får $a-b$. Er tallet negativt, har spissen flyttet seg bakover.

Vi skriver forflytningen som et par med antall millimeter mot høyre først og antall millimeter framover sist.

$$
L(a,b)=(a+b,a-b).
$$

Et slikt par som forteller hvor langt og i hvilken retning vi flytter oss, kalles en **vektor**. Tenk på en pil fra start til slutt. I forsøket fikk vi $L(3,1)=(4,2)$. Pila $(4,2)$ har lengde $\sqrt{4^2+2^2}=\sqrt{20}$ mm, igjen ved Pytagoras. Lengden kalles også vektorens *norm*.

Funksjonen $L$ er *vektorvaluert*. Den gir én pil som svar, og begge tallene trengs for å beskrive pila.

```{.math-exercise}
#| label: felles-surfaces-motor-displacement
#| field-labels: Mot høyre, Framover
#| partial-credit: true
Motor 1 går $a$ trinn og motor 2 går $b$ trinn. Forflytningen $L(a,b)=(a+b,a-b)$ viser antall millimeter mot høyre og framover, i den rekkefølgen. Begge motorene går 2 trinn.
Hvor langt flytter spissen seg mot høyre? _[4] mm.
Hvor langt flytter den seg framover? _[0] mm.
```

::: {.reading-step title="Gå i dybden · Hva gjør motorstyringen lineær?"}

Vi kaller $L$ en **lineær avbildning** fordi den har to egenskaper.

- Dobler vi trinntallene fra $(2,1)$ til $(4,2)$, får vi $(6,2)$ i stedet for $(3,1)$. Pila blir dobbelt så lang. Mer generelt får vi samme resultat enten vi ganger begge motortallene med en faktor først, eller ganger begge tallene i svaret med den samme faktoren etterpå.
- Kjører vi først motorene med innstillingene $(3,1)$ og deretter $(1,1)$, får vi pilene $(4,2)$ og $(2,0)$. Til sammen flytter vi oss $(6,2)$. Vi får samme svar om vi summerer innstillingene først, for $L(4,2)=(6,2)$.

Disse to reglene gjelder for alle innstillinger i modellen, også for brøkdeler av trinn. Et negativt antall trinn betyr at motoren går motsatt vei. Ganger vi begge tallene med $-2$, blir pila dobbelt så lang og peker motsatt vei.
:::

::: {#differential-equations .reading-step title="Gå i dybden · Når vi kjenner starthøyden og farten"}

Vi kan også beskrive en funksjon ved å oppgi hvor vi starter og hvordan verdien endrer seg. Hvis spissen starter 1 cm over bunnen og løftes 2 cm hvert sekund, er den 7 cm over bunnen etter 3 sekunder. Etter $t$ sekunder er høyden $h(t)=1+2t$.

Vi bruker $h'(t)$ som symbol for hvor raskt høyden endrer seg. Dermed kan vi gi den samme beskjeden med to korte uttrykk

$$
h(0)=1,\qquad h'(t)=2.
$$

Det første forteller hvor spissen starter. Det andre er et enkelt eksempel på en *differensialligning*, en ligning som inneholder en funksjons endringsfart. Uten starthøyden ville også $h(t)=5+2t$ passet med farten.
:::

Nå lar vi spissen følge skålens innside. Hvordan endrer høyden seg når vi går rett gjennom bunnen fra venstre mot høyre? I [neste fane](#vertical-sections) tegner vi snittet og undersøker hvor bred vannflaten blir når vi fyller skålen.
