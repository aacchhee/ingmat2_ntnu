::: {.lesson-jumps}
[Elektrofag](#electrical) · [Kjemi](#chemistry-materials) · [Logistikk](#logistics) · [Termodynamikk](#thermodynamics) · [Informatikk](#computer-science) · [Fysikk](#physics) · [Geomatikk](#geomatics)
:::

### Hvordan måler vi temperaturen på platen? {#electrical}

I [modellen for platen](#match-maps) har mange steder samme temperatur. Hvordan kan vi sjekke modellen i ett bestemt punkt? Vi fester en elektrisk føler der og måler spenningen over den.

Strømmen gjennom føleren er $0{,}01$ ampere (A). Voltmeteret viser $1{,}10$ volt (V). Vi trenger to regnestykker for å gå fra volt til grader.

**1. Finn motstanden.** Ifølge Ohms lov er spenningen $U$ lik strømmen $I$ ganget med motstanden $R$. Vi skriver $U(I,R)=IR$. Deler vi på strømmen, får vi

$$
R=\frac{U}{I}=\frac{1{,}10}{0{,}01}=110\ \text{ohm}.
$$

**2. Finn temperaturen.** Vi har testet føleren i vannbad. I temperaturområdet vi bruker, er motstanden omtrent 100 ohm ved 0 °C og øker med $0{,}4$ ohm for hver grad. De 10 ekstra ohmene svarer til $10/0{,}4=25$ grader. Vi anslår temperaturen til **25 °C**.

#### Hva bør voltmeteret vise?

Regn nå andre veien. Når temperaturen $T$ er målt i grader celsius, er motstanden i ohm gitt ved $R(T)=100+0{,}4T$. Sett dette uttrykket inn i Ohms lov. Da kan vi beregne spenningen for ulike temperaturer og strømmer.

::::: {.grid}
::: {.g-col-12 .g-col-lg-5}
$$
U(I,T)=I(100+0{,}4T).
$$

Temperaturen øker fra 25 til 50 °C. Tror du spenningen blir dobbelt så stor?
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

`round(U, 2)` avrunder til to desimaler. Les av spenningen ved 0 °C. Hvordan kan denne målingen hjelpe deg å forklare forskjellen mellom de to neste?

Bytt bare strømmen til `0.02`. Hva skjer med spenningene? Bruk formelen til å forklare det du ser. I modellen regner vi med at strømmen ikke varmer opp føleren merkbart.

```{.math-exercise}
#| label: felles-surfaces-sensor-reading
#| field-labels: Motstand i ohm, Temperatur i grader
#| partial-credit: true
Nå viser voltmeteret $2{,}32$ V mens strømmen er $0{,}02$ A.
Finn først motstanden $R=U/I$. _[116] ohm.
Bruk så $R=100+0{,}4T$. Hvilken temperatur måler vi? _[40] °C.
```

Hvorfor må vi kjenne strømmen i tillegg til spenningen? Ved samme spenning betyr en større strøm at motstanden er mindre. Da gir modellen en lavere temperatur.

### Når får vi samme verdi? {#same-level}

Da vi tegnet vannkanten, fant vi alle stedene med samme høyde. I en beregning kan vi på samme måte lete etter alle kombinasjonene som gir én bestemt verdi. Prøv med en blanding, en levering eller en gass.

#### Kjemi · mer løsning med samme konsentrasjon {#chemistry-materials}

Vi løser 12 gram salt i vann og fyller på til løsningen har volum 3 liter. Hver liter inneholder da 4 gram salt hvis alt er jevnt blandet. Med masse $m$ i gram og ferdig volum $V$ i liter er konsentrasjonen

$$
C(m,V)=\frac{m}{V}\quad\text{gram per liter},\qquad V>0.
$$

Skal konsentrasjonen fortsatt være 4 gram per liter, må vi ha $m/V=4$, altså $m=4V$. Tegn $V$ vannrett og $m$ loddrett. Her blir nivåkurven en rett linje for $V>0$. Hvorfor er ikke origo med?

#### Logistikk · flere stopp med samme budsjett {#logistics}

En transportør tar 10 kr per kilometer og 50 kr per stopp. En tur på 20 km med 4 stopp koster $10\cdot20+50\cdot4=400$ kr. Vi kan bruke modellen

$$
K(x,n)=10x+50n,
$$

der $x$ er kjørelengden i km og $n$ er antall stopp. Antallet stopp må være et heltall. Tegner vi $n$ mot $x$, består derfor nivåmengden for 400 kr av atskilte punkter. Hver gang vi legger til et stopp, må vi korte ned turen.

```{.math-exercise}
#| label: felles-surfaces-delivery-budget
#| field-labels: Kostnad for stopp, Kjørelengde
#| partial-credit: true
Du har 400 kr og må gjøre 6 stopp. Bruk $K(x,n)=10x+50n$.
Hva koster stoppene alene? _[300] kr.
Hvor langt kan du da kjøre for resten av pengene? _[10] km.
```

#### Termodynamikk · hva holder trykket konstant? {#thermodynamics}

Tenk deg en lukket sprøyte med luft. Vi kan øke trykket ved å varme opp lufta mens stempelet står stille. Vi kan også presse stempelet inn og vente til lufta har samme temperatur som før.

For en bestemt mengde luft gir den ideelle gassloven modellen $p(T,V)=kT/V$. Her er $k$ et fast positivt tall som avhenger av gassmengden, $T$ er temperaturen i kelvin og $V$ er volumet. Halverer vi volumet ved samme temperatur, dobles trykket. Hva skjer med trykket hvis vi dobler både volumet og temperaturen i kelvin?

### Kart og felt {#maps-fields}

Velg et sted på et kart. Er det nok med ett tall for å beskrive det vi vil vite der?

#### Informatikk · verdien i en piksel {#computer-science}

Vi tar et bilde av prøveplaten. Vi velger en kolonne $i$ og en rad $j$ i bildet. I et gråtonebilde får vi ett tall for lysstyrken i denne bilderuten, også kalt en *piksel*. I et fargebilde kan vi for eksempel få

$$
b(i,j)=(180,60,20).
$$

De tre tallene angir mengden rødt, grønt og blått. Det er to koordinater inn og tre tall ut. Bildet har bare et endelig antall piksler. Når vi går fra alle punktene på platen til slike enkeltpunkter, gjør vi en *diskretisering*. Et lite merke kan havne mellom målepunktene, akkurat som bunnen av skålen kan havne mellom punktene i [rutenettet](#surface-plot).

#### Fysikk · fart og retning i en bekk {#physics}

Slipp en liten kork i en bekk. I løpet av det første sekundet driver den 3 cm østover og 4 cm nordover. Den gjennomsnittlige hastigheten har to deler, $(3,4)$ cm/s. Lengden av denne pila er $\sqrt{3^2+4^2}=5$ cm/s.

I hvert punkt på vannflaten kan vi tegne en pil som viser hvilken vei vannet strømmer og hvor fort. En samling slike piler kalles et **vektorfelt**. Hvis vi i stedet måler temperaturen i hvert punkt, får vi ett tall hvert sted, et **skalarfelt**.

Tenk deg to filmer av bekken. Den ene følger korken. Den andre viser alle pilene på vannflaten. Hvilken av filmene ville du brukt til å tegne en [bane](#curves)?

#### Geomatikk · hvilken sti er brattest? {#geomatics}

På et turkart ser vi to nivåkurver med 5 meter i høydeforskjell. To stier går fra den nedre kurven til den øvre. Målt vannrett er det 100 meter langs den ene stien og 25 meter langs den andre.

Den første stiger i gjennomsnitt $5/100=0{,}05$, altså 5 %. Den andre stiger $5/25=0{,}20$, altså 20 %. Den andre stien er fire ganger så bratt i gjennomsnitt. I [neste kapittel](felles-02-partials.qmd#slope) skal vi finne stigningen på et bestemt sted.
