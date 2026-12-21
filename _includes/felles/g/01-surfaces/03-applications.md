### Hva må vi måle for å vite svaret?

Et termometer på en prøveplate viser 36 °C. Hvor på platen står det? Hvis vi kjenner temperaturkartet, kan vi følge hele kurven for 36 °C. Vi trenger mer informasjon for å finne stedet.

Begynn gjerne med temperaturføleren og velg deretter et eksempel fra ditt eget fag. Hvilke størrelser kan vi velge eller måle? Hva kan vi beregne ut fra dem? Og kan vi gå motsatt vei?

::: {.lesson-jumps}
[Elektrofag](#electrical) · [Informatikk](#computer-science) · [Kjemi](#chemistry-materials) · [Logistikk](#logistics) · [Geomatikk](#geomatics) · [Termodynamikk](#thermodynamics) · [Fysikk](#physics)
:::

### Elektrofag · kan vi bruke en motstand som termometer? {#electrical}

I en føler går det en strøm på $0{,}01$ ampere (A). Måleren viser en spenning på $1{,}10$ volt (V). Vi vil finne temperaturen i føleren. Først må vi finne motstanden.

**1. Fra spenning til motstand.** Ohms lov forteller at spenningen $U$ er strømmen $I$ ganget med motstanden $R$. Vi kan skrive spenningen som en funksjon av to variabler, $U(I,R)=IR$. Deler vi på strømmen, får vi

$$
R=\frac{U}{I}=\frac{1{,}10}{0{,}01}=110\ \text{ohm}.
$$

**2. Fra motstand til temperatur.** Vi har testet føleren i vannbad. I temperaturområdet vi bruker, er motstanden omtrent 100 ohm ved 0 °C og øker med $0{,}4$ ohm for hver grad. De 10 ekstra ohmene svarer til $10/0{,}4=25$ grader. Vi anslår temperaturen til **25 °C**.

**3. Regn andre veien.** Hvis vi kjenner temperaturen $T$ og strømmen, kan vi beregne hva voltmeteret bør vise. Sett $R(T)=100+0{,}4T$ inn i Ohms lov.

::::: {.grid}
::: {.g-col-12 .g-col-lg-5}
$$
U(I,T)=I(100+0{,}4T).
$$

Hva skjer med spenningen når temperaturen øker fra 25 til 50 °C? Blir spenningen også dobbelt så stor?
:::

::: {.g-col-12 .g-col-lg-7}
```{.pyodide-python}
#| label: felles-surfaces-sensor-voltage
I = 0.01
for T in [0, 25, 50]:
    R = 100 + 0.4*T
    U = I*R
    print(T, "°C", round(U, 2), "V")
```
:::
:::::

`round(U, 2)` avrunder til to desimaler. Hver økning på 25 grader gir $0{,}10$ V mer. Føleren har allerede en motstand på 100 ohm ved 0 °C. Derfor dobles ikke spenningen når vi går fra 25 til 50 °C.

Bytt bare strømmen til `0.02`. Forklar hvorfor alle spenningene nå blir dobbelt så store. I modellen regner vi med at strømmen ikke varmer opp føleren merkbart.

```{.math-exercise}
#| label: felles-surfaces-sensor-reading
#| field-labels: Motstand i ohm, Temperatur i grader
#| partial-credit: true
Nå viser voltmeteret $2{,}32$ V mens strømmen er $0{,}02$ A.
Finn først motstanden $R=U/I$. _[116] ohm.
Bruk så $R=100+0{,}4T$. Hvilken temperatur måler vi? _[40] °C.
```

Hvis vi bare kjenner spenningen, kan høy strøm og lav motstand gi samme måling som lav strøm og høy motstand. Forsøket viser hvorfor vi må vite hvilken strøm som går i føleren.

### Informatikk · fra et kart til et bilde {#computer-science}

La et kamera ta et bilde av platen. Vi velger en kolonne $i$ og en rad $j$ i bildet. I et gråtonebilde får vi ett tall for lysstyrken i denne bilderuten, også kalt en *piksel*. I et fargebilde kan vi for eksempel få

$$
b(i,j)=(180,60,20).
$$

De tre tallene angir mengden rødt, grønt og blått. Det er to koordinater inn og tre tall ut. Bildet har bare et endelig antall piksler. Når vi går fra alle punktene på platen til slike enkeltpunkter, gjør vi en *diskretisering*. På samme måte som i [rutenettet](#surface-plot) kan et lite, varmt område havne mellom målepunktene.

### Kjemi og materialteknologi · hvor sterk er blandingen? {#chemistry-materials}

Vi løser 12 gram salt i vann og fyller på til løsningen har volum 3 liter. Hver liter inneholder da 4 gram salt hvis alt er jevnt blandet. Med masse $m$ i gram og ferdig volum $V$ i liter er konsentrasjonen

$$
C(m,V)=\frac{m}{V}\quad\text{gram per liter},\qquad V>0.
$$

Vi vil lage mer løsning med akkurat samme konsentrasjon. Alle kombinasjonene må da oppfylle $m/V=4$, altså $m=4V$. Tegn $V$ vannrett og $m$ loddrett. Her blir nivåkurven en rett linje for $V>0$. Hvorfor er ikke origo med?

### Logistikk · hva koster en ekstra levering? {#logistics}

En transportør tar 10 kr per kilometer og 50 kr per stopp. En tur på 20 km med 4 stopp koster $10\cdot20+50\cdot4=400$ kr. Vi kan bruke modellen

$$
K(x,n)=10x+50n,
$$

der $x$ er kjørelengden i km og $n$ er antall stopp. Et ekstra stopp koster like mye som 5 km kjøring. Antallet stopp må være et heltall. Dermed består nivåmengden for 400 kr av adskilte punkter når vi tegner $n$ mot $x$.

```{.math-exercise}
#| label: felles-surfaces-delivery-budget
#| field-labels: Kostnad for stopp, Kjørelengde
#| partial-credit: true
Du har 400 kr og må gjøre 6 stopp. Bruk $K(x,n)=10x+50n$.
Hva koster stoppene alene? _[300] kr.
Hvor langt kan du da kjøre for resten av pengene? _[10] km.
```

### Geomatikk · hvilken vei er brattest? {#geomatics}

På et kart er det 5 meter i høyde mellom to kurver. En sti krysser dem med 100 meter mellom kryssingene, målt vannrett i terrenget. En annen sti bruker bare 25 meter på samme høydeøkning.

Den første stiger i gjennomsnitt $5/100=0{,}05$, altså 5 %. Den andre stiger $5/25=0{,}20$, altså 20 %. Den andre stien er fire ganger så bratt i gjennomsnitt. I [neste kapittel](felles-02-partials.qmd#slope) skal vi finne stigningen på et bestemt sted.

### Termodynamikk · to måter å øke trykket på {#thermodynamics}

Tenk deg en lukket sprøyte med luft. Vi kan øke trykket ved å varme opp lufta mens stempelet står stille. Vi kan også presse stempelet inn og vente til lufta har samme temperatur som før.

For en bestemt mengde luft gir den ideelle gassloven modellen $p(T,V)=kT/V$. Her er $k$ et fast positivt tall som avhenger av gassmengden, $T$ er temperaturen i kelvin og $V$ er volumet. Halverer vi volumet ved samme temperatur, dobles trykket. Hva skjer med trykket hvis vi dobler både volumet og temperaturen i kelvin?

### Fysikk · hvor går vannet? {#physics}

Slipp en liten kork i en bekk. I løpet av det første sekundet driver den 3 cm østover og 4 cm nordover. Den gjennomsnittlige hastigheten har to deler, $(3,4)$ cm/s. Lengden av denne pila er $\sqrt{3^2+4^2}=5$ cm/s.

I hvert punkt på vannflaten kan vi tegne en pil som viser hvilken vei vannet strømmer og hvor fort. En samling slike piler kalles et **vektorfelt**. Hvis vi i stedet måler temperaturen i hvert punkt, får vi ett tall hvert sted, et **skalarfelt**.

Følger vi én kork over tid, får vi en bane. Måler vi strømmen mange steder samtidig, får vi et felt. Hvilken av de to beskrivelsene ville du brukt for å merke av hvor korken har vært?
